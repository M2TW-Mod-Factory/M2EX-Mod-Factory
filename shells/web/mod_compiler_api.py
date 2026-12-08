"""Atomic FastAPI router for Mod Spec Compilation, Linting, and Showcase Presets."""
from __future__ import annotations

import io
import json
import logging
import os
import re
import subprocess
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import Response
from pydantic import BaseModel

from m2tw_core.backup import load_backup_manifest, pack_cloud_backup
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.catalog import enrich_units_catalog_from_cas, list_base_factions_and_mounts
from m2tw_indexer.fetch_url import FetchJobManager, get_fetch_job, list_fetch_jobs, start_fetch_and_ingest_job
from m2tw_indexer.gc import gc_orphaned_objects, remove_mod_index
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.parsers.edu import parse_edu_text
from m2tw_indexer.reconstruct import load_mod_index, reconstruct_mod
from m2tw_atlas.material_upgrade import upgrade_normal_image
from m2tw_atlas.reskin import generate_ug_reskin_bundle, list_unit_textures_from_cas
from m2tw_linter.validate import validate_mod_dir
from m2tw_studio.composer_service import (
    get_mesh3d_bundle,
    get_unit_mesh3d_bundle,
    list_anim_slots,
    list_composer_parts,
    list_composer_skeletons,
    load_skeleton_anim,
    preview_composed_3d,
    render_composer_envmap_png,
    render_texture_preview_png as _render_texture_preview_png,
    render_tga_to_png as _render_tga_to_png,
)
from orchestrator.convert import convert_mod_to_m2ex
from orchestrator.project import build_project, init_project
from shells.web.deps import STATIC_DIR, get_cfg as _cfg, load_catalog as _load_catalog, resolve_app_mode

logger = logging.getLogger(__name__)

router = APIRouter(tags=["mod-compiler", "showcase"])

@router.post("/api/lint")
def api_lint_mod(payload: dict[str, Any]) -> dict[str, Any]:
    from m2tw_linter.linter import lint_mod_dir

    mod_dir = str(payload.get("mod_dir") or "").strip()
    if not mod_dir:
        raise HTTPException(status_code=400, detail="mod_dir is required")
    try:
        return lint_mod_dir(mod_dir).to_dict()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

