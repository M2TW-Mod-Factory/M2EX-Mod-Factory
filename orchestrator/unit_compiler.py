"""Compiler for `units_spec.json` layers inside `factory build`.

Transforms declarative Unit Studio specs into playable M2EX files:
  1. Patches `data/export_descr_unit.txt` (base_overrides + added_units in `shared` or `per_faction` mode)
  2. Copies referenced 3D `.mesh`/`.texture`/`.tga` dependencies directly from CAS into the output mod
  3. Appends missing `battle_models.modeldb` entries (sharing 1 modeldb entry across per_faction clones -> 0 extra VRAM)
  4. Injects `recruit_pool` lines into `data/export_descr_buildings.txt` when recruitment is configured
  5. Writes UTF-16LE `data/text/export_units.txt` with Native Endonym titles + `zh-TW/en/ja` localized details
"""

from __future__ import annotations

import json
import re
import shutil
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import CopyrightManifest
from m2tw_core.i18n import patch_m2tw_text_file, resolve_unit_strings
from m2tw_indexer.parsers.edu import parse_edu_text
from m2tw_modeldb.modeldb import parse_modeldb_text
from m2tw_indexer.reconstruct import load_mod_index
from orchestrator.mod_exporter import build_copyright_entry, infer_source_tier, write_copyright_manifest


@dataclass
class UnitCompileReport:
    specs_processed: int = 0
    base_overrides_applied: int = 0
    added_edu_entries: int = 0
    modeldb_entries_added: int = 0
    assets_copied: int = 0
    edb_pools_added: int = 0
    text_keys_written: int = 0
    warnings: list[str] = field(default_factory=list)
    copyright_manifest_path: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _slug(s: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_]+", "_", s).strip("_").lower()


def _replace_csv_fields(line: str, updates: dict[int, str]) -> str:
    m = re.match(r"^(\S+\s+)(.*)$", line)
    if not m:
        return line
    prefix, body = m.group(1), m.group(2)
    comment = ""
    if ";" in body:
        body, comment = body.split(";", 1)
        comment = ";" + comment
    parts = [p.strip() for p in body.split(",")]
    for idx, val in updates.items():
        while len(parts) <= idx:
            parts.append("0")
        parts[idx] = str(val)
    return f"{prefix}{', '.join(parts)}{comment}"


