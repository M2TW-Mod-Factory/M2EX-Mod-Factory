"""Atomic FastAPI router for 3D Composer, Unit Studio, and Reskin."""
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



router = APIRouter(tags=["composer", "studio"])

@router.post("/api/reskin/generate-ug")
def api_reskin_generate_ug(req: ReskinGenerateReq) -> dict[str, Any]:
    cfg = _cfg()
    p = object_path(cfg.media_objects_dir, req.texture_sha256)
    if not p.is_file():
        raise HTTPException(status_code=404, detail="Texture object not found in CAS")
    pdir = cfg.projects_dir / req.project_name
    if not pdir.is_dir():
        raise HTTPException(status_code=404, detail="Project not found")
    out_dir = pdir / "layers" / req.layer_id / "data" / "unit_models" / "custom_reskins" / req.base_name
    return generate_ug_reskin_bundle(
        p.read_bytes(),
        out_dir,
        req.base_name,
        tint_hex=req.tint_hex,
        tint_strength=req.tint_strength,
    )

# --- Project, Base Units Override, & Profile/Layers APIs ---

@router.get("/api/composer/recipes")
def api_list_composer_recipes(
    project_id: str = Query(""),
    q: str = Query(""),
    status: str = Query(""),
) -> dict[str, Any]:
    from m2tw_core.runtime_db import RuntimeDB

    cfg = _cfg()
    rdb = RuntimeDB(config=cfg)
    items = rdb.list_paperdoll_recipes(project_id=project_id or None, q=q or None, status=status or None)
    return {"ok": True, "count": len(items), "recipes": items}

@router.post("/api/composer/recipes")
def api_save_composer_recipe(payload: dict[str, Any]) -> dict[str, Any]:
    from m2tw_core.runtime_db import RuntimeDB

    cfg = _cfg()
    recipe = payload.get("recipe")
    if not isinstance(recipe, dict):
        raise HTTPException(status_code=400, detail="recipe object is required")
    rdb = RuntimeDB(config=cfg)
    saved = rdb.save_paperdoll_recipe(
        recipe,
        recipe_code=str(payload.get("recipe_code") or ""),
        project_id=str(payload.get("project_id") or ""),
        label=str(payload.get("label") or ""),
    )
    return {"ok": True, **saved}

@router.get("/api/composer/recipes/{recipe_code}")
def api_get_composer_recipe(recipe_code: str) -> dict[str, Any]:
    from m2tw_core.runtime_db import RuntimeDB

    cfg = _cfg()
    rdb = RuntimeDB(config=cfg)
    item = rdb.get_paperdoll_recipe(recipe_code)
    if not item:
        raise HTTPException(status_code=404, detail=f"Recipe '{recipe_code}' not found")
    return {"ok": True, **item}

@router.delete("/api/composer/recipes/{recipe_code}")
def api_delete_composer_recipe(recipe_code: str) -> dict[str, Any]:
    from m2tw_core.runtime_db import RuntimeDB

    cfg = _cfg()
    rdb = RuntimeDB(config=cfg)
    deleted = rdb.delete_paperdoll_recipe(recipe_code)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Recipe '{recipe_code}' not found")
    return {"ok": True, "recipe_code": recipe_code}


