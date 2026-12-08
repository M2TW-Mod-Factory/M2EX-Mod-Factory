"""Atomic FastAPI router for Legacy Profile-Based Projects and Game Launcher."""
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
from shells.web.deps import STATIC_DIR, get_cfg as _cfg, load_catalog as _load_catalog

logger = logging.getLogger(__name__)

class InitProjectReq(BaseModel):
    name: str
    base_index: str
    profile: str = "dev"
    ui_lang: str = "zh-TW"
    title_mode: str = "native"


class BuildProjectReq(BaseModel):
    profile: str = "dev"


class IngestReq(BaseModel):
    source_path: str
    name: str
    ver: str
    commit: bool = False
    purge: bool = False
    patch_of: str | None = None
    notes: str = ""


class FetchUrlReq(BaseModel):
    url: str
    name: str
    ver: str = "1.0"
    auto_ingest: bool = True
    commit: bool = True
    purge: bool = False
    patch_of: str | None = None


class LaunchReq(BaseModel):
    mod_dir: str
    rebuild_sound_cache: bool = False


class ConfigUpdateReq(BaseModel):
    paths: dict[str, Any]
    defaults: dict[str, Any] | None = None


class AddLayerReq(BaseModel):
    layer_id: str
    description: str = ""
    profile: str = "dev"


class ReskinGenerateReq(BaseModel):
    texture_sha256: str
    project_name: str
    base_name: str
    tint_hex: str = "#1d3557"
    tint_strength: float = 0.30
    layer_id: str = "02_custom_units"


class PackBackupReq(BaseModel):
    dry_run: bool = False
    volume_mb: int = 2000
    include_m2ex: bool = False


class ConvertM2exReq(BaseModel):
    source: str
    mod_name: str
    output_dir: str | None = None
    ui_lang: str | None = None
    fix_text_encoding: bool = True


class ReconstructReq(BaseModel):
    mod_id: str
    mode: str = "raw"  # "raw" | "m2ex"
    target_name: str = ""
    ui_lang: str | None = None



router = APIRouter(tags=["legacy-projects"])