def _apply_edu_overrides(
    raw_block: str,
    *,
    new_type: str | None = None,
    new_dict: str | None = None,
    ownership: list[str] | None = None,
    stat_overrides: dict[str, Any] | None = None,
    armour_ug_models: list[str] | None = None,
) -> str:
    """Apply clean targeted edits to a single EDU unit block while preserving all other M2TW directives."""
    so = stat_overrides or {}
    lines = raw_block.splitlines()
    out: list[str] = []
    has_mount_line = False
    has_ownership_line = False
    has_armour_ug_line = False

    for ln in lines:
        low = ln.strip().lower()
        if new_type and low.startswith("type "):
            out.append(f"type             {new_type}")
            continue
        if new_dict and low.startswith("dictionary "):
            out.append(f"dictionary       {new_dict}      ; {new_type or new_dict}")
            continue
        if ownership is not None and low.startswith("ownership "):
            out.append(f"ownership        {', '.join(ownership)}")
            has_ownership_line = True
            continue
        if armour_ug_models and low.startswith("armour_ug_models "):
            out.append(f"armour_ug_models {', '.join(armour_ug_models)}")
            has_armour_ug_line = True
            continue
        if "soldier_count" in so and low.startswith("soldier "):
            out.append(_replace_csv_fields(ln, {1: str(int(so["soldier_count"]))}))
            continue
        if low.startswith("mount ") and "mount" in so:
            has_mount_line = True
            if so["mount"]:
                out.append(f"mount            {so['mount']}")
            # if mount cleared to empty string, omit line (dismounted)
            continue
        if low.startswith("stat_pri "):
            upd: dict[int, str] = {}
            if "pri_attack" in so or "stat_pri_attack" in so:
                upd[0] = str(int(so.get("pri_attack", so.get("stat_pri_attack"))))
            if "pri_charge" in so:
                upd[1] = str(int(so["pri_charge"]))
            if "pri_missile" in so:
                upd[2] = str(so["pri_missile"])
            if "pri_range" in so:
                upd[3] = str(int(so["pri_range"]))
            if "pri_ammo" in so or "ammo" in so:
                upd[4] = str(int(so.get("pri_ammo", so.get("ammo"))))
            if "pri_weapon_type" in so:
                upd[5] = str(so["pri_weapon_type"])
            if "pri_tech_type" in so:
                upd[6] = str(so["pri_tech_type"])
            out.append(_replace_csv_fields(ln, upd) if upd else ln)
            continue
        if low.startswith("stat_sec "):
            upd = {}
            if "sec_attack" in so:
                upd[0] = str(int(so["sec_attack"]))
            if "sec_charge" in so:
                upd[1] = str(int(so["sec_charge"]))
            if "sec_weapon_type" in so:
                upd[5] = str(so["sec_weapon_type"])
            out.append(_replace_csv_fields(ln, upd) if upd else ln)
            continue
        if low.startswith("stat_pri_armour "):
            upd = {}
            if "armour" in so:
                upd[0] = str(int(so["armour"]))
            if "defence_skill" in so:
                upd[1] = str(int(so["defence_skill"]))
            if "shield" in so:
                upd[2] = str(int(so["shield"]))
            out.append(_replace_csv_fields(ln, upd) if upd else ln)
            continue
        if low.startswith("stat_mental "):
            upd = {}
            if "morale" in so:
                upd[0] = str(int(so["morale"]))
            out.append(_replace_csv_fields(ln, upd) if upd else ln)
            continue
        if low.startswith("stat_cost "):
            upd = {}
            if "recruit_turns" in so:
                upd[0] = str(int(so["recruit_turns"]))
            if "recruit_cost" in so:
                upd[1] = str(int(so["recruit_cost"]))
            if "upkeep" in so:
                upd[2] = str(int(so["upkeep"]))
            out.append(_replace_csv_fields(ln, upd) if upd else ln)
            continue
        out.append(ln)

    if "mount" in so and so["mount"] and not has_mount_line:
        out.append(f"mount            {so['mount']}")
    if armour_ug_models and not has_armour_ug_line:
        out.append(f"armour_ug_models {', '.join(armour_ug_models)}")
    if ownership is not None and not has_ownership_line:
        out.append(f"ownership        {', '.join(ownership)}")
    return "\n".join(out)


def _extract_modeldb_raw_blocks(mdb_text: str) -> tuple[dict[str, str], int]:
    """Return ({model_name_lower: raw_block_text}, declared_model_count)."""
    lines = mdb_text.splitlines()
    parsed = parse_modeldb_text(mdb_text)
    blocks: dict[str, str] = {}
    for k, info in parsed.items():
        blocks[k] = "\n".join(lines[info["start_line"] - 1 : info["end_line"]])
    # Model count sits near top right after `22 serialization::archive 3 0 0` (typically line 1 or 2)
    decl_count = len(parsed)
    return blocks, decl_count


def _append_modeldb_entries(mdb_path: Path, new_blocks: dict[str, str]) -> int:
    """Append new modeldb blocks and update the Boost serialization entry counter at top of file."""
    if not new_blocks or not mdb_path.is_file():
        return 0
    raw = mdb_path.read_text(encoding="latin-1", errors="ignore")
    existing = parse_modeldb_text(raw)
    to_add = {k: blk for k, blk in new_blocks.items() if k not in existing}
    if not to_add:
        return 0

    lines = raw.splitlines()
    # Update model count in Boost header (first standalone integer line after header, usually line 1)
    updated_count = False
    for idx in range(min(5, len(lines))):
        m = re.match(r"^(\s*)(\d+)(\s*)$", lines[idx])
        if m:
            old_n = int(m.group(2))
            if abs(old_n - len(existing)) <= 50:
                lines[idx] = f"{m.group(1)}{old_n + len(to_add)}{m.group(3)}"
                updated_count = True
                break
    if not updated_count and lines and lines[0].startswith("22 serialization::archive"):
        # Sometimes count is last integer token on header line 0
        parts = lines[0].split()
        if parts and parts[-1].isdigit():
            parts[-1] = str(int(parts[-1]) + len(to_add))
            lines[0] = " ".join(parts)

    for blk in to_add.values():
        lines.append(blk)
    mdb_path.write_text("\n".join(lines) + "\n", encoding="latin-1")
    return len(to_add)


