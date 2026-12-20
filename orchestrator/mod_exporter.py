"""Declarative JSON Mod Spec Exporter & Roundtrip Compiler (`m2ex.mod_spec.v1`)."""

from __future__ import annotations

import copy
import gzip
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.canonical import canonical_sha256
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import CopyrightManifest, DiagnosticReport
from m2tw_indexer import db as fdb
from m2tw_indexer.parsers.campaign_data import (
    parse_ancillaries_text,
    parse_character_traits_text,
    parse_descr_climates_text,
    parse_descr_regions_text,
    parse_descr_sm_resources_text,
    parse_descr_strat_text,
)
from m2tw_indexer.parsers.campaign_serializer import (
    serialize_ancillaries_text,
    serialize_character_traits_text,
    serialize_descr_climates_text,
    serialize_descr_cultures_text,
    serialize_descr_mount_text,
    serialize_descr_regions_text,
    serialize_descr_sm_factions_text,
    serialize_descr_sm_resources_text,
    serialize_descr_strat_text,
    serialize_export_units_bytes,
)
from m2tw_indexer.parsers.cultures import parse_descr_cultures_full
from m2tw_indexer.parsers.edb import merge_unit_recruits_into_edb, serialize_edb_building
from m2tw_indexer.parsers.factions import parse_descr_sm_factions_text
from m2tw_indexer.parsers.script_parser import compile_m2tw_script, parse_m2tw_script
from m2tw_indexer.parsers.units_text import parse_export_units_text
from m2tw_linter.limits_audit import audit_mod_limits
from orchestrator.ui_art_registry import (
    apply_ui_art_overrides,
    build_ui_art_registry_from_file_rows,
    classify_ui_art_category,
    reconstruct_ui_art_from_registry,
)
from orchestrator.asset_domain_registry import (
    apply_domain_overrides,
    classify_asset_domain,
    normalize_domain_rel_path,
    reconstruct_domain_assets_from_registry,
)

from orchestrator.exporter import (
    _SQUIRREL_PHASE_RULES,
    _collect_spec_copyright_manifest,
    _extract_squirrel_handler_body,
    _len_str,
    _patch_descr_sounds_accents,
    _read_vault_bytes,
    _read_vault_text,
    _resolve_region_settlement_tiles,
    _run_generator_lint_gate,
    _sanitize_descr_strat_doc,
    _serialize_edu_doc,
    _serialize_modeldb_doc,
    _strip_data_prefix,
    _strip_edu_comments,
    audit_mod_spec,
    build_copyright_entry,
    infer_source_tier,
    verify_edu_modeldb_refs,
    verify_faction_and_tag_switch_outputs,
    verify_squirrel_phase_safety,
    verify_squirrel_scripts,
    write_copyright_manifest,
)


def export_vanilla_spec_json(
    cfg: FactoryConfig,
    mod_id: str = "vanilla@m2tw",
) -> dict[str, Any]:
    """Export EDU, EDB + recruitment links, modeldb, mount, and parameterized scripts into a JSON spec."""
    conn = fdb.connect(cfg, readonly=True)
    try:
        rows = conn.execute(
            """
            SELECT r.kind, r.record_key, r.record_sha256, r.source_file_sha256,
                   c.doc_json, b.vault
            FROM mod_record_refs r
            JOIN config_records c ON r.record_sha256 = c.record_sha256
            JOIN blobs b ON r.source_file_sha256 = b.sha256
            WHERE r.mod_id = ?
            ORDER BY r.kind, r.record_key
            """,
            (mod_id,),
        ).fetchall()

        edu_units: list[dict[str, Any]] = []
        edb_buildings: dict[str, dict[str, Any]] = {}
        recruitment_links: list[dict[str, Any]] = []
        modeldb_models: dict[str, dict[str, Any]] = {}
        mounts: dict[str, dict[str, Any]] = {}

        modeldb_source_lines: dict[str, list[str]] = {}

        for row in rows:
            kind = row["kind"]
            rkey = row["record_key"]
            rsha = row["record_sha256"]
            src_sha = row["source_file_sha256"]
            vault = row["vault"]
            doc = json.loads(row["doc_json"])

            if kind == "edu":
                edu_units.append({"record_sha256": rsha, "key": rkey, **doc})
            elif kind == "edb":
                edb_buildings[rkey] = {"record_sha256": rsha, **doc}
                for lname, lvl in (doc.get("levels") or {}).items():
                    for rp in lvl.get("recruit_pools") or []:
                        recruitment_links.append(
                            {
                                "building": doc.get("building", rkey),
                                "level": lname,
                                "unit": rp.get("unit", ""),
                                "initial": rp.get("initial", 1),
                                "rate": rp.get("rate", 0.25),
                                "max": rp.get("max", 2),
                                "exp": rp.get("exp", 0),
                                "requires": rp.get("requires", ""),
                            }
                        )
            elif kind == "modeldb":
                if src_sha not in modeldb_source_lines:
                    txt = _read_vault_text(cfg, src_sha, vault)
                    modeldb_source_lines[src_sha] = txt.splitlines() if txt else []
                src_lines = modeldb_source_lines[src_sha]
                s_ln = int(doc.get("start_line") or 0)
                e_ln = int(doc.get("end_line") or 0)
                raw_block = ""
                if src_lines and 1 <= s_ln <= e_ln <= len(src_lines):
                    raw_block = "\n".join(src_lines[s_ln - 1 : e_ln]).strip()
                entry = {"record_sha256": rsha, **doc}
                if raw_block:
                    entry["raw_block"] = raw_block
                modeldb_models[rkey] = entry
            elif kind == "mount":
                mounts[rkey] = {"record_sha256": rsha, **doc}

        # Export parameterized script_template files for this mod
        script_rows = conn.execute(
            """
            SELECT f.rel_path, f.sha256, b.vault
            FROM files f
            JOIN blobs b ON f.sha256 = b.sha256
            WHERE f.mod_id = ?
            ORDER BY f.rel_path
            """,
            (mod_id,),
        ).fetchall()

        scripts: list[dict[str, Any]] = []
        for srow in script_rows:
            rel_path = str(srow["rel_path"]).replace("\\", "/")
            _kind, role_tag = fdb._classify_asset(rel_path)
            if role_tag != "script_template":
                continue
            txt = _read_vault_text(cfg, srow["sha256"], srow["vault"])
            if txt is None:
                continue
            parsed = parse_m2tw_script(txt)
            scripts.append(
                {
                    "rel_path": rel_path,
                    "source_sha256": srow["sha256"],
                    "template_sha256": canonical_sha256({"template": parsed["template"]}),
                    "template": parsed["template"],
                    "params": parsed["params"],
                    "counters": parsed["counters"],
                    "balance": parsed["balance"],
                }
            )
    finally:
        conn.close()

    return {
        "schema_version": "m2ex.mod_spec.v1",
        "mod_id": mod_id,
        "edu": {"units": edu_units},
        "edb": {
            "buildings": edb_buildings,
            "recruitment_links": recruitment_links,
        },
        "modeldb": {"models": modeldb_models},
        "mount": {"mounts": mounts},
        "scripts": scripts,
    }


