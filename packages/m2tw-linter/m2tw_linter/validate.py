"""Pre-launch static validator (`factory validate`) with official `.pack` fallback resolution."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import resolve_case_insensitive
from m2tw_indexer.parsers.edu import parse_edu_file
from m2tw_modeldb.modeldb import parse_modeldb_file
from m2tw_indexer.parsers.packfile import list_pack_entries


@dataclass
class ValidationIssue:
    severity: str  # "error" | "warning"
    category: str
    message: str


@dataclass
class ValidateReport:
    mod_dir: str
    errors: list[dict[str, str]]
    warnings: list[dict[str, str]]
    official_fallback_entries: int
    ok: bool

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _load_official_fallback_paths(config: FactoryConfig) -> set[str]:
    """Collect all lowercase relative paths provided by official vanilla/Kingdoms .pack indexes or game_root."""
    fallback: set[str] = set()

    # 1. From any indexed official_base in m2ex-data-vault/indexes/
    if config.indexes_dir.is_dir():
        for idx_file in config.indexes_dir.glob("*.json"):
            try:
                idx = json.loads(idx_file.read_text(encoding="utf-8"))
                if idx.get("tier") == "official_base":
                    for rel in idx.get("files", {}).keys():
                        fallback.add(rel.lower())
            except Exception:
                continue

    # 2. Fast header-only scan of vanilla packs/ if game_root is configured and fallback is still empty
    if not fallback and config.game_root and (config.game_root / "packs").is_dir():
        for pf in (config.game_root / "packs").glob("*.pack"):
            try:
                for e in list_pack_entries(pf):
                    fallback.add(e.rel_path.lower())
            except Exception:
                continue

    return fallback


def validate_mod_dir(mod_dir: Path | str, config: FactoryConfig) -> ValidateReport:
    """Run static integrity checks on an assembled M2EX mod directory."""
    root = Path(mod_dir).resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Mod directory does not exist: {root}")

    issues: list[ValidationIssue] = []
    fallback = _load_official_fallback_paths(config)

    def _exists_or_fallback(rel_posix: str) -> bool:
        norm = rel_posix.replace("\\", "/").lstrip("/")
        hit = resolve_case_insensitive(root, norm)
        if hit is not None and hit.is_file():
            return True
        if norm.lower() in fallback:
            return True
        if config.game_root:
            ghit = resolve_case_insensitive(config.game_root, norm)
            if ghit is not None and ghit.is_file():
                return True
        return False

    # 1. configuration.cfg check
    cfg_path = resolve_case_insensitive(root, "configuration.cfg")
    if cfg_path and cfg_path.is_file():
        cfg_txt = cfg_path.read_text(encoding="latin-1", errors="ignore")
        if re.search(r"^\s*disable_file_cache\s*=", cfg_txt, re.M):
            issues.append(ValidationIssue("warning", "config", "configuration.cfg contains unused M2EX option `disable_file_cache`."))
        if re.search(r"^\s*level\s*=\s*\*\s*(info|trace)", cfg_txt, re.M | re.I):
            issues.append(ValidationIssue("warning", "config", "configuration.cfg uses `level = * info/trace`, which can slow down startup."))
    else:
        issues.append(ValidationIssue("warning", "config", "configuration.cfg not found in mod root."))

    # 2. Sound cache check
    sounds_dir = resolve_case_insensitive(root, "data/sounds")
    events_dat = resolve_case_insensitive(root, "data/sounds/events.dat")
    if sounds_dir and sounds_dir.is_dir() and not (events_dat and events_dat.is_file()):
        issues.append(
            ValidationIssue(
                "warning",
                "sounds",
                "data/sounds/events.dat is missing; launch once with `--debug.snd_save_events=1` to build sound cache.",
            )
        )

    # 3. descr_religions.txt pip check
    rel_path = resolve_case_insensitive(root, "data/descr_religions.txt")
    if rel_path and rel_path.is_file():
        rtxt = rel_path.read_text(encoding="latin-1", errors="ignore")
        for m in re.finditer(r"pip_path\s+(\S+)", rtxt):
            pip_rel = f"data/{m.group(1)}"
            if not _exists_or_fallback(pip_rel):
                issues.append(ValidationIssue("error", "religion", f"Missing religion pip icon: {pip_rel}"))

    # 4. EDU <-> descr_sm_factions & modeldb cross-check
    factions_path = resolve_case_insensitive(root, "data/descr_sm_factions.txt")
    known_factions: set[str] = set()
    known_cultures: set[str] = set()
    if factions_path and factions_path.is_file():
        ftxt = factions_path.read_text(encoding="latin-1", errors="ignore")
        known_factions = {m.group(1).strip().lower() for m in re.finditer(r"^faction\s+([^,\r\n]+)", ftxt, re.M)}
        known_cultures = {m.group(1).strip().lower() for m in re.finditer(r"^culture\s+(\S+)", ftxt, re.M)}

    edu_path = resolve_case_insensitive(root, "data/export_descr_unit.txt")
    mdb_path = resolve_case_insensitive(root, "data/unit_models/battle_models.modeldb")
    if edu_path and edu_path.is_file() and mdb_path and mdb_path.is_file():
        edu = parse_edu_file(edu_path)
        mdb = parse_modeldb_file(mdb_path)
        missing_models = []
        bad_owners = []
        for u in edu:
            for mk in u.get("armour_models", []):
                if mk.lower() not in mdb:
                    missing_models.append(f"{u['type']} -> {mk}")
            if known_factions:
                for ow in u.get("ownership", []):
                    ol = ow.lower()
                    if ol not in known_factions and ol not in known_cultures and ol != "all":
                        bad_owners.append(f"{u['type']} -> {ow}")
        for mm in missing_models[:15]:
            issues.append(ValidationIssue("error", "edu_modeldb", f"Unit references model missing in modeldb: {mm}"))
        for bo in bad_owners[:15]:
            issues.append(ValidationIssue("warning", "edu_ownership", f"Unknown ownership token in EDU: {bo}"))

    # 5. data/text/*.txt UTF-16LE BOM check
    text_dir = resolve_case_insensitive(root, "data/text")
    if text_dir and text_dir.is_dir():
        for tf in sorted(text_dir.glob("*.txt")):
            raw = tf.read_bytes()
            if len(raw) >= 2 and raw[:2] != b"\xff\xfe":
                issues.append(
                    ValidationIssue(
                        "warning",
                        "text_encoding",
                        f"data/text/{tf.name} is not UTF-16LE with BOM (may show garbled text in M2TW).",
                    )
                )

    # 6. Squirrel script basic UTF-8 (no BOM) & brace balance check
    sq_dir = resolve_case_insensitive(root, "script/modules")
    if sq_dir and sq_dir.is_dir():
        for sf in sorted(sq_dir.glob("*.nut")):
            raw = sf.read_bytes()
            if raw.startswith(b"\xef\xbb\xbf"):
                issues.append(ValidationIssue("error", "squirrel", f"script/modules/{sf.name} has UTF-8 BOM (remove BOM)."))
            txt = raw.decode("utf-8", errors="ignore")
            # Strip // line comments, /* */ block comments, and quoted strings before brace balance check
            stripped = re.sub(r"//[^\r\n]*|/\*.*?\*/|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'", "", txt, flags=re.S)
            if stripped.count("{") != stripped.count("}"):
                issues.append(
                    ValidationIssue(
                        "error",
                        "squirrel",
                        f"script/modules/{sf.name} has unbalanced curly braces ({{={stripped.count('{')}, }}={stripped.count('}')}).",
                    )
                )

    errors = [asdict(x) for x in issues if x.severity == "error"]
    warnings = [asdict(x) for x in issues if x.severity == "warning"]
    return ValidateReport(
        mod_dir=str(root),
        errors=errors,
        warnings=warnings,
        official_fallback_entries=len(fallback),
        ok=(len(errors) == 0),
    )