@router.get("/api/composer/parts")
def api_composer_parts(
    category: str = Query("body"),
    q: str = Query(""),
    mod_id: str = Query(""),
    culture: str = Query(""),
    rig_family: str = Query(""),
    weapon_type: str = Query(""),
    slot_category: str = Query(""),
    skeleton: str = Query(""),
    track: str = Query(""),
    limit: int = Query(24, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    from m2tw_studio.composer_service import list_composer_parts

    return list_composer_parts(
        _cfg(),
        category=category,
        q=q,
        mod_id=mod_id,
        culture=culture,
        rig_family=rig_family,
        weapon_type=weapon_type,
        slot_category=slot_category,
        skeleton=skeleton,
        track=track,
        limit=limit,
        offset=offset,
    )

@router.get("/api/composer/mesh-tags")
def api_list_mesh_tags(request: Request) -> dict[str, Any]:
    """List user-defined culture/armour/custom tags for `.mesh` filtering."""
    from .auth import get_runtime_db

    tags_map = get_runtime_db(request).list_mesh_tags()
    cultures = sorted({v["culture"] for v in tags_map.values() if v.get("culture")})
    armours = sorted({v["armour_tier"] for v in tags_map.values() if v.get("armour_tier")})
    custom = sorted({t for v in tags_map.values() for t in (v.get("tags") or [])})
    return {
        "tags": tags_map,
        "facets": {"cultures": cultures, "armour_tiers": armours, "tags": custom},
    }

@router.post("/api/composer/mesh-tags")
def api_upsert_mesh_tag(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    """Persist user-defined culture/armour/custom tags for a `.mesh` in `runtime.db`."""
    from .auth import get_runtime_db

    sha = str(payload.get("mesh_sha256") or "").strip()
    if not sha:
        raise HTTPException(status_code=400, detail="mesh_sha256 is required")
    raw_tags = payload.get("tags") or []
    if isinstance(raw_tags, str):
        raw_tags = [s.strip() for s in raw_tags.split(",") if s.strip()]
    entry = get_runtime_db(request).upsert_mesh_tag(
        sha,
        culture=str(payload.get("culture") or ""),
        armour_tier=str(payload.get("armour_tier") or ""),
        tags=list(raw_tags),
        note=str(payload.get("note") or ""),
    )
    return {"ok": True, "entry": entry}

@router.get("/api/composer/envmap.png")
def api_composer_envmap() -> Response:
    try:
        png_bytes = render_composer_envmap_png(_cfg())
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})

@router.get("/api/composer/mesh3d/{sha256}")
def api_composer_mesh3d(sha256: str) -> dict[str, Any]:
    if len(sha256) != 64:
        raise HTTPException(status_code=400, detail="Invalid sha256")
    try:
        return get_mesh3d_bundle(_cfg(), sha256)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@router.post("/api/composer/preview3d")
def api_composer_preview3d(payload: dict[str, Any]) -> dict[str, Any]:
    try:
        return preview_composed_3d(_cfg(), payload)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@router.get("/api/composer/skeletons")
def api_composer_skeletons(
    track: str = Query(""),
    category: str = Query(""),
) -> dict[str, Any]:
    return list_composer_skeletons(_cfg(), track=track, category=category)

@router.get("/api/composer/anim_slots")
def api_composer_anim_slots(skeleton: str = Query("MTW2_2HSwordsman")) -> dict[str, Any]:
    return list_anim_slots(_cfg(), skeleton)

@router.get("/api/composer/anim")
def api_composer_anim(
    skeleton: str = Query("MTW2_2HSwordsman"),
    slot: str = Query("stand_a_idle"),
) -> dict[str, Any]:
    try:
        return load_skeleton_anim(_cfg(), skeleton, slot)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/api/studio/render-card")
def api_studio_render_card(payload: dict[str, Any]) -> dict[str, Any]:
    import base64
    from m2tw_studio.studio import render_tga_from_rgba_png

    b64 = str(payload.get("png_base64") or "").strip()
    if not b64:
        raise HTTPException(status_code=400, detail="png_base64 is required")
    if "," in b64:
        b64 = b64.split(",", 1)[1]
    w = int(payload.get("width") or 48)
    h = int(payload.get("height") or 64)
    tga_bytes = render_tga_from_rgba_png(base64.b64decode(b64), size=(w, h))
    return {"tga_base64": base64.b64encode(tga_bytes).decode("ascii"), "size": [w, h]}

@router.post("/api/composer/harvest")
def api_composer_harvest(payload: dict[str, Any]) -> dict[str, Any]:
    from m2tw_indexer.pack_harvest import harvest_official_packs

    cfg = _cfg()
    try:
        kinds_raw = str(payload.get("kinds") or "mesh,texture")
        kinds = tuple(k.strip().lower() for k in kinds_raw.split(",") if k.strip())
        return harvest_official_packs(
            cfg,
            kinds=kinds,
            scope=str(payload.get("scope") or "referenced"),
            dry_run=bool(payload.get("dry_run", True)),
            rebuild=bool(payload.get("rebuild", False)),
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.post("/api/composer/import-anim-file")
async def api_composer_import_anim_file(
    request: Request,
    filename: str = Query(...),
    mod_id: str = Query("vanilla@m2tw"),
    offset: int = Query(0, ge=0),
    total_size: int = Query(0, ge=0),
    chunk_sha256: str = Query(""),
) -> dict[str, Any]:
    import hashlib
    import os
    import re

    allowed = {"skeletons.idx", "skeletons.dat", "pack.idx", "pack.dat"}
    fname = Path(filename).name.lower()
    if fname not in allowed:
        raise HTTPException(status_code=400, detail=f"Only {sorted(allowed)} are supported")
    safe_mod = re.sub(r"[^A-Za-z0-9_@.-]+", "_", mod_id).strip("_") or "vanilla@m2tw"
    cfg = _cfg()
    stage_dir = cfg.data_vault / "staging_anims" / safe_mod
    stage_dir.mkdir(parents=True, exist_ok=True)
    body = await request.body()
    if not body and offset == 0 and total_size > 0:
        raise HTTPException(status_code=400, detail="Empty file body")
    actual_sha = hashlib.sha256(body).hexdigest()
    if chunk_sha256 and actual_sha != chunk_sha256.lower():
        raise HTTPException(status_code=400, detail=f"Chunk SHA-256 mismatch at offset {offset}")
    target = stage_dir / fname
    if offset == 0 and total_size > 0 and (not target.exists() or target.stat().st_size != total_size):
        with target.open("wb") as fp:
            fp.truncate(total_size)
    fd = os.open(target, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        written = os.pwrite(fd, body, offset) if body else 0
    finally:
        os.close(fd)
    staged = sorted(p.name for p in stage_dir.iterdir() if p.is_file())
    return {
        "ok": True,
        "mod_id": safe_mod,
        "filename": fname,
        "offset": offset,
        "chunk_bytes": written,
        "chunk_sha256": actual_sha,
        "staged": staged,
    }

@router.post("/api/composer/import-anim-commit")
def api_composer_import_anim_commit(payload: dict[str, Any]) -> dict[str, Any]:
    import re
    import shutil
    from m2tw_indexer.pack_harvest import import_animation_dir

    mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip()
    safe_mod = re.sub(r"[^A-Za-z0-9_@.-]+", "_", mod_id).strip("_") or "vanilla@m2tw"
    cfg = _cfg()
    stage_dir = cfg.data_vault / "staging_anims" / safe_mod
    if not stage_dir.is_dir():
        raise HTTPException(status_code=400, detail="No staged animation archive files found")
    expected_sizes = payload.get("expected_sizes") or {}
    for fname, exp_sz in expected_sizes.items():
        p = stage_dir / Path(str(fname)).name.lower()
        if not p.is_file() or p.stat().st_size != int(exp_sz):
            actual = p.stat().st_size if p.is_file() else -1
            raise HTTPException(status_code=400, detail=f"File size check failed for {fname}: expected {exp_sz}, got {actual}")
    try:
        res = import_animation_dir(cfg, stage_dir, mod_id=safe_mod)
        shutil.rmtree(stage_dir, ignore_errors=True)
        return res
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