def _inject_edb_recruit_pools(edb_path: Path, entries: list[tuple[str, list[str], dict[str, Any]]]) -> int:
    """Append `recruit_pool` lines into matching building levels in `export_descr_buildings.txt`."""
    if not entries or not edb_path.is_file():
        return 0
    text = edb_path.read_text(encoding="latin-1", errors="ignore")
    added = 0
    for unit_type, factions, rec in entries:
        chain = (rec.get("building_chain") or "barracks").strip()
        init_pool = rec.get("initial_pool", 1)
        replenish = rec.get("replenish", 0.25)
        max_pool = rec.get("max_pool", 3)
        exp = rec.get("exp", 0)
        fac_str = ", ".join(factions) + ","
        pool_line = f'        recruit_pool "{unit_type}"  {init_pool}   {replenish}   {max_pool}  {exp}  requires factions {{ {fac_str} }}'

        # Locate `building <chain>` and inject into its first `capability {` block if not already present
        if f'recruit_pool "{unit_type}"' in text:
            continue
        pat = re.compile(rf"(building\s+{re.escape(chain)}\b[\s\S]*?capability\s*\{{)", re.I)
        m = pat.search(text)
        if m:
            insert_at = m.end()
            text = text[:insert_at] + "\n" + pool_line + text[insert_at:]
            added += 1
    if added:
        edb_path.write_text(text, encoding="latin-1")
    return added