@router.post("/api/mod/debug-json")
def api_debug_mod_json(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.mod_exporter import debug_mod_spec_json

    if "raw_json" in payload and payload["raw_json"] is not None:
        return debug_mod_spec_json(str(payload["raw_json"]))
    if "spec" in payload and payload["spec"] is not None:
        return debug_mod_spec_json(payload["spec"])
    return debug_mod_spec_json(payload)


@router.get("/api/showcase/england-chaos-preset")
def api_showcase_england_chaos_preset() -> dict[str, Any]:
    """Return a chaotic Any-Mesh + Any-Armament + Any-Mount + M2EX-Dismount preset for England."""
    if resolve_app_mode() != "demo":
        raise HTTPException(status_code=404, detail="Chaos Showcase is only enabled in demo mode.")
    cfg = _cfg()
    cat = _load_catalog(cfg)
    all_units = list((cat.get("units") or {}).items())

    # Collect vanilla@m2tw land soldier_models guaranteed to exist in packs/data_0.pack
    mesh_options: list[dict[str, str]] = []
    seen_models: set[str] = set()
    for uid, u in all_units:
        if str(u.get("source_mod") or "") != "vanilla@m2tw":
            continue
        if str(u.get("category") or "").lower() == "ship":
            continue
        sm = str(u.get("soldier_model") or "").strip()
        if not sm or sm in seen_models or any(k in sm.lower() for k in ("horse", "camel", "elephant")):
            continue
        seen_models.add(sm)
        mesh_options.append({"model": sm, "label": sm, "source_mod": "vanilla@m2tw"})
        if len(mesh_options) >= 60:
            break

    mounts_cycle = ["heavy horse", "barded horse", "eastern armoured horse", "camel", "elephant", "elephant_cannon"]
    weapons_cycle = [
        {"pri": "lance", "pri_atk": 16, "pri_chg": 12, "missile": "no", "range": 0, "ammo": 0, "sec": "sword", "sec_atk": 11},
        {"pri": "arquebus", "pri_atk": 15, "pri_chg": 2, "missile": "arquebus_bullet", "range": 110, "ammo": 25, "sec": "mace", "sec_atk": 9},
        {"pri": "longbow", "pri_atk": 12, "pri_chg": 2, "missile": "arrow", "range": 160, "ammo": 30, "sec": "sword", "sec_atk": 10},
        {"pri": "two_handed_sword", "pri_atk": 18, "pri_chg": 8, "missile": "no", "range": 0, "ammo": 0, "sec": "none", "sec_atk": 0},
        {"pri": "halberd", "pri_atk": 15, "pri_chg": 7, "missile": "no", "range": 0, "ammo": 0, "sec": "sword", "sec_atk": 10},
        {"pri": "crossbow", "pri_atk": 14, "pri_chg": 2, "missile": "bolt", "range": 140, "ammo": 28, "sec": "mace", "sec_atk": 9},
    ]

    picked: list[dict[str, Any]] = []
    seen_types: set[str] = set()
    for idx, (uid, u) in enumerate(all_units):
        if str(u.get("category") or "").lower() == "ship":
            continue
        utype = str(u.get("original_type") or uid)
        if utype in seen_types:
            continue
        seen_types.add(utype)
        stats = dict(u.get("stats") or {})
        w = weapons_cycle[idx % len(weapons_cycle)]
        mnt = mounts_cycle[idx % len(mounts_cycle)]
        smodel = str(u.get("soldier_model") or (mesh_options[idx % len(mesh_options)]["model"] if mesh_options else "peasant"))
        picked.append({
            "unit_id": uid,
            "type": f"Test Unit {len(picked) + 1} - {utype}",
            "dictionary": f"Test_Unit_{len(picked) + 1}",
            "source_mod": str(u.get("source_mod") or "vanilla"),
            "category": "cavalry" if mnt else "infantry",
            "class": "missile" if w["missile"] != "no" else "heavy",
            "soldier_model": smodel,
            "soldier_count": 24 if "elephant" not in mnt else 6,
            "pri_weapon": w["pri"],
            "pri_missile": w["missile"],
            "pri_range": w["range"],
            "pri_ammo": w["ammo"],
            "sec_weapon": w["sec"],
            "sec_attack": w["sec_atk"],
            "attack": w["pri_atk"],
            "charge": w["pri_chg"],
            "defence": int(stats.get("defence") or 14),
            "cost": int(stats.get("cost") or 750),
            "mount": mnt,
            "can_dismount": True,
            "dismount_model": smodel,
            "ownership": ["england"],
        })
        if len(picked) >= 6:
            break

    if not picked:
        for idx in range(4):
            w = weapons_cycle[idx]
            mnt = mounts_cycle[idx]
            smodel = ["teutonic_knights", "jaguar_warriors", "sherwood_archers", "dismounted_feudal_knights"][idx]
            picked.append({
                "unit_id": f"chaos_{smodel}",
                "type": f"Test Unit {idx + 1} - {smodel.replace('_', ' ').title()}",
                "dictionary": f"Test_Unit_{idx + 1}",
                "source_mod": "showcase_preset",
                "category": "cavalry",
                "class": "missile" if w["missile"] != "no" else "heavy",
                "soldier_model": smodel,
                "soldier_count": 32,
                "pri_weapon": w["pri"],
                "pri_missile": w["missile"],
                "pri_range": w["range"],
                "pri_ammo": w["ammo"],
                "sec_weapon": w["sec"],
                "sec_attack": w["sec_atk"],
                "attack": w["pri_atk"],
                "charge": w["pri_chg"],
                "defence": 16,
                "cost": 850,
                "mount": mnt,
                "can_dismount": True,
                "dismount_model": smodel,
                "ownership": ["england"],
            })

    # Test Unit 7: Always Cannon (siege), with a randomly picked foot Mesh
    import random
    infantry_meshes = [
        mo["model"] for mo in mesh_options
        if not any(k in mo["model"].lower() for k in ("horse", "camel", "elephant"))
    ]
    rand_artillery_mesh = random.choice(infantry_meshes) if infantry_meshes else "jaguar_warriors"
    picked.append({
        "unit_id": "chaos_random_cannon",
        "type": f"Test Unit 7 - Cannon ({rand_artillery_mesh})",
        "dictionary": "Test_Unit_7",
        "source_mod": "showcase_preset",
        "category": "siege",
        "class": "missile",
        "engine": "cannon",
        "soldier_model": rand_artillery_mesh,
        "soldier_count": 16,
        "pri_weapon": "arquebus",
        "pri_missile": "cannon_shot",
        "pri_range": 340,
        "pri_ammo": 30,
        "sec_weapon": "sword",
        "sec_attack": 14,
        "attack": 45,
        "charge": 4,
        "defence": 14,
        "cost": 1150,
        "mount": "",
        "can_dismount": False,
        "dismount_model": rand_artillery_mesh,
        "ownership": ["england"],
    })

    return {
        "mod_name": "england_chaos_demo",
        "faction": "england",
        "units": picked,
        "mesh_options": mesh_options[:60],
        "mount_options": ["", "heavy horse", "mailed horse", "barded horse", "eastern armoured horse", "camel", "elephant", "elephant_rocket", "elephant_cannon"],
        "weapon_options": weapons_cycle,
    }

@router.post("/api/showcase/export-mod-zip")
def api_showcase_export_mod_zip(payload: dict[str, Any]) -> Response:
    """Export an ultra-lightweight custom unit mix-and-match mod bundle (.zip + install_mod.bat) in memory."""
    if resolve_app_mode() != "demo":
        raise HTTPException(status_code=404, detail="Chaos Showcase export is only enabled in demo mode.")
    import io
    import re
    import tempfile
    import zipfile
    from orchestrator.mod_exporter import compile_mod_from_spec_json
    from orchestrator.recipe_builder import export_recipe_bundle

    raw_name = str(payload.get("mod_name") or "england_chaos_demo")
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", raw_name).strip("_") or "england_chaos_demo"
    faction = re.sub(r"[^A-Za-z0-9_]+", "_", str(payload.get("faction") or "england")).strip("_") or "england"
    raw_units = payload.get("units") or []
    if not isinstance(raw_units, list) or not raw_units:
        raise HTTPException(status_code=400, detail="At least one unit is required to export a mod bundle.")

    base_edu_units: list[dict[str, Any]] = []
    base_models: dict[str, dict[str, Any]] = {}
    base_models_ci: dict[str, str] = {}
    seen_names: set[str] = set()
    try:
        from m2tw_indexer import db as fdb
        cfg_now = _cfg()
        db_file = fdb.db_path(cfg_now)
        if db_file.is_file():
            conn = fdb.connect(cfg_now, readonly=True)
            try:
                rows = conn.execute(
                    "SELECT cr.doc_json FROM config_records cr "
                    "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                    "WHERE mr.mod_id = 'vanilla@m2tw' AND cr.kind = 'edu' "
                    "ORDER BY mr.rowid"
                ).fetchall()
                for (doc_str,) in rows:
                    d = json.loads(doc_str)
                    if d.get("raw_block") and d.get("type"):
                        base_edu_units.append({"type": d["type"], "raw_block": d["raw_block"]})
                        seen_names.add(str(d["type"]))
                m_rows = conn.execute(
                    "SELECT cr.doc_json FROM config_records cr "
                    "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                    "WHERE mr.mod_id = 'vanilla@m2tw' AND cr.kind = 'modeldb' "
                    "ORDER BY mr.rowid"
                ).fetchall()
                for (mdoc_str,) in m_rows:
                    md = json.loads(mdoc_str)
                    mname = str(md.get("name") or "").strip()
                    if mname:
                        base_models[mname] = md
                        base_models_ci[mname.lower()] = mname
            finally:
                conn.close()
    except Exception:
        pass

    def _lp(s: str) -> str:
        return f"{len(s)} {s}" if s else "0"

    def _model_tex_att_rows(md: dict[str, Any]) -> tuple[list[str], list[str], list[str]]:
        extra_paths: list[str] = []
        ftexs = list(md.get("faction_textures") or [])
        if ftexs and not any(str(ft.get("faction") or "").lower() == faction.lower() for ft in ftexs):
            ft_copy = dict(ftexs[0])
            ft_copy["faction"] = faction
            ftexs.append(ft_copy)
        tex_rows: list[str] = []
        for ft in ftexs:
            fac = str(ft.get("faction") or "")
            diff = str(ft.get("diffuse_path") or ft.get("diffuse") or "")
            norm = str(ft.get("normal_path") or ft.get("normal") or "")
            spr = str(ft.get("sprite_path") or ft.get("sprite") or "")
            tex_rows.append(f"{_lp(fac)} {_lp(diff)} {_lp(norm)} {_lp(spr)}")
            for p in (diff, norm, spr):
                if p:
                    extra_paths.append(p if p.startswith("data/") else f"data/{p}")
        fatts = list(md.get("faction_attachments") or [])
        if fatts and not any(str(fa.get("faction") or "").lower() == faction.lower() for fa in fatts):
            fa_copy = dict(fatts[0])
            fa_copy["faction"] = faction
            fatts.append(fa_copy)
        att_rows: list[str] = []
        for fa in fatts:
            fac = str(fa.get("faction") or "")
            adiff = str(fa.get("att_diffuse_path") or fa.get("diffuse") or "")
            anorm = str(fa.get("att_normal_path") or fa.get("normal") or "")
            att_rows.append(f"{_lp(fac)} {_lp(adiff)} {_lp(anorm)} 0")
            for p in (adiff, anorm):
                if p:
                    extra_paths.append(p if p.startswith("data/") else f"data/{p}")
        return tex_rows, att_rows, extra_paths

    weapon_donor_models = {
        "sword": ["dismounted_english_knights", "feudal_knights"],
        "mace": ["mailed_knights", "dismounted_feudal_knights"],
        "longbow": ["sherwood_archers", "longbowmen", "yeoman_archers"],
        "crossbow": ["pavise_crossbowmen", "crossbowmen", "genoese_crossbowmen"],
        "arquebus": ["arquebusiers", "hand_gunners", "musketeers"],
        "halberd": ["halberd_militia", "swiss_pikemen", "heavy_billmen"],
        "two_handed_sword": ["dismounted_feudal_knights", "forlorn_hope", "zweihander"],
        "lance": ["feudal_knights", "mailed_knights"],
    }
    extra_vanilla_assets: list[str] = []
    mesh_syntheses: list[dict[str, Any]] = []
    if base_models:
        extra_vanilla_assets.append("data/unit_models/battle_models.modeldb")

    edu_units: list[dict[str, Any]] = []
    for idx, u in enumerate(raw_units[:40]):
        if not isinstance(u, dict):
            continue
        utype = str(u.get("type") or u.get("unit_id") or f"Chaos_Unit_{idx+1}").strip()
        if utype in seen_names:
            utype = f"{utype}_{idx+1}"
        seen_names.add(utype)
        udict = re.sub(r"[^A-Za-z0-9_]+", "_", str(u.get("dictionary") or utype)).strip("_") or f"Chaos_Unit_{idx+1}"
        sc = max(1, min(240, int(u.get("soldier_count") or 40)))
        atk = max(1, min(99, int(u.get("attack") or 12)))
        chg = max(0, min(99, int(u.get("charge") or 6)))
        dfn = max(0, min(99, int(u.get("defence") or 14)))
        cost = max(10, min(50000, int(u.get("cost") or 650)))
        mnt = str(u.get("mount") or "").strip()
        smodel = str(u.get("soldier_model") or "peasant").strip()
        pri_missile = str(u.get("pri_missile") or "no").strip() or "no"
        pri_range = int(u.get("pri_range") or (140 if pri_missile != "no" else 0))
        pri_ammo = int(u.get("pri_ammo") or (25 if pri_missile != "no" else 0))
        sec_weapon = str(u.get("sec_weapon") or "sword").strip()
        sec_atk = int(u.get("sec_attack") or (10 if sec_weapon not in ("", "none", "no") else 0))
        can_dismount = bool(u.get("can_dismount", bool(mnt))) and bool(mnt)
        dismount_model = str(u.get("dismount_model") or smodel).strip()
        cat_val = "cavalry" if mnt else str(u.get("category") or "infantry")
        cls_val = "missile" if pri_missile != "no" else str(u.get("class") or "heavy")

        unit_doc: dict[str, Any] = {
            "type": utype,
            "dictionary": udict,
            "category": cat_val,
            "class": cls_val,
            "engine": str(u.get("engine") or ("cannon" if cat_val == "siege" else "")) or None,
            "soldier_model": smodel,
            "ownership": [faction],
            "mount": mnt or None,
            "stats": {
                "soldier_count": sc,
                "pri_atk": atk,
                "pri_chg": chg,
                "pri_missile": pri_missile,
                "pri_range": pri_range,
                "pri_ammo": pri_ammo,
                "pri_weapon_type": "missile" if pri_missile != "no" else "melee",
                "pri_tech_type": "missile_gunpowder" if "musket" in pri_missile else ("missile_mechanical" if pri_missile != "no" else "melee_simple"),
                "sec_atk": sec_atk,
                "sec_chg": max(0, sec_atk // 3),
                "sec_weapon_type": "melee" if sec_atk > 0 else "no",
                "armour": max(0, dfn // 2),
                "defence_skill": max(0, dfn - dfn // 2),
                "shield": 3 if sec_weapon in ("sword", "mace") else 0,
                "cost": cost,
                "upkeep": max(10, cost // 4),
            },
        }
        dw_key = str(u.get("dismount_weapon") or ("longbow" if pri_missile == "arrow" else "crossbow" if pri_missile == "bolt" else "arquebus" if "musket" in pri_missile else "sword"))
        src_key = base_models_ci.get(smodel.lower())
        if src_key and src_key in base_models:
            src_md = base_models[src_key]
            src_meshes = list(src_md.get("meshes") or [])
            if src_meshes:
                body_rel = src_meshes[0] if src_meshes[0].startswith("data/") else f"data/{src_meshes[0]}"
                extra_vanilla_assets.append(body_rel)
                tex_rows, att_rows, tex_paths = _model_tex_att_rows(src_md)
                extra_vanilla_assets.extend(tex_paths)

                pri_w = str(u.get("pri_weapon") or "lance")
                attach_rel = ""
                attach_md = None
                for cand in weapon_donor_models.get(pri_w, []):
                    ck = base_models_ci.get(cand.lower())
                    if ck and base_models[ck].get("meshes"):
                        attach_md = base_models[ck]
                        cm = attach_md["meshes"][0]
                        attach_rel = cm if cm.startswith("data/") else f"data/{cm}"
                        extra_vanilla_assets.append(attach_rel)
                        _, d_att_rows, d_att_paths = _model_tex_att_rows(attach_md)
                        if d_att_rows:
                            att_rows = d_att_rows
                            extra_vanilla_assets.extend(d_att_paths)
                        break

                synth_name = f"chaos_unit_{idx + 1}"
                out_mesh_rel = f"data/unit_models/_Chaos/{synth_name}_lod0.mesh"
                src_skels = list(src_md.get("skeletons") or [])
                if mnt:
                    mnt_low = mnt.lower()
                    m_type = "Camel" if "camel" in mnt_low else ("Elephant" if "elephant" in mnt_low else "Horse")
                    if m_type == "Horse":
                        skel_pri = "MTW2_HR_Bow" if pri_missile != "no" else "MTW2_HR_Sword"
                    else:
                        skel_pri = src_skels[0] if src_skels else "MTW2_HR_Sword"
                    pri_anim = "MTW2_HR_Bow_Primary" if pri_missile != "no" else "MTW2_Sword_Primary"
                else:
                    m_type = "None"
                    donor_skels = list((attach_md or {}).get("skeletons") or [])
                    skel_pri = donor_skels[0] if donor_skels else (src_skels[0] if src_skels else "MTW2_Swordsman")
                    pri_anim = "MTW2_Sword_Primary"

                mesh_syntheses.append({
                    "model_name": synth_name,
                    "base_model": src_key,
                    "body_mesh": body_rel,
                    "attach_mesh": attach_rel,
                    "out_mesh": out_mesh_rel,
                    "tex_rows": tex_rows,
                    "att_rows": att_rows,
                    "mount_type": m_type,
                    "skeleton_pri": skel_pri,
                    "pri_anim": pri_anim,
                })
                unit_doc["soldier_model"] = synth_name
                unit_doc["armour_ug_models"] = synth_name

                if can_dismount:
                    dm_name = f"{synth_name}_dismount"
                    dm_out = f"data/unit_models/_Chaos/{dm_name}_lod0.mesh"
                    dm_attach = ""
                    dm_md = None
                    dm_att_rows = list(att_rows)
                    for cand in weapon_donor_models.get(dw_key, []):
                        ck = base_models_ci.get(cand.lower())
                        if ck and base_models[ck].get("meshes"):
                            dm_md = base_models[ck]
                            cm = dm_md["meshes"][0]
                            dm_attach = cm if cm.startswith("data/") else f"data/{cm}"
                            extra_vanilla_assets.append(dm_attach)
                            _, d2_att_rows, d2_att_paths = _model_tex_att_rows(dm_md)
                            if d2_att_rows:
                                dm_att_rows = d2_att_rows
                                extra_vanilla_assets.extend(d2_att_paths)
                            break
                    dm_skels = list((dm_md or {}).get("skeletons") or [])
                    d_skel = dm_skels[0] if dm_skels else "MTW2_Swordsman"
                    mesh_syntheses.append({
                        "model_name": dm_name,
                        "base_model": src_key,
                        "body_mesh": body_rel,
                        "attach_mesh": dm_attach,
                        "out_mesh": dm_out,
                        "tex_rows": tex_rows,
                        "att_rows": dm_att_rows,
                        "mount_type": "None",
                        "skeleton_pri": d_skel,
                        "pri_anim": "MTW2_Sword_Primary",
                    })
                    dismount_model = dm_name

        if can_dismount:
            dw_map = {
                "sword": f"{max(6, atk - 2)}, {max(2, chg // 2)}, no, 0, 0, melee, melee_simple, slashing, sword, 25, 1",
                "two_handed_sword": f"{max(8, atk)}, {max(3, chg // 2)}, no, 0, 0, melee, melee_simple, slashing, sword, 25, 1",
                "halberd": f"{max(7, atk - 1)}, {max(3, chg // 2)}, no, 0, 0, melee, melee_simple, piercing, spear, 25, 1",
                "mace": f"{max(7, atk - 1)}, {max(2, chg // 2)}, no, 0, 0, melee, melee_simple, blunt, mace, 25, 1",
                "longbow": f"{max(6, atk - 2)}, 2, arrow, 160, 30, missile, missile_mechanical, piercing, none, 25, 1",
                "crossbow": f"{max(7, atk - 1)}, 2, bolt, 140, 28, missile, missile_mechanical, piercing, none, 25, 1",
                "arquebus": f"{max(8, atk)}, 2, arquebus_bullet, 110, 25, missile, missile_gunpowder, piercing, none, 25, 1",
            }
            d_pri = dw_map.get(dw_key, dw_map["sword"])
            unit_doc["can_dismount"] = True
            unit_doc["dismount_model"] = dismount_model
            unit_doc["dismount_stat_pri"] = d_pri
        edu_units.append(unit_doc)

    export_mode = str(payload.get("export_mode") or "legacy_edu").strip().lower()
    mod_spec: dict[str, Any] = {
        "schema_version": "m2ex.mod_spec.v1",
        "mod_id": safe_name,
        "mod_name": safe_name,
        "target_faction": faction,
        "export_mode": export_mode,
        "edu": {"units": edu_units if export_mode == "m2ex_squirrel" else (base_edu_units + edu_units)},
    }
    if export_mode == "m2ex_squirrel":
        mod_spec["custom_units"] = edu_units

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        tmp_cfg = FactoryConfig.default(dev_root=tmp_path / "_cfg")
        tmp_cfg.ensure_dirs()
        compile_mod_from_spec_json(tmp_cfg, mod_spec, tmp_path, check_lint=False)

        # Generate procedural RGBA TGA unit card + unit_info card per custom unit
        art_files = _generate_procedural_unit_cards(edu_units, default_faction=faction)

        export_recipe_bundle(
            None,
            mod_spec,
            tmp_path,
            art_files=art_files,
            extra_vanilla_assets=extra_vanilla_assets,
            mesh_syntheses=mesh_syntheses,
            include_runner=True,
            include_installer=True,
        )
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(tmp_path.rglob("*")):
                if p.is_file() and "_cfg" not in p.parts:
                    zf.write(p, p.relative_to(tmp_path).as_posix())
        buf.seek(0)
        return Response(
            content=buf.getvalue(),
            media_type="application/zip",
            headers={"Content-Disposition": f'attachment; filename="{safe_name}.zip"'},
        )

def _generate_procedural_unit_cards(
    units: list[dict[str, Any]],
    default_faction: str = "england",
) -> dict[str, bytes]:
    """Generate deterministic RGBA TGA unit + unit_info cards for custom EDU units."""
    art_files: dict[str, bytes] = {}
    if not units:
        return art_files
    try:
        import hashlib
        import io
        from PIL import Image, ImageDraw

        for udoc in units:
            udict = str(udoc.get("dictionary") or "").strip()
            if not udict:
                continue
            owners = [
                str(f).strip() for f in (udoc.get("ownership") or []) if str(f).strip()
            ] or [str(udoc.get("faction") or default_faction).strip() or default_faction]
            for fac in owners:
                seed = hashlib.sha256(
                    f"{fac}:{udict}:{udoc.get('soldier_model')}:{udoc.get('mount')}".encode("utf-8")
                ).digest()
                bg = (40 + seed[0] % 120, 30 + seed[1] % 90, 35 + seed[2] % 110, 255)
                accent = (180 + seed[3] % 70, 120 + seed[4] % 110, 40 + seed[5] % 100, 255)
                for rel, sz in (
                    (f"data/ui/units/{fac}/#{udict}.tga", (48, 64)),
                    (f"data/ui/unit_info/{fac}/{udict}_info.tga", (160, 210)),
                ):
                    im = Image.new("RGBA", sz, bg)
                    dr = ImageDraw.Draw(im)
                    w_px, h_px = sz
                    dr.rectangle([2, 2, w_px - 3, h_px - 3], outline=accent, width=max(2, w_px // 24))
                    dr.polygon(
                        [
                            (w_px // 2, h_px // 5),
                            (w_px * 3 // 4, h_px // 2),
                            (w_px // 2, h_px * 4 // 5),
                            (w_px // 4, h_px // 2),
                        ],
                        fill=accent,
                    )
                    if udoc.get("mount"):
                        dr.rectangle([4, h_px - max(8, h_px // 8), w_px - 5, h_px - 4], fill=(220, 180, 70, 255))
                    tga_buf = io.BytesIO()
                    im.save(tga_buf, format="TGA")
                    art_files[rel] = tga_buf.getvalue()
    except Exception:
        pass
    return art_files

def _prefer_vanilla_unit_cards(
    units: list[dict[str, Any]],
    mod_root: Path,
    art_files: dict[str, bytes],
    default_faction: str = "england",
) -> None:
    """Replace synthetic diamond placeholder cards with matching real vanilla TGAs when available."""
    for udoc in units:
        udict = str(udoc.get("dictionary") or "").strip()
        if not udict:
            continue
        owners = [
            str(f).strip() for f in (udoc.get("ownership") or []) if str(f).strip()
        ] or [str(udoc.get("faction") or default_faction).strip() or default_faction]
        soldier = str(udoc.get("soldier_model") or "").strip().lower()
        uclass = str(udoc.get("class") or "").strip().lower()
        ucat = str(udoc.get("category") or "").strip().lower()
        name_l = f"{udict} {udoc.get('type') or ''} {soldier}".lower()

        candidates: list[str] = []
        if udoc.get("card_source"):
            candidates.append(str(udoc["card_source"]).strip())
        if soldier:
            candidates.append(soldier)
        if "arquebus" in name_l or "musket" in name_l:
            candidates.extend(["arquebusiers", "hand_gunners"])
        if "grenadier" in name_l:
            candidates.extend(["hand_gunners", "arquebusiers"])
        if "cuirassier" in name_l or "reiter" in name_l or "pistol" in name_l:
            candidates.extend(["reiters", "feudal_knights"])
        if "teutonic" in name_l and "sergeant" in name_l:
            candidates.extend(["armored_sergeants", "teutonic_knights"])
        elif "sergeant" in name_l:
            candidates.extend(["armored_sergeants", "sergeant_spearmen"])
        if "spear" in name_l or uclass == "spearmen":
            candidates.extend(["sergeant_spearmen", "spear_militia", "peasant_spearmen"])
        if ucat == "cavalry" or udoc.get("mount"):
            candidates.extend(["reiters", "feudal_knights", "mounted_sergeants"])
        elif uclass == "missile":
            candidates.extend(["arquebusiers", "crossbow_militia", "peasant_archers"])
        else:
            candidates.extend(["armored_sergeants", "sergeant_spearmen", "dismounted_feudal_knights"])

        for fac in owners:
            units_dir = mod_root / "data" / "ui" / "units" / fac
            info_dir = mod_root / "data" / "ui" / "unit_info" / fac
            chosen_base: str | None = None
            for cand in candidates:
                if (units_dir / f"#{cand}.tga").is_file() and (info_dir / f"{cand}_info.tga").is_file():
                    chosen_base = cand
                    break
            if chosen_base is None and units_dir.is_dir():
                for cand in candidates:
                    if (units_dir / f"#{cand}.tga").is_file():
                        chosen_base = cand
                        break
            if chosen_base:
                u_src = units_dir / f"#{chosen_base}.tga"
                if u_src.is_file():
                    art_files[f"data/ui/units/{fac}/#{udict}.tga"] = u_src.read_bytes()
                i_src = info_dir / f"{chosen_base}_info.tga"
                if i_src.is_file():
                    art_files[f"data/ui/unit_info/{fac}/{udict}_info.tga"] = i_src.read_bytes()

@router.post("/api/mod/seed-features")
def api_mod_seed_features(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.feature_preset_builder import seed_feature_defaults_from_base

    base_mod_id = str(payload.get("base_mod_id") or "vanilla@m2tw").strip()
    features = dict(payload.get("features") or {})
    seeded = seed_feature_defaults_from_base(_cfg(), base_mod_id, features)
    return {"ok": True, "spec": seeded}

@router.post("/api/mod/validate-spec")
def api_mod_validate_spec(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.feature_preset_builder import validate_enabled_features
    from orchestrator.mod_exporter import verify_edu_modeldb_refs

    errs = validate_enabled_features(payload)
    ref_rep = verify_edu_modeldb_refs(payload, Path("."))
    if not ref_rep.get("ok", True):
        errs.extend(ref_rep.get("errors") or [])
    return {"ok": len(errs) == 0, "errors": errs}

@router.get("/api/mod/sample-spec")
def api_mod_sample_spec(name: str = "teutonic_prussia_exp") -> dict[str, Any]:
    import json as _json
    import re as _re
    safe = _re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("_") or "teutonic_prussia_exp"
    sample_path = Path("exports") / f"{safe}.json"
    if sample_path.is_file():
        return {"ok": True, "spec": _json.loads(sample_path.read_text(encoding="utf-8"))}
    return {
        "ok": True,
        "spec": {
            "schema_version": "m2ex.mod_spec.v1",
            "mod_id": "m2ex_sample_mod",
            "base_mod_id": "vanilla@m2tw",
            "export_mode": "m2ex_squirrel",
            "features": {"hoi_logistics_refit": True, "aor_ethnicity": True, "vassal_tribute_rebellion": True},
            "descr_ex": {"max_factions": 35, "unit_replenish_rate": 15.0, "unit_replenish_cost": 0.5, "siege_surrender": True},
        },
    }

@router.post("/api/mod/compile-spec-zip")
def api_mod_compile_spec_zip(payload: dict[str, Any]) -> Response:
    import io
    import re
    import tempfile
    import zipfile
    from orchestrator.mod_exporter import compile_mod_from_spec_json
    from orchestrator.recipe_builder import export_recipe_bundle

    spec = dict(payload)
    spec.setdefault("schema_version", "m2ex.mod_spec.v1")
    spec.setdefault("export_mode", "m2ex_squirrel")
    raw_name = str(spec.get("mod_id") or spec.get("mod_name") or "m2ex_custom_mod")
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", raw_name).strip("_") or "m2ex_custom_mod"
    spec["mod_id"] = safe_name

    custom_units = list(spec.get("custom_units") or [])
    edu_units = list((spec.get("edu") or {}).get("units") or [])
    seen_dicts: set[str] = set()
    card_units: list[dict[str, Any]] = []
    for udoc in custom_units + edu_units:
        udict = str(udoc.get("dictionary") or "").strip()
        if udict and udict not in seen_dicts:
            seen_dicts.add(udict)
            card_units.append(udoc)
    art_files = _generate_procedural_unit_cards(
        card_units,
        default_faction=str(spec.get("default_faction") or "england"),
    )
    extra_vanilla_assets = list(spec.get("extra_vanilla_assets") or [])
    mesh_syntheses = list(spec.get("mesh_syntheses") or [])

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        try:
            compile_mod_from_spec_json(_cfg(), spec, tmp_path, check_lint=True)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        _prefer_vanilla_unit_cards(
            card_units,
            tmp_path,
            art_files,
            default_faction=str(spec.get("default_faction") or "england"),
        )
        export_recipe_bundle(
            None,
            spec,
            tmp_path,
            art_files=art_files,
            extra_vanilla_assets=extra_vanilla_assets,
            mesh_syntheses=mesh_syntheses,
            include_runner=True,
            include_installer=True,
        )
        for rel_path, raw_bytes in art_files.items():
            direct_path = tmp_path / rel_path
            if not direct_path.exists():
                direct_path.parent.mkdir(parents=True, exist_ok=True)
                direct_path.write_bytes(raw_bytes)
        from orchestrator.acceptance_trace import generate_acceptance_test_plan
        plan_rep = generate_acceptance_test_plan(spec)
        (tmp_path / "TEST_PLAN.md").write_text(plan_rep["markdown"], encoding="utf-8")
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(tmp_path.rglob("*")):
                if p.is_file():
                    zf.write(p, p.relative_to(tmp_path).as_posix())
        buf.seek(0)
        return Response(
            content=buf.getvalue(),
            media_type="application/zip",
            headers={"Content-Disposition": f'attachment; filename="{safe_name}.zip"'},
        )

