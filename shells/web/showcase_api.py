"""Atomic FastAPI router for Showcase presets and showcase mod export."""
from __future__ import annotations

import io
import json
import logging
import re
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from m2tw_core.config import FactoryConfig
from shells.web.deps import get_cfg as _cfg, load_catalog as _load_catalog, resolve_app_mode

logger = logging.getLogger(__name__)

from shells.web.unit_card_helpers import _generate_procedural_unit_cards
router = APIRouter(tags=["showcase"])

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