def compile_unit_specs(
    spec_paths: list[Path],
    out_dir: Path,
    config: FactoryConfig,
    *,
    i18n_cfg: dict[str, Any] | None = None,
) -> UnitCompileReport:
    """Compile all `units_spec.json` files from enabled project layers into `out_dir`."""
    rep = UnitCompileReport()
    if not spec_paths:
        return rep

    icfg = i18n_cfg or {}
    ui_lang = icfg.get("ui_lang", "zh-TW")
    title_mode = icfg.get("title_mode", "native")
    prefix_loc = bool(icfg.get("detail_prefix_localized_name", True))

    edu_path = out_dir / "data" / "export_descr_unit.txt"
    mdb_path = out_dir / "data" / "unit_models" / "battle_models.modeldb"
    edb_path = out_dir / "data" / "export_descr_buildings.txt"
    txt_path = out_dir / "data" / "text" / "export_units.txt"

    if not edu_path.is_file():
        rep.warnings.append(f"EDU missing at {edu_path}; skipping unit_compiler.")
        return rep

    cat_path = config.catalog_dir / "units_catalog.json"
    catalog_units = json.loads(cat_path.read_text(encoding="utf-8")).get("units", {}) if cat_path.is_file() else {}

    edu_text = edu_path.read_text(encoding="latin-1", errors="ignore")
    parsed_base_edu = parse_edu_text(edu_text)
    existing_types = {u["type"].lower() for u in parsed_base_edu}

    # Cache source mod CAS indexes + EDU + modeldb blocks
    src_cache: dict[str, dict[str, Any]] = {}

    def _get_source_mod(mod_id: str) -> dict[str, Any]:
        if mod_id in src_cache:
            return src_cache[mod_id]
        idx = load_mod_index(mod_id, config)
        files = idx.get("files", {})
        files_lower = {k.lower(): (k, v) for k, v in files.items()}

        def _read_rel(rel_low: str) -> bytes | None:
            hit = files_lower.get(rel_low)
            if not hit:
                return None
            _, meta = hit
            root = config.data_objects_dir if meta["vault"] == "data" else config.media_objects_dir
            p = object_path(root, meta["sha256"])
            return p.read_bytes() if p.is_file() else None

        edu_raw = _read_rel("data/export_descr_unit.txt")
        edu_map: dict[str, dict[str, Any]] = {}
        if edu_raw:
            for u in parse_edu_text(edu_raw.decode("latin-1", errors="ignore")):
                edu_map[u["type"].lower()] = u
                if u.get("dictionary"):
                    edu_map[u["dictionary"].lower()] = u

        mdb_raw = _read_rel("data/unit_models/battle_models.modeldb")
        mdb_blocks: dict[str, str] = {}
        mdb_parsed: dict[str, dict[str, Any]] = {}
        if mdb_raw:
            mtxt = mdb_raw.decode("latin-1", errors="ignore")
            mdb_blocks, _ = _extract_modeldb_raw_blocks(mtxt)
            mdb_parsed = parse_modeldb_text(mtxt)

        bundle = {
            "files_lower": files_lower,
            "edu_map": edu_map,
            "mdb_blocks": mdb_blocks,
            "mdb_parsed": mdb_parsed,
            "tier": str(idx.get("tier") or ""),
            "source_notes": str(idx.get("source_notes") or ""),
        }
        src_cache[mod_id] = bundle
        return bundle

    manifest_entries: dict[str, dict[str, Any]] = {}
    now_iso = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

    def _record_manifest_asset(sha: str, mod_id: str, rel_path: str, tier: str = "", notes: str = "") -> None:
        if not sha or sha in manifest_entries:
            return
        src_tier, c_status = infer_source_tier(mod_id, tier)
        manifest_entries[sha] = build_copyright_entry(
            sha256=sha,
            source_tier=src_tier,
            copyright_status=c_status,
            observed_in_mods=[mod_id] if mod_id else [],
            imported_mod_filename=rel_path,
            mod_declared_credits=notes,
            generated_at=now_iso,
        )

    def _copy_cas_asset(
        files_lower: dict[str, tuple[str, dict[str, Any]]],
        rel_no_data: str,
        *,
        mod_id: str = "",
        tier: str = "",
        notes: str = "",
    ) -> bool:
        rel_low = rel_no_data.lower() if rel_no_data.lower().startswith("data/") else f"data/{rel_no_data.lower()}"
        hit = files_lower.get(rel_low)
        if not hit:
            return False
        orig_rel, meta = hit
        root = config.objects_dir_for_vault(meta["vault"])
        src_obj = object_path(root, meta["sha256"])
        if not src_obj.is_file():
            return False
        _record_manifest_asset(meta["sha256"], mod_id, orig_rel, tier, notes)
        dst = out_dir / Path(*orig_rel.split("/"))
        if dst.is_file() and dst.stat().st_size == meta["size"]:
            return False
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_obj, dst)
        rep.assets_copied += 1
        return True

    new_edu_blocks: list[str] = []
    new_mdb_blocks: dict[str, str] = {}
    edb_entries: list[tuple[str, list[str], dict[str, Any]]] = []
    text_updates: dict[str, str] = {}

    for sp in spec_paths:
        spec = json.loads(sp.read_text(encoding="utf-8"))
        rep.specs_processed += 1

        # 1. Base unit overrides (modify existing EDU blocks in place)
        for ov in spec.get("base_overrides", []):
            target_type = (ov.get("base_unit_type") or "").strip()
            if not target_type:
                continue
            hit_u = next((u for u in parsed_base_edu if u["type"].lower() == target_type.lower()), None)
            if not hit_u:
                rep.warnings.append(f"base_override target '{target_type}' not found in base EDU")
                continue
            patched_blk = _apply_edu_overrides(
                hit_u["raw_block"],
                ownership=ov.get("ownership"),
                stat_overrides=ov.get("stat_overrides"),
                armour_ug_models=ov.get("armour_ug_models"),
            )
            edu_text = edu_text.replace(hit_u["raw_block"], patched_blk, 1)
            rep.base_overrides_applied += 1

            if ov.get("native_name") or ov.get("i18n"):
                dkey = hit_u["dictionary"]
                text_updates.update(
                    resolve_unit_strings(
                        dict_key=dkey,
                        native_name=ov.get("native_name", ""),
                        i18n_map=ov.get("i18n"),
                        orig_name=target_type,
                        ui_lang=ui_lang,
                        title_mode=title_mode,
                        detail_prefix_localized_name=prefix_loc,
                    )
                )

        # 2. Added units (shared or per_faction naming, sharing 1 modeldb entry)
        for au in spec.get("added_units", []):
            asset_id = au.get("source_asset_id", "")
            cat_u = catalog_units.get(asset_id)
            if not cat_u:
                rep.warnings.append(f"added_unit '{au.get('id')}' references unknown catalog asset '{asset_id}'")
                continue

            src_mod = cat_u["source_mod"]
            try:
                bundle = _get_source_mod(src_mod)
            except FileNotFoundError:
                rep.warnings.append(f"Source mod index '{src_mod}' not found for '{asset_id}'")
                continue

            src_edu = bundle["edu_map"].get(cat_u.get("original_type", "").lower()) or bundle["edu_map"].get(
                cat_u.get("dictionary", "").lower()
            )
            if not src_edu:
                rep.warnings.append(f"Source EDU entry missing for '{asset_id}' in '{src_mod}'")
                continue

            # Copy all referenced 3D meshes, textures, normals, sprites, and modeldb entries ONCE
            model_keys = src_edu.get("armour_models") or ([src_edu["soldier_model"]] if src_edu.get("soldier_model") else [])
            for mk in model_keys:
                mkl = mk.lower()
                if mkl in bundle["mdb_blocks"]:
                    new_mdb_blocks[mkl] = bundle["mdb_blocks"][mkl]
                mp = bundle["mdb_parsed"].get(mkl)
                if mp:
                    for rel in mp.get("meshes", []) + mp.get("textures", []) + mp.get("normals", []) + mp.get("sprites", []):
                        _copy_cas_asset(
                            bundle["files_lower"],
                            rel,
                            mod_id=src_mod,
                            tier=bundle.get("tier", ""),
                            notes=bundle.get("source_notes", ""),
                        )

            # Copy unit card & info card for target factions
            src_card_sha = cat_u.get("unit_card_sha256")
            src_info_sha = cat_u.get("info_card_sha256")

            naming_mode = au.get("naming_mode", "shared")
            fac_specs = au.get("factions", [])
            recruit_cfg = au.get("recruit") or {}
            base_slug = _slug(au.get("id") or cat_u.get("dictionary") or asset_id)

            if naming_mode == "per_faction":
                for fs in fac_specs:
                    fid = fs["faction_id"]
                    u_type = f"{au.get('id', base_slug)}_{fid}".replace("_", " ").title()
                    # Prefer clean ASCII EDU type identifier; display name lives in UTF-16 export_units.txt!
                    u_dict = f"{base_slug}_{_slug(fid)}"
                    if u_type.lower() in existing_types:
                        u_type = f"{u_type} Custom"
                    existing_types.add(u_type.lower())

                    merged_stats = {**(au.get("stat_overrides") or {}), **(fs.get("stat_overrides") or {})}
                    blk = _apply_edu_overrides(
                        src_edu["raw_block"],
                        new_type=u_type,
                        new_dict=u_dict,
                        ownership=[fid],
                        stat_overrides=merged_stats,
                        armour_ug_models=fs.get("armour_ug_models") or au.get("armour_ug_models"),
                    )
                    new_edu_blocks.append(blk)
                    rep.added_edu_entries += 1

                    _install_unit_cards(out_dir, config, [fid], u_dict, src_card_sha, src_info_sha)
                    if recruit_cfg:
                        edb_entries.append((u_type, [fid], recruit_cfg))
                    text_updates.update(
                        resolve_unit_strings(
                            dict_key=u_dict,
                            native_name=fs.get("native_name") or cat_u.get("orig_name") or u_type,
                            i18n_map=fs.get("i18n") or au.get("i18n"),
                            orig_name=cat_u.get("orig_name", ""),
                            orig_desc=cat_u.get("orig_desc", ""),
                            orig_desc_short=cat_u.get("orig_desc_short", ""),
                            ui_lang=ui_lang,
                            title_mode=title_mode,
                            detail_prefix_localized_name=prefix_loc,
                        )
                    )
            else:
                # Shared naming: 1 EDU entry with ownership = all target factions
                fids = [fs["faction_id"] for fs in fac_specs] or cat_u.get("ownership", [])
                shared = au.get("shared") or {}
                u_type = (shared.get("edu_type") or au.get("id") or cat_u["original_type"]).replace("_", " ").strip()
                u_dict = base_slug
                if u_type.lower() in existing_types:
                    u_type = f"{u_type} ({base_slug})"
                existing_types.add(u_type.lower())

                merged_stats = {**(au.get("stat_overrides") or {}), **(shared.get("stat_overrides") or {})}
                blk = _apply_edu_overrides(
                    src_edu["raw_block"],
                    new_type=u_type,
                    new_dict=u_dict,
                    ownership=fids,
                    stat_overrides=merged_stats,
                    armour_ug_models=au.get("armour_ug_models"),
                )
                new_edu_blocks.append(blk)
                rep.added_edu_entries += 1

                _install_unit_cards(out_dir, config, fids, u_dict, src_card_sha, src_info_sha)
                if recruit_cfg and fids:
                    edb_entries.append((u_type, fids, recruit_cfg))
                text_updates.update(
                    resolve_unit_strings(
                        dict_key=u_dict,
                        native_name=shared.get("native_name") or au.get("native_name") or cat_u.get("orig_name") or u_type,
                        i18n_map=shared.get("i18n") or au.get("i18n"),
                        orig_name=cat_u.get("orig_name", ""),
                        orig_desc=cat_u.get("orig_desc", ""),
                        orig_desc_short=cat_u.get("orig_desc_short", ""),
                        ui_lang=ui_lang,
                        title_mode=title_mode,
                        detail_prefix_localized_name=prefix_loc,
                    )
                )

    if new_edu_blocks or rep.base_overrides_applied:
        if new_edu_blocks:
            edu_text = edu_text.rstrip() + "\n\n; === M2EX-Mod-Factory Compiled Units ===\n\n" + "\n\n".join(new_edu_blocks) + "\n"
        edu_path.write_text(edu_text, encoding="latin-1")

    rep.modeldb_entries_added = _append_modeldb_entries(mdb_path, new_mdb_blocks)
    rep.edb_pools_added = _inject_edb_recruit_pools(edb_path, edb_entries)
    rep.text_keys_written = patch_m2tw_text_file(txt_path, text_updates)
    if rep.text_keys_written > 0:
        # Remove stale .strings.bin so M2TW/M2EX reads the newly patched export_units.txt
        text_dir = out_dir / "data" / "text"
        if text_dir.is_dir():
            for stale_bin in text_dir.rglob("export_units.txt.strings.bin"):
                if stale_bin.is_file():
                    stale_bin.unlink()
            # Also sync locale subfolders (e.g. data/text/english/export_units.txt) if present
            for loc_txt in text_dir.glob("*/export_units.txt"):
                if loc_txt.is_file():
                    patch_m2tw_text_file(loc_txt, text_updates)
    manifest = CopyrightManifest(
        mod_name=out_dir.name,
        generated_at=now_iso,
        entries=list(manifest_entries.values()),
    )
    cm_json_path, _ = write_copyright_manifest(out_dir, manifest)
    rep.copyright_manifest_path = str(cm_json_path)
    return rep


def _resolve_card_blob(config: FactoryConfig, sha: str) -> Path | None:
    for root_dir in (config.unit_cards_dir, config.media_objects_dir):
        cand = object_path(root_dir, sha)
        if cand.is_file():
            return cand
    return None


def _install_unit_cards(
    out_dir: Path,
    config: FactoryConfig,
    factions: list[str],
    u_dict: str,
    card_sha: str | None,
    info_sha: str | None,
) -> None:
    if card_sha:
        src = _resolve_card_blob(config, card_sha)
        if src is not None:
            for fid in factions:
                dst = out_dir / "data" / "ui" / "units" / fid / f"#{u_dict}.tga"
                if not dst.is_file():
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
    if info_sha:
        src = _resolve_card_blob(config, info_sha)
        if src is not None:
            for fid in factions:
                dst = out_dir / "data" / "ui" / "unit_info" / fid / f"{u_dict}_info.tga"
                if not dst.is_file():
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
