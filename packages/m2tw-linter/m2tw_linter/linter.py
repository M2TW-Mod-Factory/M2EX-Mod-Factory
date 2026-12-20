"""Standalone, zero-SQLite static linter for M2TW / M2EX mod directories."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from m2tw_core.contracts import DiagnosticIssue, DiagnosticReport, normalize_rel_path, resolve_case_insensitive
from m2tw_modeldb.modeldb import parse_modeldb_text

_MODELDB_LEN_RE = re.compile(r"^(\d+)\s+(.+?)\s*$")


def lint_unmatched_quotes(text: str, source_file: str) -> list[DiagnosticIssue]:
    """Check each non-comment line for unmatched double quotes."""
    issues: list[DiagnosticIssue] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        cleaned = raw.split(";", 1)[0]
        if cleaned.count('"') % 2 != 0:
            issues.append(
                DiagnosticIssue(
                    rule_id="syntax.unmatched_quote",
                    severity="error",
                    source_file=source_file,
                    line_number=lineno,
                    message=f"Unmatched double quote on line {lineno}",
                    suggested_fix="Add or remove the stray '\"' before any ';' comment.",
                )
            )
    return issues


def _is_num_list(text: str) -> bool:
    parts = text.split()
    return bool(parts) and all(p.lstrip("+-").replace(".", "", 1).isdigit() for p in parts)


def validate_modeldb_boost_archive(
    text: str,
    source_file: str = "data/unit_models/battle_models.modeldb",
) -> list[DiagnosticIssue]:
    """Strictly validate a Boost ``serialization::archive 3`` ``battle_models.modeldb`` stream.

    Walks every declared model entry sequentially (header, LODs, faction textures, attachment
    textures, skeleton/mount/weapon-attachment blocks, and trailing bbox floats) and enforces
    that every length-prefixed string ends on a whitespace (or EOF) boundary.
    """
    from m2tw_modeldb.modeldb import _BoostCursor

    c = _BoostCursor(text, 0, len(text))

    def _read_lstr(field: str) -> str:
        ln = c.read_int()
        if ln < 0:
            raise ValueError(f"negative length {ln} for {field}")
        if ln == 0:
            return ""
        if c.pos < c.end and c.s[c.pos] == " ":
            c.pos += 1
        else:
            c.skip_ws()
        if c.pos + ln > c.end:
            raise ValueError(f"length {ln} exceeds EOF for {field}")
        val = c.s[c.pos : c.pos + ln]
        c.pos += ln
        if c.pos < c.end and not c.s[c.pos].isspace():
            raise ValueError(
                f"char_count_mismatch: declared length {ln} for {field} reads {val!r}, "
                f"followed by non-whitespace {c.s[c.pos]!r}"
            )
        return val

    last_entry = "<header>"
    entry_idx = -1
    try:
        sig = _read_lstr("archive_signature")
        if sig != "serialization::archive":
            raise ValueError(f"unexpected archive signature {sig!r}")
        c.read_int()  # archive version
        for _ in range(4):
            c.read_int()  # class tracking zeros
        count = c.read_int()
        if count < 0:
            raise ValueError(f"negative model count {count}")
        c.peek_two_zeros()

        for i in range(count):
            entry_idx = i
            name = _read_lstr("model_name")
            last_entry = name
            float(c.read_token())  # scale
            c.peek_two_zeros()
            n_lods = c.read_int()
            if n_lods < 0 or n_lods > 32:
                raise ValueError(f"implausible lod_count {n_lods}")
            c.peek_two_zeros()
            for _ in range(n_lods):
                _read_lstr("mesh_path")
                float(c.read_token())  # lod distance
            c.peek_two_zeros()
            n_tex = c.read_int()
            if n_tex < 0 or n_tex > 512:
                raise ValueError(f"implausible texture_count {n_tex}")
            c.peek_two_zeros()
            for _ in range(n_tex):
                _read_lstr("tex_faction")
                _read_lstr("tex_diffuse")
                _read_lstr("tex_normal")
                _read_lstr("tex_sprite")
            c.peek_two_zeros()
            n_att = c.read_int()
            if n_att < 0 or n_att > 512:
                raise ValueError(f"implausible attachment_count {n_att}")
            c.peek_two_zeros()
            for _ in range(n_att):
                _read_lstr("att_faction")
                _read_lstr("att_diffuse")
                _read_lstr("att_normal")
                c.read_int()  # attachment flag
            if i == 0:
                c.peek_two_zeros()
            n_skel = c.read_int()
            if n_skel < 0 or n_skel > 32:
                raise ValueError(f"implausible skeleton_count {n_skel}")
            if i == 0:
                c.peek_two_zeros()
            for _ in range(n_skel):
                _read_lstr("mount_type")
                _read_lstr("primary_skeleton")
                _read_lstr("secondary_skeleton")
                n_pri_att = c.read_int()
                if n_pri_att < 0 or n_pri_att > 32:
                    raise ValueError(f"implausible primary_attachment_count {n_pri_att}")
                for _ in range(n_pri_att):
                    _read_lstr("primary_attachment")
                n_sec_att = c.read_int()
                if n_sec_att < 0 or n_sec_att > 32:
                    raise ValueError(f"implausible secondary_attachment_count {n_sec_att}")
                for _ in range(n_sec_att):
                    _read_lstr("secondary_attachment")
            if i == 0:
                c.peek_two_zeros()
            c.read_int()  # trailing flags (-1 or 16)
            for _ in range(6):
                float(c.read_token())  # bbox floats
            saved = c.pos
            try:
                t1 = c.read_token()
                if t1 == "0":
                    t2 = c.read_token()
                    if t2 != "0":
                        c.pos = saved
                else:
                    c.pos = saved
            except ValueError:
                pass

        c.skip_ws()
        if c.pos < c.end:
            raise ValueError(f"trailing unparsed data ({c.end - c.pos} chars) after {count} model entries")
        return []
    except Exception as exc:
        msg = str(exc)
        rule_id = "modeldb.char_count_mismatch" if "char_count_mismatch" in msg else "modeldb.boost_archive_corrupt"
        ctx = text[max(0, c.pos - 40) : min(len(text), c.pos + 40)]
        lineno = text.count("\n", 0, c.pos) + 1
        return [
            DiagnosticIssue(
                rule_id=rule_id,
                severity="error",
                source_file=source_file,
                line_number=lineno,
                message=f"Boost modeldb error at entry #{entry_idx} ({last_entry}): {msg} [near {ctx!r}]",
                suggested_fix="Fix length prefixes and ensure every skeleton block includes mount_type (e.g. '4 None'), primary_skeleton, secondary_skeleton, and attachment lists.",
            )
        ]


def lint_modeldb_char_counts(text: str, source_file: str = "data/unit_models/battle_models.modeldb") -> list[DiagnosticIssue]:
    """Validate `<len> <value>` length-prefixed entries in `battle_models.modeldb`."""
    stripped_head = text.lstrip()
    if stripped_head.startswith("22 serialization::archive") and len(stripped_head) > 1000:
        return validate_modeldb_boost_archive(text, source_file=source_file)

    issues: list[DiagnosticIssue] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        stripped = raw.strip()
        if not stripped:
            continue
        m = _MODELDB_LEN_RE.match(stripped)
        if not m:
            continue
        declared = int(m.group(1))
        rest = m.group(2)
        if _is_num_list(rest):
            continue

        # Case 1: Walk chained "<len> <token>" segments on the same line (e.g. dual skeleton or multi-texture lines)
        pos = 0
        line_len = len(stripped)
        valid_chain = False
        while pos < line_len:
            while pos < line_len and stripped[pos].isspace():
                pos += 1
            if pos >= line_len:
                break
            m_seg = _MODELDB_LEN_RE.match(stripped[pos:])
            if not m_seg:
                break
            d_seg = int(m_seg.group(1))
            # Find where the integer prefix ends + 1 whitespace separator
            num_end = pos
            while num_end < line_len and stripped[num_end].isdigit():
                num_end += 1
            if num_end < line_len and stripped[num_end].isspace():
                num_end += 1
            tok_end = num_end + d_seg
            if tok_end <= line_len and (tok_end == line_len or stripped[tok_end].isspace()):
                pos = tok_end
                # Skip any trailing numeric args (e.g. "121" or "0" or floats) after this token
                rest_tokens = stripped[pos:].split()
                consumed = 0
                for rt in rest_tokens:
                    if rt.lstrip("+-").replace(".", "", 1).isdigit() and not _MODELDB_LEN_RE.match(stripped[pos:].lstrip()):
                        idx_rt = stripped.find(rt, pos)
                        pos = idx_rt + len(rt)
                        consumed += 1
                    else:
                        break
                if pos >= line_len or _is_num_list(stripped[pos:]):
                    valid_chain = True
                    break
                continue
            break
        if valid_chain:
            continue

        parts = rest.split()
        token = parts[0] if (len(parts) > 1 and _is_num_list(" ".join(parts[1:]))) else rest
        if ("/" in token or "\\" in token or "." in token or "_" in token) and len(token) != declared:
            issues.append(
                DiagnosticIssue(
                    rule_id="modeldb.char_count_mismatch",
                    severity="error",
                    source_file=source_file,
                    line_number=lineno,
                    message=f"Length prefix {declared} does not match token length {len(token)} for '{token}'",
                    suggested_fix=f"Change prefix from {declared} to {len(token)}.",
                )
            )
    return issues


def lint_utf16le_crlf(raw: bytes, source_file: str = "data/text/export_units.txt") -> list[DiagnosticIssue]:
    """Validate that a localization text file starts with UTF-16LE BOM and uses CRLF line endings."""
    if not raw.startswith(b"\xff\xfe"):
        return [
            DiagnosticIssue(
                rule_id="text.missing_utf16le_bom",
                severity="error",
                source_file=source_file,
                line_number=None,
                message=f"'{source_file}' is missing UTF-16LE BOM (0xFF 0xFE).",
                suggested_fix=f"Re-encode '{source_file}' as UTF-16LE with BOM and CRLF line endings.",
            )
        ]
    try:
        text = raw[2:].decode("utf-16-le", errors="strict")
    except UnicodeDecodeError as exc:
        return [
            DiagnosticIssue(
                rule_id="text.invalid_utf16le",
                severity="error",
                source_file=source_file,
                line_number=None,
                message=f"'{source_file}' contains invalid UTF-16LE byte sequence: {exc}",
                suggested_fix=f"Re-encode '{source_file}' as valid UTF-16LE with BOM.",
            )
        ]

    stripped_crlf = text.replace("\r\n", "")
    if "\n" in stripped_crlf or "\r" in stripped_crlf:
        return [
            DiagnosticIssue(
                rule_id="text.non_crlf_line_endings",
                severity="error",
                source_file=source_file,
                line_number=None,
                message=f"'{source_file}' must use CRLF (\\r\\n) line endings.",
                suggested_fix=f"Normalize line endings in '{source_file}' to CRLF (\\r\\n).",
            )
        ]
    return []


_REQUIRED_BASE_EDU_TYPES: tuple[str, ...] = (
    "ne bodyguard",
    "se bodyguard",
    "peasants",
)


def lint_standalone_mod_baseline(root: Path) -> list[DiagnosticIssue]:
    """Verify minimum baseline files & non-crashing EDU/ModelDB overrides for a standalone runnable mod."""
    issues: list[DiagnosticIssue] = []

    cfg_path = resolve_case_insensitive(root, "configuration.cfg")
    if cfg_path is None or not cfg_path.is_file():
        issues.append(
            DiagnosticIssue(
                rule_id="standalone.missing_launch_cfg",
                severity="error",
                source_file="configuration.cfg",
                line_number=None,
                message="Standalone runnable mod requires configuration.cfg with [features] mod = mods/<name>.",
                suggested_fix="Generate configuration.cfg pointing [features] mod to this mod folder.",
            )
        )
    else:
        cfg_txt = cfg_path.read_text(encoding="utf-8", errors="replace").lower()
        if "[features]" not in cfg_txt or "mod" not in cfg_txt:
            issues.append(
                DiagnosticIssue(
                    rule_id="standalone.invalid_launch_cfg",
                    severity="error",
                    source_file="configuration.cfg",
                    line_number=None,
                    message="configuration.cfg is missing [features] mod = mods/<name>.",
                    suggested_fix="Add `[features]\\nmod = mods/<mod_folder>` to configuration.cfg.",
                )
            )
        if "file_first" not in cfg_txt and (root / "data" / "text").is_dir():
            issues.append(
                DiagnosticIssue(
                    rule_id="standalone.missing_io_file_first",
                    severity="warning",
                    source_file="configuration.cfg",
                    line_number=None,
                    message="configuration.cfg is missing `[io] file_first = 1`; packs/localized.pack .strings.bin may shadow data/text/*.txt.",
                    suggested_fix="Add `[io]\\nfile_first = 1` to configuration.cfg.",
                )
            )

    edu_path = resolve_case_insensitive(root, "data/export_descr_unit.txt")
    if edu_path and edu_path.is_file():
        from m2tw_indexer.parsers.edu import parse_edu_text

        edu_parsed = parse_edu_text(edu_path.read_text(encoding="utf-8", errors="replace"))
        units = edu_parsed if isinstance(edu_parsed, list) else (edu_parsed.get("units") or [])
        present_types = {str(u.get("type") or "").strip().lower() for u in units}
        missing_core = [req for req in _REQUIRED_BASE_EDU_TYPES if req not in present_types]
        if missing_core:
            issues.append(
                DiagnosticIssue(
                    rule_id="standalone.edu_missing_core_units",
                    severity="error",
                    source_file="data/export_descr_unit.txt",
                    line_number=None,
                    message=(
                        "Overriding data/export_descr_unit.txt replaces the entire vanilla EDU; "
                        f"missing required base units: {', '.join(missing_core)}."
                    ),
                    suggested_fix="Merge custom units onto the full vanilla export_descr_unit.txt baseline.",
                )
            )

    mdb_path = resolve_case_insensitive(root, "data/unit_models/battle_models.modeldb")
    if mdb_path and mdb_path.is_file():
        mdb_text = mdb_path.read_text(encoding="latin-1", errors="replace")
        mdb_head = mdb_text.splitlines()[0:1]
        if not mdb_head or not mdb_head[0].startswith("22 serialization::archive"):
            issues.append(
                DiagnosticIssue(
                    rule_id="standalone.invalid_modeldb_header",
                    severity="error",
                    source_file="data/unit_models/battle_models.modeldb",
                    line_number=1,
                    message="battle_models.modeldb is missing the `22 serialization::archive` header.",
                    suggested_fix="Prepend `22 serialization::archive 3 0 0 0 0 <count>`.",
                )
            )
        else:
            parsed_mdb = parse_modeldb_text(mdb_text)
            mdb_entries = list(parsed_mdb.values()) if isinstance(parsed_mdb, dict) else list(parsed_mdb)
            mdb_models = {str(m.get("name") or k).strip().lower(): m for k, m in (parsed_mdb.items() if isinstance(parsed_mdb, dict) else enumerate(mdb_entries)) if isinstance(m, dict)}
            empty_mesh_models = [
                str(m.get("name") or k)
                for k, m in (parsed_mdb.items() if isinstance(parsed_mdb, dict) else enumerate(mdb_entries))
                if isinstance(m, dict) and not (m.get("meshes") or [])
            ]
            if empty_mesh_models:
                issues.append(
                    DiagnosticIssue(
                        rule_id="standalone.modeldb_empty_meshes",
                        severity="error",
                        source_file="data/unit_models/battle_models.modeldb",
                        line_number=None,
                        message=f"battle_models.modeldb has model(s) with 0 LOD meshes: {', '.join(empty_mesh_models[:5])}.",
                        suggested_fix="Ensure each model entry defines at least one valid .mesh path.",
                    )
                )
            if edu_path and edu_path.is_file() and mdb_models:
                edu_units = parse_edu_text(edu_path.read_text(encoding="utf-8", errors="replace"))
                missing_soldiers = sorted({
                    str(u.get("soldier_model") or "").strip()
                    for u in edu_units
                    if str(u.get("soldier_model") or "").strip()
                    and str(u.get("soldier_model") or "").strip().lower() not in mdb_models
                })
                if missing_soldiers:
                    issues.append(
                        DiagnosticIssue(
                            rule_id="standalone.edu_unknown_soldier_model",
                            severity="error",
                            source_file="data/export_descr_unit.txt",
                            line_number=None,
                            message=(
                                "export_descr_unit.txt references soldier model(s) missing from "
                                f"battle_models.modeldb: {', '.join(missing_soldiers[:8])}."
                            ),
                            suggested_fix="Merge onto the full vanilla battle_models.modeldb or add the missing model entries.",
                        )
                    )
            _VALID_TECH_TYPES = {
                "melee_simple", "melee_blade", "missile_mechanical", "missile_gunpowder",
                "siege_missile", "artillery_mechanical", "artillery_gunpowder", "no",
            }
            _KNOWN_MOUNTS = {
                "heavy horse", "armoured horse", "barded horse", "eastern armoured horse",
                "mailed horse", "pony", "fast pony", "camel", "elephant",
                "elephant_cannon", "elephant_rocket", "rouncey", "courser", "destrier",
            }
            cur_unit_name = ""
            cur_soldier_model = ""
            for ln_no, line in enumerate(edu_path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                st = line.strip()
                if st.startswith("type ") or st.startswith("type\t"):
                    cur_unit_name = st.split(None, 1)[1].strip() if len(st.split(None, 1)) > 1 else ""
                    cur_soldier_model = ""
                elif st.startswith("soldier ") or st.startswith("soldier\t"):
                    svals = [v.strip() for v in st.split(None, 1)[1].split(",")] if len(st.split(None, 1)) > 1 else []
                    if svals:
                        cur_soldier_model = svals[0].lower()
                elif st.startswith("mount ") or st.startswith("mount\t"):
                    mname = st.split(None, 1)[1].strip().lower() if len(st.split(None, 1)) > 1 else ""
                    if mname and mname not in _KNOWN_MOUNTS:
                        issues.append(
                            DiagnosticIssue(
                                rule_id="standalone.edu_invalid_mount_type",
                                severity="error",
                                source_file="data/export_descr_unit.txt",
                                line_number=ln_no,
                                message=f"Unrecognised mount type '{mname}' on unit '{cur_unit_name}'.",
                                suggested_fix="Use a valid descr_mount.txt mount name (e.g. 'pony', 'fast pony', 'heavy horse', 'armoured horse', 'barded horse').",
                            )
                        )
                elif st.startswith("stat_pri ") or st.startswith("stat_pri\t") or st.startswith("stat_sec ") or st.startswith("stat_sec\t"):
                    kw = st.split()[0]
                    vals = [v.strip() for v in st.split(None, 1)[1].split(",")] if len(st.split(None, 1)) > 1 else []
                    if len(vals) >= 7 and vals[6] not in _VALID_TECH_TYPES:
                        issues.append(
                            DiagnosticIssue(
                                rule_id="standalone.edu_invalid_tech_type",
                                severity="error",
                                source_file="data/export_descr_unit.txt",
                                line_number=ln_no,
                                message=f"Invalid EDU weapon tech_type '{vals[6]}' on {kw}.",
                                suggested_fix="Use melee_simple / melee_blade / missile_mechanical / missile_gunpowder / artillery_mechanical.",
                            )
                        )
                    if kw == "stat_sec" and len(vals) >= 6 and vals[5].lower() != "no" and cur_soldier_model in mdb_models:
                        skels = mdb_models[cur_soldier_model].get("skeletons") or []
                        if len(skels) < 2:
                            issues.append(
                                DiagnosticIssue(
                                    rule_id="standalone.edu_missing_secondary_skeleton",
                                    severity="error",
                                    source_file="data/export_descr_unit.txt",
                                    line_number=ln_no,
                                    message=f"Unit '{cur_unit_name}' has a secondary weapon (stat_sec) but model '{cur_soldier_model}' has fewer than 2 skeletons.",
                                    suggested_fix="Add a secondary skeleton in battle_models.modeldb or set stat_sec weapon type to 'no'.",
                                )
                            )

    return issues


def lint_mod_dir(
    mod_dir: Path | str,
    *,
    fallback_paths: Iterable[str] = (),
    target_runtime: str | None = None,
    m2ex_version: str | None = None,
    standalone: bool = False,
) -> DiagnosticReport:
    """Run stateless static lint checks on ``mod_dir`` without SQLite."""
    root = Path(mod_dir).resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Mod directory does not exist: {root}")

    issues: list[DiagnosticIssue] = []
    fallback_set = {normalize_rel_path(p).lower() for p in fallback_paths}

    def _exists_case_insensitive(rel_path: str) -> bool:
        norm = normalize_rel_path(rel_path)
        candidates = [norm]
        if not norm.lower().startswith("data/"):
            candidates.append(f"data/{norm}")
        for cand in candidates:
            if resolve_case_insensitive(root, cand) is not None:
                return True
            if cand.lower() in fallback_set:
                return True
        return False

    # 1. Quote checks on core text files if present
    for rel in (
        "configuration.cfg",
        "data/export_descr_unit.txt",
        "data/descr_mount.txt",
        "data/animations/descr_skeleton.txt",
    ):
        p = resolve_case_insensitive(root, rel)
        if p and p.is_file():
            txt = p.read_text(encoding="utf-8", errors="replace")
            issues.extend(lint_unmatched_quotes(txt, rel))

    # 2. modeldb char-count & referenced mesh/texture file existence
    mdb_models: dict[str, dict] = {}
    mdb_rel = "data/unit_models/battle_models.modeldb"
    mdb_path = resolve_case_insensitive(root, mdb_rel)
    if mdb_path and mdb_path.is_file():
        mdb_txt = mdb_path.read_text(encoding="latin-1", errors="replace")
        issues.extend(lint_modeldb_char_counts(mdb_txt, mdb_rel))
        mdb_models = parse_modeldb_text(mdb_txt)
        _mount_skels = {
            "fs_heavy_horse", "fs_fast_horse", "fs_horse", "fs_armoured_horse",
            "fs_camel", "fs_elephant",
        }
        for mkey, entry in mdb_models.items():
            meshes_list = list(entry.get("meshes", []))
            is_mount_model = mkey.startswith("mount_") or any("/mounts/" in m.replace("\\", "/").lower() for m in meshes_list)
            for sk in entry.get("skeletons", []):
                if (not is_mount_model) and str(sk).strip().lower() in _mount_skels:
                    issues.append(
                        DiagnosticIssue(
                            rule_id="modeldb.mount_skeleton_on_humanoid",
                            severity="error",
                            source_file=mdb_rel,
                            line_number=None,
                            message=f"Humanoid model '{mkey}' uses mount-only skeleton '{sk}' (causes stretched/exploded vertices in-game).",
                            suggested_fix="Assign a rider skeleton such as `MTW2_HR_Bow` / `MTW2_HR_Sword` instead.",
                        )
                    )
            for ref in meshes_list + list(entry.get("textures", [])):
                if not _exists_case_insensitive(ref):
                    issues.append(
                        DiagnosticIssue(
                            rule_id="modeldb.missing_asset",
                            severity="error",
                            source_file=mdb_rel,
                            line_number=None,
                            message=f"Model '{mkey}' references missing file '{ref}'",
                            suggested_fix=f"Ensure '{ref}' exists in the mod or base .pack.",
                        )
                    )

    # 3. EDU cross-references (armour_ug_models -> modeldb, mount -> descr_mount)
    edu_rel = "data/export_descr_unit.txt"
    edu_path = resolve_case_insensitive(root, edu_rel)
    mount_rel = "data/descr_mount.txt"
    mount_path = resolve_case_insensitive(root, mount_rel)
    mount_keys: set[str] = set()
    if mount_path and mount_path.is_file():
        for ln in mount_path.read_text(encoding="utf-8", errors="replace").splitlines():
            s = ln.split(";", 1)[0].strip()
            if not s:
                continue
            kv = s.split(None, 1)
            if len(kv) == 2 and kv[0].lower() == "type":
                mount_keys.add(kv[1].strip().lower())

    if edu_path and edu_path.is_file():
        cur_name: str | None = None
        cur_cat = ""
        cur_fields: set[str] = set()
        cur_line: int | None = None
        req_edu_fields = (
            "dictionary", "category", "class", "soldier", "attributes", "formation",
            "stat_health", "stat_pri", "stat_sec", "stat_pri_armour",
            "stat_mental", "stat_cost", "ownership",
        )

        def _flush_edu_unit() -> None:
            if cur_name is None:
                return
            if cur_cat == "cavalry" and "mount" not in cur_fields:
                issues.append(
                    DiagnosticIssue(
                        rule_id="edu.missing_mount_for_cavalry",
                        severity="error",
                        source_file=edu_rel,
                        line_number=cur_line,
                        message=f"Cavalry unit '{cur_name}' is missing required `mount` line.",
                        suggested_fix="Add `mount            heavy horse` (or appropriate mount).",
                    )
                )
            missing = [f for f in req_edu_fields if f not in cur_fields]
            if missing:
                issues.append(
                    DiagnosticIssue(
                        rule_id="edu.missing_required_fields",
                        severity="error" if standalone else "warning",
                        source_file=edu_rel,
                        line_number=cur_line,
                        message=f"Unit '{cur_name}' is missing required EDU fields: {', '.join(missing)}.",
                        suggested_fix="Serialize complete EDU unit stats and metadata.",
                    )
                )

        for idx, ln in enumerate(edu_path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
            s = ln.split(";", 1)[0].strip()
            if not s:
                continue
            kv = s.split(None, 1)
            if len(kv) < 2:
                continue
            k_low, v_str = kv[0].lower(), kv[1].strip()
            if k_low == "type":
                _flush_edu_unit()
                cur_name = v_str
                cur_cat = ""
                cur_fields = {"type"}
                cur_line = idx
                continue
            if cur_name is None:
                continue
            cur_fields.add(k_low)
            if k_low == "category":
                cur_cat = v_str.lower()
            elif k_low == "armour_ug_models" and mdb_models:
                for mref in [x.strip().lower() for x in v_str.split(",") if x.strip()]:
                    if mref not in mdb_models:
                        issues.append(
                            DiagnosticIssue(
                                rule_id="edu.unknown_model",
                                severity="error",
                                source_file=edu_rel,
                                line_number=idx,
                                message=f"Unit '{cur_name}' references unknown model '{mref}'",
                                suggested_fix=f"Add '{mref}' to battle_models.modeldb.",
                            )
                        )
            elif k_low == "attributes" and mdb_models:
                for tok in v_str.split(","):
                    ts = tok.strip()
                    if ts.lower().startswith("dismount_model="):
                        dref = ts.split("=", 1)[1].strip().lower()
                        if dref and dref not in mdb_models:
                            issues.append(
                                DiagnosticIssue(
                                    rule_id="edu.unknown_dismount_model",
                                    severity="error",
                                    source_file=edu_rel,
                                    line_number=idx,
                                    message=f"Unit '{cur_name}' references unknown dismount_model '{dref}'",
                                    suggested_fix=f"Add '{dref}' to battle_models.modeldb.",
                                )
                            )
            elif k_low == "dismount_model" and mdb_models:
                dref = v_str.strip().lower()
                if dref and dref not in mdb_models:
                    issues.append(
                        DiagnosticIssue(
                            rule_id="edu.unknown_dismount_model",
                            severity="error",
                            source_file=edu_rel,
                            line_number=idx,
                            message=f"Unit '{cur_name}' references unknown dismount_model '{dref}'",
                            suggested_fix=f"Add '{dref}' to battle_models.modeldb.",
                        )
                    )
            elif k_low == "mount" and mount_keys:
                mnt = v_str.lower()
                if mnt and mnt not in mount_keys:
                    issues.append(
                        DiagnosticIssue(
                            rule_id="edu.unknown_mount",
                            severity="error",
                            source_file=edu_rel,
                            line_number=idx,
                            message=f"Unit '{cur_name}' references unknown mount '{mnt}'",
                            suggested_fix=f"Define '{mnt}' in descr_mount.txt.",
                        )
                    )
        _flush_edu_unit()

    # 4. Localization UTF-16LE BOM + CRLF check on export_units.txt
    export_units_rel = "data/text/export_units.txt"
    export_units_path = resolve_case_insensitive(root, export_units_rel)
    if export_units_path and export_units_path.is_file():
        raw_eu = export_units_path.read_bytes()
        issues.extend(lint_utf16le_crlf(raw_eu, export_units_rel))
        issues.extend(_lint_export_units_semantics(root, export_units_path, raw_eu, export_units_rel))

    # Check stale .strings.bin shadowing export_units.txt
    text_dir = resolve_case_insensitive(root, "data/text")
    if text_dir and text_dir.is_dir():
        for sb in sorted(text_dir.rglob("export_units.txt.strings.bin")):
            if sb.is_file():
                rel_sb = sb.relative_to(root).as_posix()
                issues.append(
                    DiagnosticIssue(
                        rule_id="text.strings_bin_shadowing",
                        severity="error",
                        source_file=rel_sb,
                        line_number=None,
                        message=f"'{rel_sb}' shadows 'export_units.txt'; M2TW will ignore edited .txt descriptions while .strings.bin exists.",
                        suggested_fix=f"Delete '{rel_sb}' and ensure '[io] file_first = 1' is set in configuration.cfg.",
                    )
                )

    # 5. Binary .texture container & DDS header validation
    from .texture_validator import lint_texture_dir

    issues.extend(lint_texture_dir(root))

    if standalone:
        issues.extend(lint_standalone_mod_baseline(root))

    if target_runtime is not None:
        from .limits_audit import audit_mod_limits

        limits_rep = audit_mod_limits(root, target_runtime=target_runtime, m2ex_version=m2ex_version)
        issues.extend(limits_rep.issues)

    has_error = any(i.severity == "error" for i in issues)
    return DiagnosticReport(target_path=str(root), is_valid=not has_error, issues=issues)


def _lint_export_units_semantics(
    root: Path,
    export_units_path: Path,
    raw_eu: bytes,
    source_file: str,
) -> list[DiagnosticIssue]:
    """Validate `{key}value` formatting and EDU `dictionary` <-> `export_units.txt` 3-key coverage."""
    issues: list[DiagnosticIssue] = []
    if raw_eu.startswith(b"\xff\xfe"):
        text = raw_eu[2:].decode("utf-16-le", errors="ignore")
    else:
        text = raw_eu.decode("utf-8", errors="ignore")

    kv: dict[str, str] = {}
    for lno, ln in enumerate(text.splitlines(), start=1):
        s = ln.strip()
        if not s or s.startswith("¬") or s.startswith(";"):
            continue
        if not s.startswith("{") or "}" not in s:
            issues.append(
                DiagnosticIssue(
                    rule_id="text.malformed_entry",
                    severity="error" if s.startswith("{") else "warning",
                    source_file=source_file,
                    line_number=lno,
                    message=f"Line {lno} in '{source_file}' is not a valid '{{key}}value' entry (multi-line text must use '\\n' literal).",
                    suggested_fix="Ensure each entry stays on one line formatted as `{dict_key}Text` and replace literal newlines with `\\n`.",
                )
            )
            continue
        close_idx = s.find("}")
        k = s[1:close_idx].strip()
        v = s[close_idx + 1 :]
        if k:
            kv[k.lower()] = v

    edu_path = resolve_case_insensitive(root, "data/export_descr_unit.txt")
    if edu_path and edu_path.is_file() and kv:
        edu_text = edu_path.read_text(encoding="latin-1", errors="ignore")
        cur_type = ""
        for idx, raw_line in enumerate(edu_text.splitlines(), start=1):
            line = raw_line.split(";", 1)[0].strip()
            if not line:
                continue
            low = line.lower()
            if low.startswith("type "):
                cur_type = line[4:].strip()
            elif low.startswith("dictionary "):
                dkey = line[10:].strip().split()[0] if line[10:].strip() else ""
                if dkey:
                    dk_low = dkey.lower()
                    missing = [
                        suffix
                        for suffix in ("", "_descr", "_descr_short")
                        if f"{dk_low}{suffix}" not in kv
                    ]
                    if missing:
                        issues.append(
                            DiagnosticIssue(
                                rule_id="text.missing_unit_strings",
                                severity="warning",
                                source_file=source_file,
                                line_number=idx,
                                message=f"Unit '{cur_type or dkey}' (dictionary '{dkey}') is missing export_units.txt key(s): {', '.join(dkey + s for s in missing)}.",
                                suggested_fix=f"Add {{{dkey}}}, {{{dkey}_descr}}, and {{{dkey}_descr_short}} to data/text/export_units.txt.",
                            )
                        )
    return issues