def compile_squirrel_unit_bootstrap(
    units: list[dict[str, Any]],
    mod_id: str,
    out_dir: str | Path,
    *,
    key_base: int = 10000,
    generate_sprites: list[str] | None = None,
    voice_sets: dict[str, list[str]] | None = None,
    garrison_seeds: list[dict[str, Any]] | None = None,
    clone_faction_ownerships: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    """Emit M2EX Squirrel incremental unit files (`script/manifest.nut`, `script/lib/m2ex_factory.nut`, `script/main.nut`, `data/custom_units/*.txt`)."""
    from orchestrator.squirrel_modules import (
        render_m2ex_factory_lib_nut,
        render_squirrel_main_nut,
        render_squirrel_manifest_nut,
        sanitize_mod_id,
    )

    out_path = Path(out_dir)
    data_dir = out_path / "data"
    script_dir = out_path / "script"
    lib_dir = script_dir / "lib"
    custom_dir = data_dir / "custom_units"
    lib_dir.mkdir(parents=True, exist_ok=True)
    custom_dir.mkdir(parents=True, exist_ok=True)

    safe_mod_id = sanitize_mod_id(mod_id)
    files_written: list[str] = []
    unit_rel_paths: list[str] = []

    for idx, u in enumerate(units):
        slug = re.sub(r"[^A-Za-z0-9_]+", "_", str(u.get("dictionary") or u.get("type") or f"unit_{idx + 1}")).strip("_")
        slug = slug or f"unit_{idx + 1}"
        rel_txt = f"data/custom_units/{idx + 1:02d}_{slug}.txt"
        block = _strip_edu_comments(_serialize_edu_doc(u))
        target = out_path / rel_txt
        target.write_bytes((block + "\n").encode("utf-8"))
        files_written.append(str(target))
        unit_rel_paths.append(rel_txt)

    manifest_path = script_dir / "manifest.nut"
    manifest_path.write_bytes(render_squirrel_manifest_nut(safe_mod_id).encode("utf-8"))
    files_written.append(str(manifest_path))

    lib_path = lib_dir / "m2ex_factory.nut"
    lib_path.write_bytes(render_m2ex_factory_lib_nut().encode("utf-8"))
    files_written.append(str(lib_path))

    sprites = [str(s).strip() for s in (generate_sprites or []) if str(s).strip()]
    main_path = script_dir / "main.nut"
    main_text = render_squirrel_main_nut(
        unit_rel_paths,
        key_base=key_base,
        generate_sprites=sprites,
        voice_sets=voice_sets,
        garrison_seeds=garrison_seeds,
        clone_faction_ownerships=clone_faction_ownerships,
    )
    main_path.write_bytes(main_text.encode("utf-8"))
    files_written.append(str(main_path))

    return {
        "manifest": {
            "name": safe_mod_id,
            "entry": "main",
            "apiVersion": 1,
        },
        "hook": "unitDbParsed",
        "units_from_file": [
            {"path": p, "key": int(key_base) + idx} for idx, p in enumerate(unit_rel_paths)
        ],
        "generate_sprites": sprites,
        "files_written": files_written,
    }


def compile_unit_text_and_voices(
    units: list[dict[str, Any]],
    out_dir: str | Path,
    *,
    voice_mappings: dict[str, str] | None = None,
) -> list[str]:
    """Generate `data/text/export_units.txt` (UTF-16LE BOM) and optional `data/unit_campaign_voicelines.txt`."""
    out_path = Path(out_dir)
    written: list[str] = []

    text_lines: list[str] = []
    seen_dict: set[str] = set()
    v_map: dict[str, str] = {str(k): str(v) for k, v in (voice_mappings or {}).items() if k and v}

    for u in units:
        if u.get("raw_block"):
            continue
        udict = str(u.get("dictionary") or "").strip()
        utype = str(u.get("type") or udict).strip()
        if u.get("voice_set") and utype:
            v_map.setdefault(utype, str(u["voice_set"]).strip())
        if not udict or udict in seen_dict:
            continue
        seen_dict.add(udict)
        disp = str(u.get("display_name") or utype or udict).replace("\r", " ").replace("\n", " ")
        descr = str(u.get("descr") or f"{disp} - Custom unit forged by M2EX Mod Factory.").replace("\r", " ").replace("\n", " ")
        short_d = str(u.get("descr_short") or disp).replace("\r", " ").replace("\n", " ")
        text_lines.append(f"{{{udict}}}\t{disp}")
        text_lines.append(f"{{{udict}_descr}}\t{descr}")
        text_lines.append(f"{{{udict}_descr_short}}\t{short_d}")

    if text_lines:
        text_dir = out_path / "data" / "text"
        text_dir.mkdir(parents=True, exist_ok=True)
        eu_txt = text_dir / "export_units.txt"
        body = "¬\r\n" + "\r\n".join(text_lines) + "\r\n"
        eu_txt.write_bytes(b"\xff\xfe" + body.encode("utf-16-le"))
        written.append(str(eu_txt))

    if v_map:
        data_dir = out_path / "data"
        data_dir.mkdir(parents=True, exist_ok=True)
        vc_txt = data_dir / "unit_campaign_voicelines.txt"
        vc_lines = ["; Auto-generated by M2EX-Mod-Factory"] + [f"{k} = {v}" for k, v in v_map.items()]
        vc_txt.write_bytes(("\n".join(vc_lines) + "\n").encode("utf-8"))
        written.append(str(vc_txt))

    return written


def compile_mod_from_spec_json(
    cfg: FactoryConfig,
    spec: dict[str, Any],
    out_dir: str | Path,
    *,
    target_runtime: str | None = None,
    m2ex_version: str | None = None,
    standalone: bool = False,
    check_lint: bool = True,
) -> dict[str, Any]:
    """Compile a declarative JSON mod spec into playable M2TW files in ``out_dir``."""
    if "units" in spec and "edu" not in spec:
        raise ValueError(
            "Invalid mod spec: top-level 'units' is not supported; nest unit records under 'edu.units'."
        )
    if spec.get("features") and spec.get("base_mod_id") and spec.get("auto_seed_features", True):
        from orchestrator.feature_preset_builder import seed_feature_defaults_from_base

        seeded = seed_feature_defaults_from_base(
            cfg,
            str(spec["base_mod_id"]),
            dict(spec["features"]),
        )
        merged = copy.deepcopy(seeded)
        for k, v in spec.items():
            if isinstance(v, dict) and isinstance(merged.get(k), dict):
                base_d = copy.deepcopy(merged[k])
                for sk, sv in v.items():
                    if isinstance(sv, dict) and isinstance(base_d.get(sk), dict):
                        base_d[sk].update(sv)
                    else:
                        base_d[sk] = copy.deepcopy(sv)
                merged[k] = base_d
            else:
                merged[k] = copy.deepcopy(v)
        spec = merged
    out_path = Path(out_dir)
    data_dir = out_path / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    files_written: list[str] = []
    export_mode = str(spec.get("export_mode") or "legacy_edu").strip().lower()
    squirrel_report: dict[str, Any] | None = None

    # 1. Compile unit definitions (legacy full export_descr_unit.txt OR M2EX Squirrel incremental)
    edu_units = (spec.get("edu") or {}).get("units") or []
    if export_mode == "m2ex_squirrel":
        custom_units = spec.get("custom_units") or [u for u in edu_units if not u.get("raw_block")]
        if custom_units:
            mod_id = str(spec.get("mod_id") or spec.get("mod_name") or out_path.name or "m2ex_custom_mod")
            sq_boot = spec.get("squirrel_bootstrap") or {}
            _clone_own: list[dict[str, str]] = []
            for _nf in list(spec.get("new_factions") or []) + list(spec.get("reserve_factions") or []):
                _fn = str(_nf.get("faction") or "").strip()
                _tp = str(_nf.get("template") or "").strip()
                if _fn and _tp and _fn != _tp:
                    _clone_own.append({"faction": _fn, "template": _tp})
            squirrel_report = compile_squirrel_unit_bootstrap(
                custom_units,
                mod_id,
                out_path,
                generate_sprites=sq_boot.get("generate_sprites"),
                voice_sets=sq_boot.get("voice_sets"),
                garrison_seeds=sq_boot.get("garrison_seeds"),
                clone_faction_ownerships=_clone_own,
            )
            files_written.extend(squirrel_report["files_written"])
        if spec.get("logistics") or spec.get("refit_chains"):
            from orchestrator.squirrel_logistics import emit_logistics_squirrel_modules

            logi_cfg = dict(spec.get("logistics") or {})
            if spec.get("refit_chains") and "refit_chains" not in logi_cfg:
                logi_cfg["refit_chains"] = spec["refit_chains"]
            if "unit_max_armour" not in logi_cfg:
                unit_max_armour: dict[str, int] = {}
                try:
                    db_p = fdb.db_path(cfg)
                    if db_p.is_file():
                        _base_mid = str(spec.get("base_mod_id") or "vanilla@m2tw").strip()
                        conn = fdb.connect(cfg, readonly=True)
                        try:
                            for (u_str,) in conn.execute(
                                "SELECT cr.doc_json FROM config_records cr "
                                "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                                "WHERE mr.mod_id = ? AND cr.kind = 'edu'",
                                (_base_mid,),
                            ).fetchall():
                                u_doc = json.loads(u_str)
                                uname = str(u_doc.get("type") or "").strip()
                                if uname:
                                    tiers = u_doc.get("armour_ug_levels") or u_doc.get("armour_models") or []
                                    unit_max_armour[uname] = max(0, len(tiers) - 1) if isinstance(tiers, list) and tiers else 0
                        finally:
                            conn.close()
                except Exception:
                    pass
                for cu in list(custom_units or []) + list(edu_units or []):
                    if isinstance(cu, dict):
                        uname = str(cu.get("type") or "").strip()
                        if uname:
                            tiers = cu.get("armour_ug_levels") or cu.get("armour_models") or []
                            unit_max_armour[uname] = max(0, len(tiers) - 1) if isinstance(tiers, list) and tiers else 0
                logi_cfg["unit_max_armour"] = unit_max_armour
            files_written.extend(emit_logistics_squirrel_modules(out_path, logi_cfg))
        if spec.get("tech"):
            from orchestrator.squirrel_tech import emit_tech_squirrel_module

            files_written.extend(emit_tech_squirrel_module(out_path, spec.get("tech")))
        reinc_rules = spec.get("reincarnation_rules")
        mongol_cfg = spec.get("mongol_invasion")
        hoi_events = spec.get("hoi_events")
        ai_refit_chains = spec.get("ai_refit_chains") or (
            spec.get("refit_chains") if (spec.get("logistics") or {}).get("ai_auto_refit") else None
        )
        rearm_chains = spec.get("rearm_chains")
        rearm_edges = spec.get("rearm_edges")
        rearm_policy = spec.get("rearm_policy")
        upgrade_chains = spec.get("upgrade_chains")
        include_player_actions = bool(spec.get("logistics") or spec.get("refit_chains"))
        if reinc_rules or mongol_cfg or ai_refit_chains or hoi_events or include_player_actions or rearm_chains or rearm_edges or rearm_policy or upgrade_chains:
            from orchestrator.squirrel_campaigns import emit_campaign_squirrel_modules

            files_written.extend(
                emit_campaign_squirrel_modules(
                    out_path,
                    reincarnation_rules=reinc_rules,
                    mongol_invasion=mongol_cfg,
                    ai_refit_chains=ai_refit_chains,
                    hoi_events=hoi_events,
                    include_player_actions=include_player_actions,
                    rearm_chains=rearm_chains,
                    upgrade_chains=upgrade_chains,
                    rearm_edges=rearm_edges,
                    rearm_policy=rearm_policy,
                )
            )
        if spec.get("transpile_campaign_script"):
            from orchestrator.script_transpiler import transpile_campaign_script

            tr_res = transpile_campaign_script(str(spec["transpile_campaign_script"]))
            tr_dir = out_path / "script" / "modules"
            tr_dir.mkdir(parents=True, exist_ok=True)
            tr_path = tr_dir / "migrated_campaign.nut"
            tr_path.write_bytes(tr_res["nut_text"].encode("utf-8"))
            files_written.append(str(tr_path))
        clear_camp = spec.get("clear_legacy_campaign_script")
        if clear_camp:
            from orchestrator.script_transpiler import render_empty_campaign_script_stub

            c_list = [clear_camp] if isinstance(clear_camp, str) else list(clear_camp)
            stub = render_empty_campaign_script_stub().encode("utf-8")
            for cname in c_list:
                cs_path = data_dir / "world" / "maps" / "campaign" / str(cname).strip() / "campaign_script.txt"
                cs_path.parent.mkdir(parents=True, exist_ok=True)
                cs_path.write_bytes(stub)
                files_written.append(str(cs_path))
        dex_overrides = dict(spec.get("descr_ex") or {}) if isinstance(spec.get("descr_ex"), dict) else {}
        new_factions = list(spec.get("new_factions") or [])
        reserve_factions = list(spec.get("reserve_factions") or [])
        if new_factions or reserve_factions:
            base_mod = str(spec.get("base_mod_id") or "vanilla@m2tw").strip()
            camp_pref = str(spec.get("campaign") or "imperial_campaign").strip()
            factions_map: dict[str, dict[str, Any]] = copy.deepcopy(spec.get("factions") or {})
            strat_doc: dict[str, Any] = copy.deepcopy(spec.get("descr_strat") or {})
            region_tiles: dict[str, tuple[int, int]] = {}
            try:
                db_p = fdb.db_path(cfg)
                if db_p.is_file():
                    conn = fdb.connect(cfg, readonly=True)
                    try:
                        if not factions_map:
                            f_rows = conn.execute(
                                "SELECT cr.doc_json FROM config_records cr "
                                "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                                "WHERE mr.mod_id = ? AND cr.kind = 'faction' ORDER BY mr.rowid",
                                (base_mod,),
                            ).fetchall()
                            for (f_str,) in f_rows:
                                f_doc = json.loads(f_str)
                                fn = str(f_doc.get("faction") or "").strip()
                                if fn:
                                    factions_map[fn] = f_doc
                        if not strat_doc:
                            s_row = conn.execute(
                                "SELECT cr.doc_json FROM config_records cr "
                                "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                                "WHERE mr.mod_id = ? AND cr.kind = 'descr_strat' AND mr.record_key = ? LIMIT 1",
                                (base_mod, camp_pref),
                            ).fetchone() or conn.execute(
                                "SELECT cr.doc_json FROM config_records cr "
                                "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                                "WHERE mr.mod_id = ? AND cr.kind = 'descr_strat' ORDER BY mr.rowid LIMIT 1",
                                (base_mod,),
                            ).fetchone()
                            if s_row:
                                strat_doc = json.loads(s_row[0])
                        if strat_doc and any(isinstance(nf, dict) and nf.get("starting_settlements") for nf in new_factions):
                            region_tiles = _resolve_region_settlement_tiles(conn, cfg, base_mod)
                    finally:
                        conn.close()
            except Exception:
                pass

            if factions_map:
                for nf in new_factions:
                    if not isinstance(nf, dict):
                        continue
                    fname = str(nf.get("faction") or "").strip()
                    if not fname:
                        continue
                    tpl_name = str(nf.get("template") or "hre")
                    tpl = copy.deepcopy(factions_map.get(tpl_name) or next(iter(factions_map.values())))
                    tpl["faction"] = fname
                    if nf.get("culture"):
                        tpl["culture"] = nf["culture"]
                    if nf.get("religion"):
                        tpl["religion"] = nf["religion"]
                    if nf.get("primary_colour"):
                        tpl["primary_colour"] = nf["primary_colour"]
                    if nf.get("secondary_colour"):
                        tpl["secondary_colour"] = nf["secondary_colour"]
                    factions_map[fname] = tpl

                    if strat_doc:
                        play = list(strat_doc.get("playable") or [])
                        nonplay = list(strat_doc.get("nonplayable") or [])
                        if nf.get("playable", True):
                            if fname not in play:
                                play.append(fname)
                            strat_doc["playable"] = play
                        else:
                            if fname not in nonplay and fname not in play:
                                nonplay.append(fname)
                            strat_doc["nonplayable"] = nonplay

                        sf_map = dict(strat_doc.get("factions") or {})
                        want_regions = {str(r).strip() for r in (nf.get("starting_settlements") or []) if str(r).strip()}
                        moved_setts = []
                        if want_regions:
                            for owner_doc in sf_map.values():
                                kept = []
                                for s_item in owner_doc.get("settlements") or []:
                                    if str(s_item.get("region") or "").strip() in want_regions:
                                        moved_setts.append(s_item)
                                    else:
                                        kept.append(s_item)
                                owner_doc["settlements"] = kept
                        chars = list(nf.get("characters") or [])
                        if not chars and isinstance(nf.get("leader"), dict):
                            ld = nf["leader"]
                            chars.append({
                                "name": str(ld.get("name") or "Grand Master"),
                                "type": "named character",
                                "age": int(ld.get("age", 40)),
                                "gender": "male",
                                "is_leader": True,
                                "is_heir": False,
                                "x": int(ld.get("x", 155)),
                                "y": int(ld.get("y", 155)),
                                "label": "",
                                "portrait": "",
                                "sub_faction": "",
                                "ancillaries": [],
                                "traits": [
                                    {"trait": "Factionleader", "level": 1},
                                    {"trait": "GoodCommander", "level": 2},
                                    {"trait": "ReligionStarter", "level": 1},
                                ],
                                "army": list(ld.get("army") or [{"unit": "NE Bodyguard", "exp": 1, "armour": 0, "weapon_lvl": 0}]),
                            })
                        if want_regions:
                            moved_tiles: set[tuple[int, int]] = set()
                            for rname in want_regions:
                                if rname in region_tiles:
                                    moved_tiles.add(region_tiles[rname])
                            for s_item in moved_setts:
                                if s_item.get("x") is not None and s_item.get("y") is not None:
                                    moved_tiles.add((int(s_item["x"]), int(s_item["y"])))
                            for ch in chars:
                                if ch.get("x") is not None and ch.get("y") is not None:
                                    moved_tiles.add((int(ch["x"]), int(ch["y"])))
                            if moved_tiles:
                                for oname, owner_doc in sf_map.items():
                                    if oname == fname:
                                        continue
                                    kept_chars = []
                                    for ch in owner_doc.get("characters") or []:
                                        if ch.get("x") is not None and ch.get("y") is not None:
                                            if (int(ch["x"]), int(ch["y"])) in moved_tiles:
                                                continue
                                        kept_chars.append(ch)
                                    owner_doc["characters"] = kept_chars
                        raw_lbl = str(nf.get("ai_label") or "default").strip()
                        if raw_lbl == "balanced":
                            raw_lbl = "default"
                        sf_map[fname] = {
                            "faction": fname,
                            "ai_personality": str(nf.get("ai_personality") or "balanced smith random"),
                            "ai_label": raw_lbl,
                            "denari": int(nf.get("denari", 10000)),
                            "denari_kings_purse": int(nf.get("denari_kings_purse", 2000)),
                            "settlements": moved_setts,
                            "characters": chars,
                            "character_records": [],
                        }
                        strat_doc["factions"] = sf_map

                for rf in reserve_factions:
                    if not isinstance(rf, dict):
                        continue
                    fname = str(rf.get("faction") or "").strip()
                    if not fname:
                        continue
                    tpl_name = str(rf.get("template") or "england")
                    tpl = copy.deepcopy(factions_map.get(tpl_name) or next(iter(factions_map.values())))
                    tpl["faction"] = fname
                    if rf.get("culture"):
                        tpl["culture"] = rf["culture"]
                    if rf.get("primary_colour"):
                        tpl["primary_colour"] = rf["primary_colour"]
                    if rf.get("secondary_colour"):
                        tpl["secondary_colour"] = rf["secondary_colour"]
                    if rf.get("custom_battle_availability") is not None:
                        tpl["custom_battle_availability"] = bool(rf["custom_battle_availability"])
                    factions_map[fname] = tpl

                    if strat_doc:
                        nonplay = list(strat_doc.get("nonplayable") or [])
                        if fname not in nonplay and fname not in (strat_doc.get("playable") or []):
                            nonplay.append(fname)
                            strat_doc["nonplayable"] = nonplay
                        sf_raw = strat_doc.get("factions") or {}
                        if isinstance(sf_raw, list):
                            sf_map = {
                                str(x.get("faction") or ""): x
                                for x in sf_raw
                                if isinstance(x, dict) and str(x.get("faction") or "").strip()
                            }
                        else:
                            sf_map = dict(sf_raw)
                        if fname not in sf_map:
                            raw_lbl = str(rf.get("ai_label") or "default").strip()
                            if raw_lbl == "balanced":
                                raw_lbl = "default"
                            sf_map[fname] = {
                                "faction": fname,
                                "ai_personality": str(rf.get("ai_personality") or "balanced smith random"),
                                "ai_label": raw_lbl,
                                "dead_until_resurrected": True,
                                "denari": int(rf.get("denari", 5000)),
                                "denari_kings_purse": int(rf.get("denari_kings_purse", 1000)),
                                "settlements": [],
                                "characters": [],
                            }
                        strat_doc["factions"] = sf_map

                f_out = data_dir / "descr_sm_factions.txt"
                f_out.write_bytes(serialize_descr_sm_factions_text(factions_map).encode("utf-8"))
                files_written.append(str(f_out))
                try:
                    db_p = fdb.db_path(cfg)
                    if db_p.is_file():
                        conn = fdb.connect(cfg, readonly=True)
                        try:
                            mods_to_try = [base_mod] if base_mod == "vanilla@m2tw" else [base_mod, "vanilla@m2tw"]
                            acc_txt: str | None = None
                            for mid in mods_to_try:
                                a_row = conn.execute(
                                    "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                    "WHERE f.mod_id = ? AND lower(f.rel_path) LIKE '%descr_sounds_accents.txt' LIMIT 1",
                                    (mid,),
                                ).fetchone()
                                if a_row:
                                    acc_txt = _read_vault_text(cfg, a_row[0], a_row[1])
                                    if acc_txt:
                                        break
                            if acc_txt:
                                patched_acc = _patch_descr_sounds_accents(acc_txt, new_factions, reserve_factions)
                                acc_out = data_dir / "descr_sounds_accents.txt"
                                acc_out.write_bytes(patched_acc.encode("utf-8"))
                                files_written.append(str(acc_out))
                        finally:
                            conn.close()
                except Exception:
                    pass
                if export_mode == "m2ex_squirrel" and custom_units:
                    fac_idx = {k: i for i, k in enumerate(factions_map.keys())}
                    resolved_clones = [
                        {
                            **item,
                            "faction_id": fac_idx.get(item["faction"], -1),
                            "template_id": fac_idx.get(item["template"], -1),
                        }
                        for item in _clone_own
                    ]
                    if resolved_clones:
                        from orchestrator.squirrel_modules import render_squirrel_main_nut

                        main_p = out_path / "script" / "main.nut"
                        u_paths = [u["path"] for u in (squirrel_report.get("units_from_file") or [])]
                        main_p.write_bytes(
                            render_squirrel_main_nut(
                                u_paths,
                                generate_sprites=sq_boot.get("generate_sprites"),
                                voice_sets=sq_boot.get("voice_sets"),
                                garrison_seeds=sq_boot.get("garrison_seeds"),
                                clone_faction_ownerships=resolved_clones,
                            ).encode("utf-8")
                        )
                if strat_doc:
                    _sanitize_descr_strat_doc(strat_doc)
                    camp_name = str(strat_doc.get("campaign") or "imperial_campaign").strip()
                    s_out = data_dir / "world" / "maps" / "campaign" / camp_name / "descr_strat.txt"
                    s_out.parent.mkdir(parents=True, exist_ok=True)
                    s_out.write_bytes(serialize_descr_strat_text(strat_doc).encode("utf-8"))
                    files_written.append(str(s_out))
                    playable_cnt = len(strat_doc.get("playable") or [])
                    all_added_factions = list(new_factions) + list(reserve_factions or [])
                    if playable_cnt > 17 or all_added_factions:
                        try:
                            from m2tw_indexer.parsers.menu_lnt import ensure_campaign_faction_slots
                            from m2tw_core.cas import object_path as _obj_path

                            db_p = fdb.db_path(cfg)
                            if db_p.is_file():
                                conn = fdb.connect(cfg, readonly=True)
                                try:
                                    if playable_cnt > 17:
                                        lnt_row = conn.execute(
                                            "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                            "WHERE f.mod_id = ? AND f.rel_path = 'data/menu/mtw2.lnt' LIMIT 1",
                                            (base_mod,),
                                        ).fetchone()
                                        if lnt_row:
                                            obj_base = cfg.media_objects_dir if lnt_row["vault"] == "media" else cfg.data_objects_dir
                                            lnt_obj = _obj_path(obj_base, lnt_row["sha256"])
                                            if lnt_obj.is_file():
                                                patched_lnt = ensure_campaign_faction_slots(
                                                    lnt_obj.read_text(encoding="utf-8", errors="replace"),
                                                    playable_cnt,
                                                )
                                                m_out = data_dir / "menu" / "mtw2.lnt"
                                                m_out.parent.mkdir(parents=True, exist_ok=True)
                                                m_out.write_bytes(patched_lnt.encode("utf-8"))
                                                files_written.append(str(m_out))

                                    def _find_symbol_row(sub_path: str):
                                        rel_l = f"data/menu/symbols/{sub_path}".lower()
                                        return conn.execute(
                                            "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                            "WHERE (LOWER(f.rel_path) = ? OR LOWER(f.rel_path) LIKE ?) "
                                            "ORDER BY CASE WHEN f.mod_id = ? THEN 0 ELSE 1 END, f.mod_id LIMIT 1",
                                            (rel_l, f"%/{rel_l}", base_mod),
                                        ).fetchone()

                                    for nf in all_added_factions:
                                        if not isinstance(nf, dict):
                                            continue
                                        fname = str(nf.get("faction") or "").strip()
                                        tpl_name = str(nf.get("template") or "hre").strip()
                                        if not fname:
                                            continue
                                        sym_pairs = [
                                            (f"fe_buttons_48/symbol48_{tpl_name}{s}.tga", f"FE_buttons_48/symbol48_{fname}{s}.tga")
                                            for s in ("", "_grey", "_roll", "_select")
                                        ] + [
                                            (f"fe_buttons_24/symbol24_{tpl_name}{s}.tga", f"FE_buttons_24/symbol24_{fname}{s}.tga")
                                            for s in ("", "_grey", "_roll", "_select")
                                        ] + [
                                            (f"fe_symbols_80/{tpl_name}.tga", f"FE_symbols_80/{fname}.tga"),
                                            (f"fe_faction_units/{tpl_name}.tga", f"FE_faction_units/{fname}.tga"),
                                        ]
                                        for src_sub, dst_sub in sym_pairs:
                                            dst_path = data_dir / "menu" / "symbols" / dst_sub
                                            if dst_path.is_file():
                                                continue
                                            # Prefer exact faction symbol from vanilla or any ingested DLC (e.g. kingdoms_teutonic@official),
                                            # falling back to the template faction only if no native/DLC symbol exists.
                                            s_row = _find_symbol_row(dst_sub)
                                            if not s_row and tpl_name:
                                                s_row = _find_symbol_row(src_sub)
                                            if not s_row:
                                                continue
                                            obj_base = cfg.media_objects_dir if s_row["vault"] == "media" else cfg.data_objects_dir
                                            s_obj = _obj_path(obj_base, s_row["sha256"])
                                            if s_obj.is_file():
                                                dst_path.parent.mkdir(parents=True, exist_ok=True)
                                                dst_path.write_bytes(s_obj.read_bytes())
                                                files_written.append(str(dst_path))

                                        # Copy faction unit cards & unit_info cards: prefer exact faction
                                        # (e.g. kingdoms_teutonic@official), fall back to template (e.g. hre)
                                        # so vanilla units don't render as diamond placeholders.
                                        for folder_kind in ("units", "unit_info"):
                                            for src_fac in (fname, tpl_name):
                                                if not src_fac:
                                                    continue
                                                prefix_l = f"data/ui/{folder_kind}/{src_fac}/".lower()
                                                card_rows = conn.execute(
                                                    "SELECT f.rel_path, f.sha256, b.vault FROM files f "
                                                    "JOIN blobs b ON f.sha256 = b.sha256 "
                                                    "WHERE (LOWER(f.rel_path) LIKE ? OR LOWER(f.rel_path) LIKE ?) "
                                                    "ORDER BY CASE WHEN f.mod_id = ? THEN 0 ELSE 1 END, f.mod_id",
                                                    (f"{prefix_l}%", f"%/{prefix_l}%", base_mod),
                                                ).fetchall()
                                                for c_row in card_rows:
                                                    rel_l = c_row["rel_path"].replace("\\", "/")
                                                    idx_sub = rel_l.lower().find(prefix_l)
                                                    if idx_sub < 0:
                                                        continue
                                                    leaf_name = rel_l[idx_sub + len(prefix_l):]
                                                    if not leaf_name or "/" in leaf_name:
                                                        continue
                                                    dst_card = data_dir / "ui" / folder_kind / fname / leaf_name
                                                    if dst_card.is_file():
                                                        continue
                                                    raw_card = _read_vault_bytes(cfg, c_row["sha256"], c_row["vault"])
                                                    if raw_card is not None:
                                                        dst_card.parent.mkdir(parents=True, exist_ok=True)
                                                        dst_card.write_bytes(raw_card)
                                                        files_written.append(str(dst_card))

                                    # Emit supplemental data/text/expanded.txt for added/reserve factions
                                    # (M2EX merges leaf expanded.txt on top of localized.pack, preventing
                                    # UI_FACTION_STR_WKN / UI_SPECIAL_UNIT_NAME crashes on faction click).
                                    def _decode_strings_bin_bytes(raw: bytes) -> dict[str, str]:
                                        import struct as _struct
                                        out: dict[str, str] = {}
                                        if len(raw) < 8:
                                            return out
                                        cnt = _struct.unpack_from("<I", raw, 4)[0]
                                        off = 8
                                        for _ in range(cnt):
                                            if off + 2 > len(raw):
                                                break
                                            klen = _struct.unpack_from("<H", raw, off)[0]
                                            off += 2
                                            if off + klen * 2 + 2 > len(raw):
                                                break
                                            k = raw[off : off + klen * 2].decode("utf-16-le", errors="replace")
                                            off += klen * 2
                                            vlen = _struct.unpack_from("<H", raw, off)[0]
                                            off += 2
                                            if off + vlen * 2 > len(raw):
                                                break
                                            v = raw[off : off + vlen * 2].decode("utf-16-le", errors="replace")
                                            off += vlen * 2
                                            out[k] = v
                                        return out

                                    all_bin_strings: dict[str, str] = {}
                                    bin_rows = conn.execute(
                                        "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                        "WHERE LOWER(f.rel_path) LIKE '%/data/text/expanded.txt.strings.bin' "
                                        "OR LOWER(f.rel_path) = 'data/text/expanded.txt.strings.bin' "
                                        "ORDER BY CASE WHEN f.mod_id = ? THEN 0 ELSE 1 END, f.mod_id",
                                        (base_mod,),
                                    ).fetchall()
                                    for b_row in bin_rows:
                                        b_base = cfg.media_objects_dir if b_row["vault"] == "media" else cfg.data_objects_dir
                                        b_obj = _obj_path(b_base, b_row["sha256"])
                                        if b_obj.is_file():
                                            for bk, bv in _decode_strings_bin_bytes(b_obj.read_bytes()).items():
                                                all_bin_strings.setdefault(bk, bv)

                                    exp_entries: dict[str, str] = {}
                                    for nf in all_added_factions:
                                        if not isinstance(nf, dict):
                                            continue
                                        fname = str(nf.get("faction") or "").strip()
                                        if not fname:
                                            continue
                                        f_up = fname.upper()
                                        disp = str(nf.get("display_name") or fname.replace("_", " ").title())
                                        for bk, bv in all_bin_strings.items():
                                            if (
                                                bk == f_up
                                                or bk.startswith(f_up + "_")
                                                or f"_{f_up}_" in bk
                                                or bk.endswith("_" + f_up)
                                            ):
                                                exp_entries[bk] = bv
                                        exp_entries.setdefault(f_up, disp)
                                        exp_entries.setdefault(
                                            f"{f_up}_STRENGTH",
                                            str(nf.get("strength") or f"Disciplined armies and resilient economy of {disp}."),
                                        )
                                        exp_entries.setdefault(
                                            f"{f_up}_WEAKNESS",
                                            str(nf.get("weakness") or f"Faces determined rivals around {disp}."),
                                        )
                                        exp_entries.setdefault(
                                            f"{f_up}_UNIT",
                                            str(nf.get("special_unit") or f"{disp} Guard"),
                                        )
                                        exp_entries.setdefault(
                                            f"EMT_VICTORY_{f_up}",
                                            f"{disp} is Victorious",
                                        )
                                        exp_entries.setdefault(
                                            f"EMT_{f_up}_FACTION_LEADER_TITLE",
                                            str(nf.get("leader_title") or "Faction Leader"),
                                        )
                                        exp_entries.setdefault(
                                            f"EMT_{f_up}_FORMER_FACTION_LEADER_TITLE",
                                            str(nf.get("former_leader_title") or "Former Faction Leader"),
                                        )
                                        exp_entries.setdefault(
                                            f"EMT_{f_up}_FACTION_HEIR_TITLE",
                                            str(nf.get("heir_title") or "Faction Heir"),
                                        )
                                    if exp_entries:
                                        exp_path = data_dir / "text" / "expanded.txt"
                                        exp_path.parent.mkdir(parents=True, exist_ok=True)
                                        existing_text = ""
                                        if exp_path.is_file():
                                            raw_e = exp_path.read_bytes()
                                            if raw_e.startswith((b"\xff\xfe", b"\xfe\xff")):
                                                existing_text = raw_e.decode("utf-16", errors="replace")
                                            else:
                                                existing_text = raw_e.decode("utf-8", errors="replace")
                                        lines_e = [
                                            f"{{{k}}}\t{v}".replace("\r", "").replace("\n", " ")
                                            for k, v in sorted(exp_entries.items())
                                            if f"{{{k}}}" not in existing_text
                                        ]
                                        if lines_e:
                                            header_e = ""
                                            stripped_e = existing_text.lstrip("\ufeff \t\r\n")
                                            if not stripped_e.startswith(("¬", "#")):
                                                header_e = "¬ M2EX-Mod-Factory supplemental expanded.txt\r\n"
                                            combined = header_e + (existing_text.rstrip() + "\r\n" if existing_text.strip() else "") + "\r\n".join(lines_e) + "\r\n"
                                            exp_path.write_bytes(b"\xff\xfe" + combined.encode("utf-16-le"))
                                            files_written.append(str(exp_path))

                                    # Patch data/descr_character.txt so added/reserve factions can spawn named characters/generals/agents
                                    if all_added_factions:
                                        dc_row = conn.execute(
                                            "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                            "WHERE f.mod_id = ? AND LOWER(f.rel_path) = 'data/descr_character.txt' LIMIT 1",
                                            (base_mod,),
                                        ).fetchone()
                                        if dc_row:
                                            dc_base = cfg.media_objects_dir if dc_row["vault"] == "media" else cfg.data_objects_dir
                                            dc_obj = _obj_path(dc_base, dc_row["sha256"])
                                            if dc_obj.is_file():
                                                import re as _re
                                                dc_lines = dc_obj.read_text(encoding="utf-8", errors="replace").splitlines()
                                                dc_changed = False
                                                for nf in all_added_factions:
                                                    if not isinstance(nf, dict):
                                                        continue
                                                    fname = str(nf.get("faction") or "").strip()
                                                    tpl_name = str(nf.get("template") or "hre").strip()
                                                    if not fname or not tpl_name:
                                                        continue
                                                    has_fac_re = _re.compile(rf"^\s*faction\s+{_re.escape(fname)}\b", _re.IGNORECASE)
                                                    if any(has_fac_re.match(ln) for ln in dc_lines):
                                                        continue
                                                    tpl_re = _re.compile(rf"^\s*faction\s+{_re.escape(tpl_name)}\b", _re.IGNORECASE)
                                                    out_dc: list[str] = []
                                                    i_dc = 0
                                                    while i_dc < len(dc_lines):
                                                        ln = dc_lines[i_dc]
                                                        if tpl_re.match(ln):
                                                            block = [ln]
                                                            j_dc = i_dc + 1
                                                            while j_dc < len(dc_lines) and dc_lines[j_dc].strip() != "" and not dc_lines[j_dc].lstrip().startswith(("faction", "type", ";")):
                                                                block.append(dc_lines[j_dc])
                                                                j_dc += 1
                                                            out_dc.extend(block)
                                                            out_dc.append("")
                                                            out_dc.append(f"faction\t\t\t{fname}")
                                                            out_dc.extend(block[1:])
                                                            dc_changed = True
                                                            i_dc = j_dc
                                                            continue
                                                        out_dc.append(ln)
                                                        i_dc += 1
                                                    dc_lines = out_dc
                                                if dc_changed:
                                                    dc_out = data_dir / "descr_character.txt"
                                                    dc_out.write_bytes(("\n".join(dc_lines) + "\n").encode("utf-8"))
                                                    files_written.append(str(dc_out))

                                    # Patch data/descr_names.txt so added/reserve factions can generate names
                                    # for new characters/spouses/candidates (prevents character_db.cpp:1352 assert).
                                    dn_base_row = conn.execute(
                                        "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                        "WHERE f.mod_id = ? AND LOWER(f.rel_path) = 'data/descr_names.txt' LIMIT 1",
                                        (base_mod,),
                                    ).fetchone()
                                    if dn_base_row:
                                        dn_raw = _read_vault_text(cfg, dn_base_row["sha256"], dn_base_row["vault"])
                                        if dn_raw:
                                            def _extract_name_blocks(txt_in: str) -> dict[str, list[str]]:
                                                blocks: dict[str, list[str]] = {}
                                                cur_fac: str | None = None
                                                cur_lines: list[str] = []
                                                for raw_ln in txt_in.splitlines():
                                                    m_fn = re.match(r"^\s*faction:\s*([A-Za-z0-9_]+)\b", raw_ln, re.IGNORECASE)
                                                    if m_fn:
                                                        if cur_fac is not None:
                                                            blocks[cur_fac] = cur_lines
                                                        cur_fac = m_fn.group(1).lower()
                                                        cur_lines = [raw_ln]
                                                    elif cur_fac is not None:
                                                        cur_lines.append(raw_ln)
                                                if cur_fac is not None:
                                                    blocks[cur_fac] = cur_lines
                                                return blocks

                                            base_blocks = _extract_name_blocks(dn_raw)
                                            dlc_blocks: dict[str, list[str]] = {}
                                            for dn_r in conn.execute(
                                                "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                                "WHERE (LOWER(f.rel_path) LIKE '%/data/descr_names.txt' OR LOWER(f.rel_path) = 'data/descr_names.txt') "
                                                "AND f.mod_id != ? ORDER BY f.mod_id",
                                                (base_mod,),
                                            ).fetchall():
                                                d_txt = _read_vault_text(cfg, dn_r["sha256"], dn_r["vault"])
                                                if d_txt:
                                                    for k_f, v_b in _extract_name_blocks(d_txt).items():
                                                        dlc_blocks.setdefault(k_f, v_b)

                                            dn_lines = dn_raw.splitlines()
                                            dn_changed = False
                                            for nf in all_added_factions:
                                                if not isinstance(nf, dict):
                                                    continue
                                                fname = str(nf.get("faction") or "").strip().lower()
                                                tpl_name = str(nf.get("template") or "hre").strip().lower()
                                                if not fname or fname in base_blocks:
                                                    continue
                                                src_b = dlc_blocks.get(fname) or base_blocks.get(tpl_name) or dlc_blocks.get(tpl_name)
                                                if src_b:
                                                    dn_lines.append("")
                                                    dn_lines.append(f"faction: {fname}")
                                                    dn_lines.extend(src_b[1:])
                                                    base_blocks[fname] = src_b
                                                    dn_changed = True
                                            if dn_changed:
                                                dn_out = data_dir / "descr_names.txt"
                                                dn_out.write_bytes(("\n".join(dn_lines) + "\n").encode("utf-8"))
                                                files_written.append(str(dn_out))

                                        # Patch data/unit_models/battle_models.modeldb so added factions have 3D unit textures in battle
                                        if not ((spec.get("modeldb") or {}).get("models")):
                                            mdb_row = conn.execute(
                                                "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                                "WHERE f.mod_id = ? AND LOWER(f.rel_path) = 'data/unit_models/battle_models.modeldb' LIMIT 1",
                                                (base_mod,),
                                            ).fetchone()
                                            if mdb_row:
                                                mdb_bytes = _read_vault_bytes(cfg, mdb_row["sha256"], mdb_row["vault"])
                                                if mdb_bytes:
                                                    from m2tw_modeldb.modeldb import patch_modeldb_for_added_factions

                                                    added_pairs = [
                                                        (
                                                            str(nf.get("faction") or "").strip(),
                                                            str(nf.get("template") or "hre").strip(),
                                                        )
                                                        for nf in all_added_factions
                                                        if isinstance(nf, dict) and str(nf.get("faction") or "").strip()
                                                    ]
                                                    mdb_raw = mdb_bytes.decode("latin-1", errors="ignore")
                                                    mdb_patched = patch_modeldb_for_added_factions(mdb_raw, added_pairs)
                                                    if mdb_patched != mdb_raw:
                                                        mdb_dir = data_dir / "unit_models"
                                                        mdb_dir.mkdir(parents=True, exist_ok=True)
                                                        mdb_out = mdb_dir / "battle_models.modeldb"
                                                        mdb_out.write_bytes(mdb_patched.encode("latin-1", errors="ignore"))
                                                        files_written.append(str(mdb_out))

                                        # Patch imperial_campaign/descr_win_conditions.txt so added/reborn factions don't assert in Faction Overview
                                        wc_rel = "data/world/maps/campaign/imperial_campaign/descr_win_conditions.txt"
                                        wc_row = conn.execute(
                                            "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                            "WHERE f.mod_id = ? AND LOWER(f.rel_path) = ? LIMIT 1",
                                            (base_mod, wc_rel),
                                        ).fetchone()
                                        if wc_row:
                                            wc_raw = _read_vault_text(cfg, wc_row["sha256"], wc_row["vault"])
                                            if wc_raw:
                                                wc_blocks: dict[str, list[str]] = {}
                                                cur_fac: str | None = None
                                                cur_lines: list[str] = []
                                                for wln in wc_raw.splitlines():
                                                    ws = wln.strip()
                                                    if not ws:
                                                        if cur_fac and cur_lines:
                                                            wc_blocks[cur_fac] = cur_lines
                                                        cur_fac = None
                                                        cur_lines = []
                                                        continue
                                                    if cur_fac is None and not ws.startswith(";"):
                                                        tok = ws.split()[0].lower()
                                                        if tok not in ("hold_regions", "take_regions", "short_campaign", "outlive"):
                                                            cur_fac = tok
                                                    if cur_fac is not None:
                                                        cur_lines.append(wln)
                                                if cur_fac and cur_lines:
                                                    wc_blocks[cur_fac] = cur_lines

                                                wc_out_lines = wc_raw.splitlines()
                                                wc_changed = False
                                                for nf in all_added_factions:
                                                    if not isinstance(nf, dict):
                                                        continue
                                                    fname = str(nf.get("faction") or "").strip().lower()
                                                    tpl_name = str(nf.get("template") or "hre").strip().lower()
                                                    if not fname or fname in wc_blocks:
                                                        continue
                                                    src_wb = wc_blocks.get(tpl_name) or wc_blocks.get("hre") or wc_blocks.get("england")
                                                    if src_wb:
                                                        wc_out_lines.append("")
                                                        wc_out_lines.append(fname)
                                                        wc_out_lines.extend(src_wb[1:])
                                                        wc_blocks[fname] = src_wb
                                                        wc_changed = True
                                                if wc_changed:
                                                    wc_out = data_dir / "world" / "maps" / "campaign" / "imperial_campaign" / "descr_win_conditions.txt"
                                                    wc_out.parent.mkdir(parents=True, exist_ok=True)
                                                    wc_out.write_bytes(("\n".join(wc_out_lines) + "\n").encode("utf-8"))
                                                    files_written.append(str(wc_out))

                                        # Patch data/descr_event_images.txt when base_mod lacks accept/decline
                                        # in `historic_event` (vanilla M2TW omits the Kingdoms condition block,
                                        # causing Campaign.raiseEvent(..., isChoice=true) to render without buttons).
                                        ei_dst = data_dir / "descr_event_images.txt"
                                        if not ei_dst.is_file():
                                            ei_row = conn.execute(
                                                "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                                                "WHERE f.mod_id = ? AND LOWER(f.rel_path) LIKE '%descr_event_images.txt' LIMIT 1",
                                                (base_mod,),
                                            ).fetchone()
                                            if ei_row:
                                                ei_txt = _read_vault_text(cfg, ei_row["sha256"], ei_row["vault"])
                                                if ei_txt and "historic_event" in ei_txt:
                                                    m_he = re.search(
                                                        r"(historic_event\s*\r?\n\s*icon\s+historic\s*\r?\n\s*importance\s+high\s*\r?\n)(\s*format\s*\r?\n\s*\{.*?\r?\n\s*\})",
                                                        ei_txt,
                                                        flags=re.DOTALL,
                                                    )
                                                    if m_he and "accept" not in m_he.group(2):
                                                        patched_he = (
                                                            m_he.group(1)
                                                            + "\theading_items\t3\n\tfooter_items\t1\n"
                                                            + "\tformat\n\t{\n"
                                                            + "\t\tstring\tcenter verdana black\n"
                                                            + "\t\timage\tcenter\n"
                                                            + "\t\tspacer\t8\n"
                                                            + "\t\tmultistring\tleft verdana_sml khaki left\n"
                                                            + "\t\tcondition\n\t\t{\n"
                                                            + "\t\t\ttrue\n\t\t\t{\n\t\t\t\tgroup center 8\n\t\t\t\t{\n\t\t\t\t\taccept    right\n\t\t\t\t\tdecline   left\n\t\t\t\t}\n\t\t\t}\n"
                                                            + "\t\t\tfalse\n\t\t\t{\n\t\t\t\tgroup center 8\n\t\t\t\t{\n\t\t\t\t\tspacer 1\n\t\t\t\t}\n\t\t\t}\n"
                                                            + "\t\t}\n\t}"
                                                        )
                                                        ei_patched = ei_txt[:m_he.start()] + patched_he + ei_txt[m_he.end():]
                                                        ei_dst.parent.mkdir(parents=True, exist_ok=True)
                                                        ei_dst.write_bytes(ei_patched.encode("utf-8"))
                                                        files_written.append(str(ei_dst))
                                finally:
                                    conn.close()
                        except Exception:
                            pass
                cur_max = int(dex_overrides.get("max_factions", 31))
                if len(factions_map) > cur_max:
                    dex_overrides["max_factions"] = len(factions_map)

        if dex_overrides:
            dex_lines = ["; M2EX descr_ex overrides (auto-generated by M2EX-Mod-Factory)"]
            for dk, dv in dex_overrides.items():
                val_s = ("true" if dv else "false") if isinstance(dv, bool) else str(dv)
                dex_lines.append(f"{dk} {val_s}")
            dex_path = data_dir / "descr_ex.txt"
            dex_path.write_bytes(("\n".join(dex_lines) + "\n").encode("utf-8"))
            files_written.append(str(dex_path))
        files_written.extend(
            compile_unit_text_and_voices(
                custom_units or edu_units,
                out_path,
                voice_mappings=spec.get("voice_mappings"),
            )
        )
    elif edu_units:
        edu_blocks = [_serialize_edu_doc(u) for u in edu_units]
        edu_out = data_dir / "export_descr_unit.txt"
        edu_out.write_bytes(("\n\n".join(edu_blocks) + "\n").encode("utf-8"))
        files_written.append(str(edu_out))
        files_written.extend(
            compile_unit_text_and_voices(
                edu_units,
                out_path,
                voice_mappings=spec.get("voice_mappings"),
            )
        )

    # 2. Compile export_descr_buildings.txt (merging recruitment_links, auto-loading base_mod_id EDB if needed)
    edb_sec = spec.get("edb") or {}
    buildings = copy.deepcopy(edb_sec.get("buildings") or {})
    recruitment_links = list(edb_sec.get("recruitment_links") or spec.get("recruitment_links") or [])
    if recruitment_links and not buildings:
        base_mod = str(spec.get("base_mod_id") or "vanilla@m2tw").strip()
        try:
            db_p = fdb.db_path(cfg)
            if db_p.is_file():
                conn = fdb.connect(cfg, readonly=True)
                try:
                    b_rows = conn.execute(
                        "SELECT cr.doc_json FROM config_records cr "
                        "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                        "WHERE mr.mod_id = ? AND cr.kind = 'edb' ORDER BY mr.rowid",
                        (base_mod,),
                    ).fetchall()
                    for (b_str,) in b_rows:
                        b_doc = json.loads(b_str)
                        b_name = str(b_doc.get("building") or b_doc.get("name") or "").strip()
                        if b_name:
                            buildings[b_name] = b_doc
                finally:
                    conn.close()
        except Exception:
            pass
    if buildings:
        if recruitment_links:
            merge_unit_recruits_into_edb(buildings, recruitment_links)
        edb_blocks = [serialize_edb_building(b_doc) for b_doc in buildings.values()]
        # Clone template faction (e.g. hre) into added/reserve factions in EDB
        # `requires factions { ... }` clauses so new factions can recruit vanilla
        # units and construct template buildings too.
        _edb_clone_pairs: list[tuple[str, str]] = []
        for _nf in list(spec.get("new_factions") or []) + list(spec.get("reserve_factions") or []):
            _fn = str(_nf.get("faction") or "").strip()
            _tp = str(_nf.get("template") or "").strip()
            if _fn and _tp and _fn != _tp:
                _edb_clone_pairs.append((_fn, _tp))
        if _edb_clone_pairs:
            def _clone_edb_factions_in_block(blk_text: str) -> str:
                def _repl(m: re.Match[str]) -> str:
                    body = m.group(1)
                    for _fn, _tp in _edb_clone_pairs:
                        if re.search(rf"\b{re.escape(_tp)}\b", body) and not re.search(rf"\b{re.escape(_fn)}\b", body):
                            body = re.sub(rf"(\b{re.escape(_tp)}\b,?)", rf"\1 {_fn},", body, count=1)
                    return "requires factions {" + body + "}"
                return re.sub(r"requires\s+factions\s*\{([^}]*)\}", _repl, blk_text)
            edb_blocks = [_clone_edb_factions_in_block(b) for b in edb_blocks]
        hr_set: set[str] = {str(x).strip() for x in (spec.get("hidden_resources") or []) if str(x).strip()}
        for blk in edb_blocks:
            for m in re.findall(r"hidden_resource\s+([A-Za-z0-9_]+)", blk):
                hr_set.add(m)
        try:
            db_p = fdb.db_path(cfg)
            if db_p.is_file():
                conn = fdb.connect(cfg, readonly=True)
                try:
                    trade_res = {
                        r[0].lower()
                        for r in conn.execute(
                            "SELECT mr.record_key FROM mod_record_refs mr "
                            "JOIN config_records cr ON mr.record_sha256 = cr.record_sha256 "
                            "WHERE mr.mod_id = ? AND cr.kind = 'resource'",
                            (base_mod,),
                        ).fetchall()
                    }
                    for (r_str,) in conn.execute(
                        "SELECT cr.doc_json FROM config_records cr "
                        "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                        "WHERE mr.mod_id = ? AND cr.kind = 'region'",
                        (base_mod,),
                    ).fetchall():
                        rdoc = json.loads(r_str)
                        for tok in rdoc.get("resources") or []:
                            if isinstance(tok, str) and tok.strip() and tok.lower() not in trade_res:
                                hr_set.add(tok.strip())
                finally:
                    conn.close()
        except Exception:
            pass
        hr_header = f"hidden_resources {' '.join(sorted(hr_set))}\n\n" if hr_set else ""
        edb_out = data_dir / "export_descr_buildings.txt"
        edb_out.write_text(hr_header + "\n".join(edb_blocks), encoding="utf-8")
        files_written.append(str(edb_out))

    # 3. Compile battle_models.modeldb
    models = (spec.get("modeldb") or {}).get("models") or {}
    if models:
        mdb_dir = data_dir / "unit_models"
        mdb_dir.mkdir(parents=True, exist_ok=True)
        mdb_out = mdb_dir / "battle_models.modeldb"
        header = f"22 serialization::archive 3 0 0 0 0 {len(models)} 0 0"
        body = [_serialize_modeldb_doc(m_doc, is_first=(i == 0)) for i, m_doc in enumerate(models.values())]
        mdb_out.write_text(header + "\n" + "\n".join(body) + "\n", encoding="latin-1")
        files_written.append(str(mdb_out))

    # 4. Compile parameterized scripts
    scripts = spec.get("scripts") or []
    scripts_compiled = 0
    for sc in scripts:
        rel_path = str(sc.get("rel_path") or "").lstrip("/\\")
        if not rel_path:
            continue
        template = sc.get("template")
        if template is None and sc.get("source_sha256"):
            raw_txt = _read_vault_text(cfg, sc["source_sha256"], "data")
            if raw_txt is not None:
                template = parse_m2tw_script(raw_txt)["template"]
        if template is None:
            continue
        rendered = compile_m2tw_script(template, sc.get("params") or {})
        target = out_path / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(rendered.encode("utf-8"))
        files_written.append(str(target))
        scripts_compiled += 1

    manifest = _collect_spec_copyright_manifest(cfg, spec, out_path)
    cm_json_path, cm_md_path = write_copyright_manifest(out_path, manifest)
    files_written.append(str(cm_json_path))
    files_written.append(str(cm_md_path))

    result: dict[str, Any] = {
        "schema_version": spec.get("schema_version", "m2ex.mod_spec.v1"),
        "export_mode": export_mode,
        "edu_units": len(edu_units),
        "edb_buildings": len(buildings),
        "modeldb_models": len(models),
        "mounts": len((spec.get("mount") or {}).get("mounts") or {}),
        "scripts_compiled": scripts_compiled,
        "files_written": files_written,
        "copyright_manifest_path": str(cm_json_path),
        "copyright_manifest_md_path": str(cm_md_path),
    }
    if squirrel_report is not None:
        result["squirrel_bootstrap"] = {
            k: v for k, v in squirrel_report.items() if k != "files_written"
        }
    if target_runtime is not None:
        audit_rep = audit_mod_spec(spec, target_runtime=target_runtime, m2ex_version=m2ex_version)
        result["limits_audit"] = audit_rep.to_dict()
    if check_lint:
        if spec.get("features"):
            from orchestrator.feature_preset_builder import validate_enabled_features

            feat_errs = validate_enabled_features(spec)
            result["feature_lint"] = {"ok": len(feat_errs) == 0, "errors": feat_errs}
            if feat_errs:
                raise ValueError(
                    f"Enabled feature validation failed ({len(feat_errs)} error(s)): {'; '.join(feat_errs[:5])}"
                )
        result["lint"] = _run_generator_lint_gate(out_path, standalone=standalone)
        sq_lint = verify_squirrel_scripts(out_path)
        result["squirrel_lint"] = sq_lint
        if not sq_lint["ok"]:
            summary = "; ".join(f"{e['file']}: {e['message']}" for e in sq_lint["errors"][:5])
            raise ValueError(f"Generated Squirrel scripts failed sq_check ({len(sq_lint['errors'])} error(s)): {summary}")
        result["ref_lint"] = verify_edu_modeldb_refs(spec, out_path)
        phase_gate = verify_squirrel_phase_safety(out_path)
        result["squirrel_phase_gate"] = phase_gate
        if not phase_gate["ok"]:
            summary = "; ".join(f"{e['file']}: {e['rule']}" for e in phase_gate["errors"][:5])
            raise ValueError(f"Squirrel phase-safety gate failed ({len(phase_gate['errors'])} error(s)): {summary}")
        faction_gate = verify_faction_and_tag_switch_outputs(spec, out_path)
        result["faction_gate"] = faction_gate
        if not faction_gate["ok"]:
            raise ValueError(f"Faction/tag-switch export gate failed: {'; '.join(faction_gate['errors'][:5])}")
    return result


_DEFAULT_CAMPAIGN_PATHS: dict[str, str] = {
    "regions": "data/world/maps/campaign/imperial_campaign/descr_regions.txt",
    "resources": "data/descr_sm_resources.txt",
    "climates": "data/descr_climates.txt",
    "cultures": "data/descr_cultures.txt",
    "factions": "data/descr_sm_factions.txt",
    "descr_strat": "data/world/maps/campaign/imperial_campaign/descr_strat.txt",
    "character_traits": "data/export_descr_character_traits.txt",
    "ancillaries": "data/export_descr_ancillaries.txt",
    "unit_texts": "data/text/export_units.txt",
}

_CAMPAIGN_BASENAME_MAP: dict[str, str] = {
    "descr_regions.txt": "regions",
    "descr_sm_resources.txt": "resources",
    "descr_climates.txt": "climates",
    "descr_cultures.txt": "cultures",
    "descr_sm_factions.txt": "factions",
    "descr_strat.txt": "descr_strat",
    "export_descr_character_traits.txt": "character_traits",
    "export_descr_ancillaries.txt": "ancillaries",
    "export_units.txt": "unit_texts",
}


def debug_mod_spec_json(spec_or_raw: dict[str, Any] | str) -> dict[str, Any]:
    """Dry-run debugger for declarative `mod_spec.json` used by editors before compiling."""
    from orchestrator.m2ex_modules import M2EX_OFFICIAL_MODULES

    if isinstance(spec_or_raw, str):
        try:
            spec = json.loads(spec_or_raw)
        except json.JSONDecodeError as exc:
            return {
                "valid": False,
                "summary": {"edu_units": 0, "modeldb_models": 0, "dismount_pairs": 0, "m2ex_modules": 0},
                "issues": [{
                    "severity": "error",
                    "path": f"line:{exc.lineno}:col:{exc.colno}",
                    "rule_id": "json.syntax_error",
                    "message": exc.msg,
                    "hint": f"Fix JSON syntax at line {exc.lineno}, column {exc.colno}.",
                }],
                "preview": {"edu": "", "modeldb": ""},
            }
    elif isinstance(spec_or_raw, dict):
        spec = spec_or_raw
    else:
        return {
            "valid": False,
            "summary": {"edu_units": 0, "modeldb_models": 0, "dismount_pairs": 0, "m2ex_modules": 0},
            "issues": [{
                "severity": "error",
                "path": "$",
                "rule_id": "json.invalid_root",
                "message": f"Root must be a JSON object, got {type(spec_or_raw).__name__}.",
                "hint": "Wrap your mod spec in { ... }.",
            }],
            "preview": {"edu": "", "modeldb": ""},
        }

    issues: list[dict[str, str]] = []
    if "units" in spec and "edu" not in spec:
        issues.append({
            "severity": "error",
            "path": "$.units",
            "rule_id": "spec.top_level_units",
            "message": "Top-level 'units' is not supported.",
            "hint": "Nest unit records under 'edu.units'.",
        })

    edu_units = list((spec.get("edu") or {}).get("units") or [])
    models = dict((spec.get("modeldb") or {}).get("models") or {})
    m2ex_mods = dict(spec.get("m2ex_modules") or {})
    model_names_ci = {str(k).strip().lower() for k in models}

    dismount_pairs = 0
    for idx, u in enumerate(edu_units):
        upath = f"$.edu.units[{idx}]"
        if not isinstance(u, dict):
            issues.append({
                "severity": "error",
                "path": upath,
                "rule_id": "edu.invalid_unit_entry",
                "message": "Unit entry must be an object.",
                "hint": "Provide an object with type, dictionary, category, class, and soldier_model.",
            })
            continue
        if not str(u.get("type") or "").strip():
            issues.append({
                "severity": "error",
                "path": f"{upath}.type",
                "rule_id": "edu.missing_type",
                "message": "Missing required 'type' field.",
                "hint": "Set a unique EDU unit type name.",
            })
        if not str(u.get("dictionary") or "").strip():
            issues.append({
                "severity": "warning",
                "path": f"{upath}.dictionary",
                "rule_id": "edu.missing_dictionary",
                "message": "Missing 'dictionary' key (will fall back to 'type').",
                "hint": "Set 'dictionary' with underscores for unit card & localization keys.",
            })
        soldier_spec = u.get("soldier")
        s_model = str(
            u.get("soldier_model")
            or (soldier_spec[0] if isinstance(soldier_spec, (list, tuple)) and soldier_spec else "")
        ).strip()
        if not s_model:
            issues.append({
                "severity": "error",
                "path": f"{upath}.soldier_model",
                "rule_id": "edu.missing_soldier_model",
                "message": "Missing 'soldier_model' (or 'soldier[0]').",
                "hint": "Specify a modeldb model name.",
            })
        elif model_names_ci and s_model.lower() not in model_names_ci:
            issues.append({
                "severity": "error",
                "path": f"{upath}.soldier_model",
                "rule_id": "edu.unknown_soldier_model",
                "message": f"Model '{s_model}' is not defined in modeldb.models.",
                "hint": f"Add '{s_model}' to modeldb.models or verify spelling.",
            })

        if str(u.get("category") or "").strip().lower() == "cavalry" and not str(u.get("mount") or "").strip():
            issues.append({
                "severity": "error",
                "path": f"{upath}.mount",
                "rule_id": "edu.missing_mount_for_cavalry",
                "message": "Cavalry unit must specify 'mount'.",
                "hint": "Example: 'heavy horse' or 'light horse'.",
            })

        if u.get("can_dismount"):
            dismount_pairs += 1
            du = str(u.get("dismount_unit") or "").strip()
            dm = str(u.get("dismount_model") or "").strip()
            if not du:
                issues.append({
                    "severity": "error",
                    "path": f"{upath}.dismount_unit",
                    "rule_id": "edu.missing_dismount_unit",
                    "message": "'can_dismount' is true but 'dismount_unit' is empty.",
                    "hint": "Point 'dismount_unit' to the foot unit EDU type.",
                })
            if dm and model_names_ci and dm.lower() not in model_names_ci:
                issues.append({
                    "severity": "error",
                    "path": f"{upath}.dismount_model",
                    "rule_id": "edu.unknown_dismount_model",
                    "message": f"Dismount model '{dm}' is missing from modeldb.models.",
                    "hint": f"Add '{dm}' to modeldb.models.",
                })

    for mname, mdoc in models.items():
        mpath = f"$.modeldb.models.{mname}"
        if not isinstance(mdoc, dict):
            issues.append({
                "severity": "error",
                "path": mpath,
                "rule_id": "modeldb.invalid_entry",
                "message": "Model entry must be an object.",
                "hint": "Provide meshes/lods and faction_textures/textures.",
            })
            continue
        has_meshes = bool(mdoc.get("meshes") or mdoc.get("lods"))
        if not has_meshes and not mdoc.get("raw_block"):
            issues.append({
                "severity": "error",
                "path": f"{mpath}.meshes",
                "rule_id": "modeldb.empty_meshes",
                "message": f"Model '{mname}' has 0 LOD meshes.",
                "hint": "Add at least one .mesh path under 'meshes' or 'lods'.",
            })
        has_tex = bool(mdoc.get("faction_textures") or mdoc.get("textures"))
        if not has_tex and not mdoc.get("raw_block"):
            issues.append({
                "severity": "warning",
                "path": f"{mpath}.faction_textures",
                "rule_id": "modeldb.empty_textures",
                "message": f"Model '{mname}' has no faction textures defined.",
                "hint": "Add at least one faction texture under 'faction_textures' or 'textures'.",
            })

    for mk in m2ex_mods:
        if mk not in M2EX_OFFICIAL_MODULES:
            issues.append({
                "severity": "error",
                "path": f"$.m2ex_modules.{mk}",
                "rule_id": "m2ex.unknown_module",
                "message": f"Unknown M2EX module '{mk}'.",
                "hint": f"Supported modules: {', '.join(sorted(M2EX_OFFICIAL_MODULES))}.",
            })

    edu_preview = "\n\n".join(_serialize_edu_doc(u) for u in edu_units[:2] if isinstance(u, dict))
    mdb_preview = "\n".join(_serialize_modeldb_doc(m) for m in list(models.values())[:2] if isinstance(m, dict))
    error_count = sum(1 for i in issues if i["severity"] == "error")
    return {
        "valid": error_count == 0,
        "summary": {
            "edu_units": len(edu_units),
            "modeldb_models": len(models),
            "dismount_pairs": dismount_pairs,
            "m2ex_modules": len(m2ex_mods),
            "errors": error_count,
            "warnings": sum(1 for i in issues if i["severity"] == "warning"),
        },
        "issues": issues,
        "preview": {"edu": edu_preview, "modeldb": mdb_preview},
    }


def export_full_mod_spec(
    cfg: FactoryConfig,
    mod_id: str = "vanilla@m2tw",
    *,
    revision: int = 1,
) -> dict[str, Any]:
    """Export full mod spec (EDU/EDB/modeldb/mount/scripts + campaign & text files) with optimistic-locking metadata."""
    base = export_vanilla_spec_json(cfg, mod_id=mod_id)

    campaign_file_paths: dict[str, str] = {}
    media_assets: dict[str, dict[str, str]] = {}
    ui_art_rows: list[dict[str, Any]] = []
    asset_domains: dict[str, dict[str, Any]] = {}
    regions: dict[str, Any] = {}
    resources: dict[str, Any] = {}
    climates: dict[str, Any] = {}
    cultures: dict[str, Any] = {}
    factions: dict[str, Any] = {}
    descr_strat: dict[str, Any] = {}
    character_traits: dict[str, Any] = {}
    ancillaries: dict[str, Any] = {}
    unit_texts: dict[str, str] = {}

    conn = fdb.connect(cfg, readonly=True)
    try:
        file_rows = conn.execute(
            """
            SELECT f.rel_path, f.sha256, b.vault
            FROM files f
            JOIN blobs b ON f.sha256 = b.sha256
            WHERE f.mod_id = ?
            ORDER BY f.rel_path
            """,
            (mod_id,),
        ).fetchall()

        for frow in file_rows:
            rel_path = str(frow["rel_path"]).replace("\\", "/")
            sha = str(frow["sha256"])
            vault = str(frow["vault"])
            low_rel = rel_path.lower()
            basename = low_rel.rsplit("/", 1)[-1]

            if low_rel.endswith((".mesh", ".texture")):
                key_path = _strip_data_prefix(rel_path).lower()
                media_assets[key_path] = {
                    "rel_path": rel_path,
                    "data_rel_path": _strip_data_prefix(rel_path),
                    "sha256": sha,
                    "vault": vault,
                }
                continue

            if classify_ui_art_category(rel_path) is not None:
                ui_art_rows.append({"rel_path": rel_path, "sha256": sha, "vault": vault})
            dom_cls = classify_asset_domain(rel_path)
            if dom_cls is not None:
                dom_name, sub_type = dom_cls
                norm_dom = normalize_domain_rel_path(rel_path)
                asset_domains[norm_dom] = {
                    "rel_path": norm_dom,
                    "domain": dom_name,
                    "sub_type": sub_type,
                    "source_sha256": sha,
                    "replacement_sha256": "",
                    "effective_sha256": sha,
                    "vault": vault,
                    "overridden": False,
                }
                continue

            sec_key = _CAMPAIGN_BASENAME_MAP.get(basename)
            if not sec_key:
                continue

            raw_bytes = _read_vault_bytes(cfg, sha, vault)
            if raw_bytes is None:
                continue

            campaign_file_paths[sec_key] = rel_path
            if sec_key == "unit_texts":
                unit_texts = parse_export_units_text(raw_bytes)
                continue

            txt = raw_bytes.decode("utf-8", errors="replace")
            if sec_key == "regions":
                regions = parse_descr_regions_text(txt)
            elif sec_key == "resources":
                resources = parse_descr_sm_resources_text(txt)
            elif sec_key == "climates":
                climates = parse_descr_climates_text(txt)
            elif sec_key == "cultures":
                cultures = parse_descr_cultures_full(txt)
            elif sec_key == "factions":
                fmap = parse_descr_sm_factions_text(txt)
                factions = {"factions_order": list(fmap.keys()), "factions": fmap}
            elif sec_key == "descr_strat":
                descr_strat = parse_descr_strat_text(txt)
            elif sec_key == "character_traits":
                character_traits = parse_character_traits_text(txt)
            elif sec_key == "ancillaries":
                ancillaries = parse_ancillaries_text(txt)
    finally:
        conn.close()

    ui_art = build_ui_art_registry_from_file_rows(ui_art_rows, mod_id=mod_id)

    spec: dict[str, Any] = {
        "schema_version": "m2ex.mod_spec.v2",
        "revision": int(revision),
        "mod_id": mod_id,
        "edu": base["edu"],
        "edb": base["edb"],
        "modeldb": base["modeldb"],
        "mount": base["mount"],
        "scripts": base["scripts"],
        "regions": regions,
        "resources": resources,
        "climates": climates,
        "cultures": cultures,
        "factions": factions,
        "descr_strat": descr_strat,
        "character_traits": character_traits,
        "ancillaries": ancillaries,
        "unit_texts": unit_texts,
        "campaign_file_paths": campaign_file_paths,
        "media_assets": media_assets,
        "ui_art": ui_art,
        "asset_domains": asset_domains,
    }
    spec["etag"] = canonical_sha256(spec, exclude_keys=("etag", "revision", "mod_id"))
    return spec


def _rewrite_modeldb_for_short_hashes(
    cfg: FactoryConfig,
    spec: dict[str, Any],
    out_path: Path,
    *,
    short_hash_media: bool,
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Resolve media blobs, optionally rewrite modeldb paths to short hashes, and return sourcemap entries."""
    models = (spec.get("modeldb") or {}).get("models") or {}
    media_assets = spec.get("media_assets") or {}
    short_hashes: dict[str, dict[str, Any]] = {}
    media_files_written: list[str] = []

    def _lookup_media(model_path: str) -> dict[str, str] | None:
        norm = _strip_data_prefix(model_path).lower()
        return media_assets.get(norm)

    def _process_path(model_path: str) -> str:
        if not model_path:
            return model_path
        info = _lookup_media(model_path)
        if not info or not info.get("sha256"):
            return model_path
        sha = info["sha256"]
        vault = info.get("vault", "media")
        raw = _read_vault_bytes(cfg, sha, vault)

        if not short_hash_media:
            if raw is not None:
                dest = out_path / "data" / _strip_data_prefix(model_path)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(raw)
                media_files_written.append(str(dest))
            return model_path

        ext = Path(model_path).suffix.lower()
        prefix = "t_" if ext == ".texture" else "m_"
        asset_type = "texture" if ext == ".texture" else "mesh"
        short_hex = sha[:12].lower()
        short_name = f"{prefix}{short_hex}{ext}"
        new_model_path = f"unit_models/{short_name}"
        compiled_rel_path = f"data/{new_model_path}"

        if raw is not None:
            dest = out_path / compiled_rel_path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
            media_files_written.append(str(dest))

        short_hashes[short_name] = {
            "short_hash": short_hex,
            "compiled_path": compiled_rel_path,
            "sha256": sha,
            "original_path": model_path,
            "asset_type": asset_type,
        }
        return new_model_path

    for mdoc in models.values():
        rewrites: dict[str, str] = {}
        for list_key in ("meshes", "textures", "normals", "sprites", "att_textures"):
            if mdoc.get(list_key) is not None:
                updated_list: list[str] = []
                for mp in mdoc[list_key]:
                    np = _process_path(mp)
                    updated_list.append(np)
                    if np != mp:
                        rewrites[mp] = np
                mdoc[list_key] = updated_list

        for ft in mdoc.get("faction_textures") or []:
            for field in ("diffuse", "normal", "sprite", "diffuse_path", "normal_path", "sprite_path"):
                old_v = ft.get(field) or ""
                if old_v:
                    new_v = _process_path(old_v)
                    if new_v != old_v:
                        rewrites[old_v] = new_v
                        ft[field] = new_v

        for fa in mdoc.get("faction_attachments") or []:
            for field in ("diffuse", "normal", "diffuse_path", "normal_path"):
                old_v = fa.get(field) or ""
                if old_v:
                    new_v = _process_path(old_v)
                    if new_v != old_v:
                        rewrites[old_v] = new_v
                        fa[field] = new_v

        if rewrites and mdoc.get("raw_block"):
            raw_blk = str(mdoc["raw_block"])
            for old_p, new_p in rewrites.items():
                raw_blk = raw_blk.replace(_len_str(old_p), _len_str(new_p))
            mdoc["raw_block"] = raw_blk

    return short_hashes, media_files_written


def compile_full_mod_spec(
    cfg: FactoryConfig,
    spec: dict[str, Any],
    out_dir: str | Path,
    *,
    short_hash_media: bool = True,
    target_runtime: str | None = None,
    m2ex_version: str | None = None,
    standalone: bool = False,
    check_lint: bool = True,
) -> dict[str, Any]:
    """Compile a full mod spec JSON into M2TW files, short-hash media assets, and ``build_sourcemap.json``."""
    out_path = Path(out_dir)
    work_spec = copy.deepcopy(spec)

    if work_spec.get("ui_art_overrides"):
        work_spec["ui_art"] = apply_ui_art_overrides(
            dict(work_spec.get("ui_art") or {}),
            work_spec["ui_art_overrides"],
        )
    if work_spec.get("asset_domain_overrides"):
        work_spec["asset_domains"] = apply_domain_overrides(
            dict(work_spec.get("asset_domains") or {}),
            work_spec["asset_domain_overrides"],
        )

    short_hashes, media_files_written = _rewrite_modeldb_for_short_hashes(
        cfg,
        work_spec,
        out_path,
        short_hash_media=short_hash_media,
    )

    result = compile_mod_from_spec_json(
        cfg,
        work_spec,
        out_path,
        target_runtime=target_runtime,
        m2ex_version=m2ex_version,
        standalone=standalone,
        check_lint=False,
    )
    files_written: list[str] = list(result.get("files_written") or []) + media_files_written
    campaign_files_written: list[str] = []

    mounts = (work_spec.get("mount") or {}).get("mounts") or {}
    if mounts:
        mount_out = out_path / "data" / "descr_mount.txt"
        mount_out.parent.mkdir(parents=True, exist_ok=True)
        mount_out.write_text(serialize_descr_mount_text(mounts), encoding="utf-8")
        files_written.append(str(mount_out))
        campaign_files_written.append(str(mount_out))

    c_paths = work_spec.get("campaign_file_paths") or {}

    def _target_for(sec_key: str) -> Path:
        rel = str(c_paths.get(sec_key) or _DEFAULT_CAMPAIGN_PATHS[sec_key]).lstrip("/\\")
        p = out_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        return p

    text_serializers: tuple[tuple[str, Any], ...] = (
        ("regions", serialize_descr_regions_text),
        ("resources", serialize_descr_sm_resources_text),
        ("climates", serialize_descr_climates_text),
        ("cultures", serialize_descr_cultures_text),
        ("factions", serialize_descr_sm_factions_text),
        ("descr_strat", serialize_descr_strat_text),
        ("character_traits", serialize_character_traits_text),
        ("ancillaries", serialize_ancillaries_text),
    )

    for sec_key, serializer in text_serializers:
        sec_doc = work_spec.get(sec_key)
        if not sec_doc:
            continue
        rendered = serializer(sec_doc)
        if rendered:
            target = _target_for(sec_key)
            target.write_text(rendered, encoding="utf-8")
            files_written.append(str(target))
            campaign_files_written.append(str(target))

    unit_texts = work_spec.get("unit_texts")
    if unit_texts:
        target = _target_for("unit_texts")
        target.write_bytes(serialize_export_units_bytes(unit_texts))
        files_written.append(str(target))
        campaign_files_written.append(str(target))
        text_dir = out_path / "data" / "text"
        if text_dir.is_dir():
            for stale_bin in text_dir.rglob("export_units.txt.strings.bin"):
                if stale_bin.is_file():
                    stale_bin.unlink()

    from orchestrator.m2ex_modules import compile_m2ex_modules

    m2ex_mod_res = compile_m2ex_modules(work_spec, out_path)
    files_written.extend(m2ex_mod_res.get("files_written") or [])
    result["m2ex_modules_written"] = m2ex_mod_res.get("modules_written") or []

    ui_art = dict(work_spec.get("ui_art") or {})
    if ui_art:
        ui_art_report = reconstruct_ui_art_from_registry(cfg, ui_art, out_path)
        for wf in ui_art_report.get("files_written") or []:
            if wf not in files_written:
                files_written.append(wf)
        result["ui_art_report"] = ui_art_report

    asset_domains = dict(work_spec.get("asset_domains") or {})
    if asset_domains:
        dom_report = reconstruct_domain_assets_from_registry(
            cfg,
            asset_domains,
            out_path,
            only_overridden=not bool(work_spec.get("reconstruct_all_domains", False)),
        )
        for wf in dom_report.get("written") or []:
            full_wf = str(out_path / wf)
            if full_wf not in files_written:
                files_written.append(full_wf)
        result["asset_domains_report"] = dom_report

    sourcemap = {
        "schema_version": "m2ex.build_sourcemap.v1",
        "mod_id": str(work_spec.get("mod_id") or out_path.name),
        "short_hash_media": short_hash_media,
        "short_hashes": short_hashes,
    }
    sourcemap_path = out_path / "build_sourcemap.json"
    sourcemap_path.write_text(json.dumps(sourcemap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    files_written.append(str(sourcemap_path))

    result["schema_version"] = work_spec.get("schema_version", "m2ex.mod_spec.v2")
    result["revision"] = int(work_spec.get("revision") or 1)
    if check_lint:
        result["lint"] = _run_generator_lint_gate(out_path, standalone=standalone)
    result["etag"] = str(work_spec.get("etag") or "")
    result["files_written"] = files_written
    result["campaign_files_written"] = campaign_files_written
    result["build_sourcemap_path"] = str(sourcemap_path)
    result["short_hashes_count"] = len(short_hashes)
    return result