@router.post("/api/projects/init")
def api_init_project(req: InitProjectReq) -> dict[str, Any]:
    cfg = _cfg()
    safe_name = "".join(c for c in req.name.strip() if c.isalnum() or c in "-_ ")
    if not safe_name:
        raise HTTPException(status_code=400, detail="Invalid project name")
    pdir = cfg.projects_dir / safe_name
    res = init_project(pdir, req.base_index, cfg, profile_name=req.profile, git_init=True)
    pj = pdir / "project.json"
    pmeta = json.loads(pj.read_text(encoding="utf-8"))
    pmeta["i18n"] = {"ui_lang": req.ui_lang, "title_mode": req.title_mode}
    pj.write_text(json.dumps(pmeta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    prof_path = pdir / "profiles" / f"{req.profile}.json"
    prof = json.loads(prof_path.read_text(encoding="utf-8"))
    prof["i18n"] = {"ui_lang": req.ui_lang, "title_mode": req.title_mode, "detail_prefix_localized_name": True}
    prof["layers"].append({
        "id": "02_custom_units",
        "path": "layers/02_custom_units",
        "enabled": True,
        "description": "Custom and modified units configured in Unit Studio",
    })
    (pdir / "layers" / "02_custom_units").mkdir(parents=True, exist_ok=True)
    prof_path.write_text(json.dumps(prof, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return res

@router.get("/api/projects/{project_name}/profile/{profile_name}")
def api_get_profile(project_name: str, profile_name: str) -> dict[str, Any]:
    cfg = _cfg()
    prof_path = cfg.projects_dir / project_name / "profiles" / f"{profile_name}.json"
    if not prof_path.is_file():
        raise HTTPException(status_code=404, detail="Profile not found")
    return json.loads(prof_path.read_text(encoding="utf-8"))

@router.put("/api/projects/{project_name}/profile/{profile_name}")
def api_save_profile(project_name: str, profile_name: str, profile_data: dict[str, Any]) -> dict[str, Any]:
    cfg = _cfg()
    pdir = cfg.projects_dir / project_name
    prof_path = pdir / "profiles" / f"{profile_name}.json"
    if not prof_path.is_file():
        raise HTTPException(status_code=404, detail="Profile not found")
    prof_path.write_text(json.dumps(profile_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Sync i18n to project.json as well
    pj = pdir / "project.json"
    if pj.is_file() and "i18n" in profile_data:
        pm = json.loads(pj.read_text(encoding="utf-8"))
        pm["i18n"] = profile_data["i18n"]
        pj.write_text(json.dumps(pm, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"ok": True, "path": str(prof_path)}

@router.post("/api/projects/{project_name}/layers")
def api_add_layer(project_name: str, req: AddLayerReq) -> dict[str, Any]:
    cfg = _cfg()
    safe_id = "".join(c for c in req.layer_id.strip() if c.isalnum() or c in "-_")
    if not safe_id:
        raise HTTPException(status_code=400, detail="Invalid layer_id")
    pdir = cfg.projects_dir / project_name
    prof_path = pdir / "profiles" / f"{req.profile}.json"
    if not prof_path.is_file():
        raise HTTPException(status_code=404, detail="Profile not found")
    prof = json.loads(prof_path.read_text(encoding="utf-8"))
    if any(l["id"] == safe_id for l in prof.get("layers", [])):
        raise HTTPException(status_code=409, detail=f"Layer '{safe_id}' already exists")
    (pdir / "layers" / safe_id).mkdir(parents=True, exist_ok=True)
    prof.setdefault("layers", []).append({
        "id": safe_id,
        "path": f"layers/{safe_id}",
        "enabled": True,
        "description": req.description or "Custom layer",
    })
    prof_path.write_text(json.dumps(prof, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return prof

@router.get("/api/projects/{project_name}/base-units")
def api_project_base_units(
    project_name: str,
    q: str = Query(""),
    faction: str = Query(""),
    offset: int = Query(0, ge=0),
    limit: int = Query(60, ge=1, le=200),
) -> dict[str, Any]:
    cfg = _cfg()
    pdir = cfg.projects_dir / project_name
    pj = pdir / "project.json"
    if not pj.is_file():
        raise HTTPException(status_code=404, detail="Project not found")
    base_id = json.loads(pj.read_text(encoding="utf-8")).get("default_base", "")
    cat = _load_catalog(cfg).get("units", {})
    ql = q.strip().lower()
    fl = faction.strip().lower()

    items = []
    for uid, u in cat.items():
        if u.get("source_mod") != base_id:
            continue
        if fl and fl not in [o.lower() for o in u.get("ownership", [])]:
            continue
        if ql:
            hay = f"{u.get('original_type','')} {u.get('orig_name','')} {u.get('dictionary','')} {' '.join(u.get('ownership',[]))}".lower()
            if ql not in hay:
                continue
        items.append({"id": uid, **u})
    items.sort(key=lambda x: x.get("original_type", ""))
    return {"base_index": base_id, "total": len(items), "offset": offset, "limit": limit, "items": items[offset : offset + limit]}

@router.get("/api/projects/{project_name}/units-spec")
def api_get_units_spec(project_name: str) -> dict[str, Any]:
    cfg = _cfg()
    spec_path = cfg.projects_dir / project_name / "layers" / "02_custom_units" / "units_spec.json"
    if not spec_path.is_file():
        return {"schema": "m2ex-unit-layer/v1", "base_overrides": [], "added_units": []}
    return json.loads(spec_path.read_text(encoding="utf-8"))

@router.put("/api/projects/{project_name}/units-spec")
def api_save_units_spec(project_name: str, spec: dict[str, Any]) -> dict[str, Any]:
    cfg = _cfg()
    spec_path = cfg.projects_dir / project_name / "layers" / "02_custom_units" / "units_spec.json"
    spec_path.parent.mkdir(parents=True, exist_ok=True)
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {
        "ok": True,
        "path": str(spec_path),
        "added_count": len(spec.get("added_units", [])),
        "override_count": len(spec.get("base_overrides", [])),
    }


@router.post("/api/projects/{project_name}/bind-recipe")
def api_bind_recipe_to_project(project_name: str, payload: dict[str, Any]) -> dict[str, Any]:
    from m2tw_core.runtime_db import RuntimeDB

    cfg = _cfg()
    recipe_code = str(payload.get("recipe_code") or "").strip()
    recipe_obj = payload.get("recipe")
    if recipe_code and not isinstance(recipe_obj, dict):
        rdb = RuntimeDB(config=cfg)
        found = rdb.get_paperdoll_recipe(recipe_code)
        if found:
            recipe_obj = found["recipe"]
            recipe_sha = found["recipe_sha256"]
        else:
            # Allow defining a stub recipe_code first and sculpting it in 3D later
            stub = {"schema": "m2ex-unit-recipe/v2", "unit_id": str(payload.get("unit_id") or recipe_code), "stub": True}
            saved_stub = rdb.save_paperdoll_recipe(
                stub,
                recipe_code=recipe_code,
                project_id=project_name,
                label=str(payload.get("display_name") or recipe_code),
            )
            recipe_obj = saved_stub["recipe"]
            recipe_sha = saved_stub["recipe_sha256"]
    elif isinstance(recipe_obj, dict):
        import hashlib as _hl
        canonical = json.dumps(recipe_obj, ensure_ascii=False, sort_keys=True)
        recipe_sha = _hl.sha256(canonical.encode("utf-8")).hexdigest()
    else:
        raise HTTPException(status_code=400, detail="recipe_code or recipe is required")

    factions_raw = payload.get("factions") or []
    if isinstance(factions_raw, str):
        factions_list = [x.strip() for x in factions_raw.split(",") if x.strip()]
    else:
        factions_list = [str(x).strip() for x in factions_raw if str(x).strip()]

    display_name = str(payload.get("display_name") or "").strip()
    descr_short = str(payload.get("descr_short") or "").strip()
    descr = str(payload.get("descr") or "").strip()
    lang = str(payload.get("lang") or "zh-TW").strip() or "zh-TW"
    source_asset_id = str(payload.get("source_asset_id") or recipe_obj.get("unit_id") or "").strip()
    unit_id = str(payload.get("unit_id") or recipe_code or f"custom_{recipe_sha[:8]}").strip()
    skin_sha = str(recipe_obj.get("skin_texture_sha") or "").strip().lower()
    texture_mode = str(payload.get("texture_mode") or "shared").strip().lower()
    if texture_mode not in {"shared", "per_faction"}:
        texture_mode = "shared"
    raw_ftex = payload.get("faction_textures")
    ftex_map: dict[str, str] = {}
    if isinstance(raw_ftex, dict):
        for fk, fv in raw_ftex.items():
            if str(fk).strip() and str(fv).strip():
                ftex_map[str(fk).strip().lower()] = str(fv).strip().lower()

    spec_path = cfg.projects_dir / project_name / "layers" / "02_custom_units" / "units_spec.json"
    if spec_path.is_file():
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
    else:
        spec = {"schema": "m2ex-unit-layer/v1", "base_overrides": [], "added_units": []}
    added = list(spec.get("added_units") or [])

    entry = {
        "id": unit_id,
        "recipe_code": recipe_code,
        "recipe_sha256": recipe_sha,
        "source_asset_id": source_asset_id,
        "naming_mode": "shared",
        "texture_mode": texture_mode,
        "factions": [
            {
                "faction_id": fid,
                "texture_sha256": (ftex_map.get(fid.lower()) or skin_sha) if texture_mode == "per_faction" else skin_sha,
            }
            for fid in factions_list
        ],
        "shared": {
            "edu_type": unit_id.replace("_", " "),
            "native_name": display_name or unit_id,
            "i18n": {
                lang: {
                    "name": display_name or unit_id,
                    "desc_short": descr_short,
                    "desc": descr,
                }
            },
        },
        "recipe": recipe_obj,
    }
    replaced_idx = next((i for i, x in enumerate(added) if x.get("id") == unit_id), None)
    if replaced_idx is not None:
        added[replaced_idx] = entry
    else:
        added.append(entry)
    spec["added_units"] = added
    spec_path.parent.mkdir(parents=True, exist_ok=True)
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {
        "ok": True,
        "unit_id": unit_id,
        "recipe_code": recipe_code,
        "factions": factions_list,
        "added_count": len(added),
    }

@router.post("/api/projects/{project_name}/build")
def api_build_project(project_name: str, req: BuildProjectReq) -> dict[str, Any]:
    cfg = _cfg()
    pdir = cfg.projects_dir / project_name
    if not pdir.is_dir():
        raise HTTPException(status_code=404, detail="Project not found")
    brep = build_project(pdir, req.profile, cfg)
    vrep = validate_mod_dir(brep.output_dir, cfg)
    return {"build": brep.to_dict(), "validate": vrep.to_dict()}

@router.post("/api/launch")
def api_launch_m2ex(req: LaunchReq) -> dict[str, Any]:
    cfg = _cfg()
    if not cfg.m2ex_exe or not cfg.m2ex_exe.is_file():
        raise HTTPException(status_code=400, detail="M2EX.exe path is not configured or missing.")
    mod_path = Path(req.mod_dir).resolve()
    cfg_file = mod_path / "configuration.cfg"
    if not cfg_file.is_file():
        raise HTTPException(status_code=400, detail=f"configuration.cfg not found in {mod_path}")
    rel_cfg = (
        f"@{cfg_file.relative_to(cfg.game_root)}"
        if cfg.game_root and str(cfg_file).lower().startswith(str(cfg.game_root).lower())
        else f"@{cfg_file}"
    )
    cmd = [str(cfg.m2ex_exe), rel_cfg]
    if req.rebuild_sound_cache:
        cmd.append("--debug.snd_save_events=1")
    subprocess.Popen(cmd, cwd=str(cfg.game_root or cfg.m2ex_exe.parent))
    return {"ok": True, "command": cmd}

# --- Inbox & Remote URL Fetch ---
