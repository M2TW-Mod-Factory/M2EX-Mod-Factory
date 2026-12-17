"""Atomic FastAPI router for Catalog, CAS Assets, Inbox Ingest, Vault GC, and Backups."""
from __future__ import annotations

import io
import logging
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import Response
from pydantic import BaseModel

from m2tw_core.backup import load_backup_manifest, pack_cloud_backup
from m2tw_core.cas import object_path
from m2tw_indexer.catalog import enrich_units_catalog_from_cas, list_base_factions_and_mounts
from m2tw_indexer.db import connect as _db_connect
from m2tw_indexer.fetch_url import FetchJobManager, get_fetch_job, list_fetch_jobs, start_fetch_and_ingest_job
from m2tw_indexer.gc import gc_orphaned_objects, remove_mod_index
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.mesh_crossref import export_mesh_crossref, get_mesh_crossref_detail, query_mesh_crossrefs
from m2tw_indexer.reconstruct import reconstruct_mod
from m2tw_atlas.material_upgrade import upgrade_normal_image
from m2tw_atlas.reskin import list_unit_textures_from_cas
from m2tw_studio.composer_service import get_unit_mesh3d_bundle, render_texture_preview_png as _render_texture_preview_png, render_tga_to_png as _render_tga_to_png
from orchestrator.convert import convert_mod_to_m2ex
from shells.web.deps import get_cfg as _cfg, load_catalog as _load_catalog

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



FETCH_JOBS = FetchJobManager()
router = APIRouter(tags=["catalog", "vault"])

@router.get("/api/base/{mod_id}/meta")
def api_base_meta(mod_id: str) -> dict[str, Any]:
    cfg = _cfg()
    try:
        return list_base_factions_and_mounts(mod_id, cfg)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@router.get("/api/catalog/units")
def api_catalog_units(
    q: str = Query(""),
    grade: str = Query(""),
    mesh_grade: str = Query(""),
    skin_grade: str = Query(""),
    reskin_only: bool = Query(False),
    source: str = Query(""),
    category: str = Query(""),
    sort: str = Query("mesh_tris"),
    offset: int = Query(0, ge=0),
    limit: int = Query(60, ge=1, le=200),
) -> dict[str, Any]:
    cfg = _cfg()
    cat = _load_catalog(cfg)
    units = cat.get("units", {})
    ql = q.strip().lower()
    results = []
    for uid, u in units.items():
        if grade and u.get("quality_grade") != grade:
            continue
        if mesh_grade and u.get("mesh_grade") != mesh_grade:
            continue
        if skin_grade and u.get("skin_grade") != skin_grade:
            continue
        if reskin_only and not u.get("reskin_candidate"):
            continue
        if source and u.get("source_mod") != source:
            continue
        if category and u.get("category", "").lower() != category.lower():
            continue
        if ql:
            hay = f"{uid} {u.get('original_type','')} {u.get('orig_name','')} {u.get('dictionary','')} {' '.join(u.get('ownership',[]))}".lower()
            if ql not in hay:
                continue
        results.append({"id": uid, **u})

    if sort == "mesh_tris":
        results.sort(
            key=lambda x: (
                {"S": 0, "A": 1, "B": 2, "C": 3}.get(x.get("mesh_grade", "C"), 4),
                -(x.get("checks", {}).get("soldier_triangles", 0)),
                x.get("original_type", ""),
            )
        )
    else:
        results.sort(
            key=lambda x: (
                {"A": 0, "B": 1, "C": 2}.get(x.get("quality_grade", "C"), 3),
                x.get("original_type", ""),
            )
        )

    total = len(results)
    return {"total": total, "offset": offset, "limit": limit, "items": results[offset : offset + limit]}

@router.post("/api/catalog/enrich")
def api_catalog_enrich() -> dict[str, Any]:
    return enrich_units_catalog_from_cas(_cfg())

@router.get("/api/card/{sha256}.png")
def api_unit_card_png(sha256: str) -> Response:
    cfg = _cfg()
    if len(sha256) != 64:
        raise HTTPException(status_code=400, detail="Invalid sha256")
    p = object_path(cfg.media_objects_dir, sha256)
    if not p.is_file():
        raise HTTPException(status_code=404, detail="Card object not found")
    png_bytes = _render_tga_to_png(str(p))
    if not png_bytes:
        raise HTTPException(status_code=422, detail="Could not decode TGA card")
    return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})

# --- v0.5/v0.6 Reskin, Texture & Live 3D Mesh Studio APIs ---
@router.get("/api/unit/{unit_id}/textures")
def api_unit_textures(unit_id: str) -> dict[str, Any]:
    cfg = _cfg()
    try:
        return list_unit_textures_from_cas(unit_id, cfg)
    except (FileNotFoundError, KeyError) as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@router.get("/api/unit/{unit_id}/mesh3d")
def api_unit_mesh3d(unit_id: str, model_key: str = Query("")) -> dict[str, Any]:
    try:
        return get_unit_mesh3d_bundle(_cfg(), unit_id, model_key=model_key)
    except (KeyError, FileNotFoundError) as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/api/catalog/meshes")
def api_catalog_meshes(
    q: str = Query(""),
    mod_id: str = Query(""),
    rig_family: str = Query(""),
    min_mods: int = Query(0, ge=0),
    only_with_units: bool = Query(True),
    group_lods: bool = Query(True),
    limit: int = Query(30, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    cfg = _cfg()
    conn = _db_connect(config=cfg, readonly=True)
    try:
        return query_mesh_crossrefs(
            conn,
            q=q,
            mod_id=mod_id,
            rig_family=rig_family,
            min_mods=min_mods,
            only_with_units=only_with_units,
            group_lods=group_lods,
            limit=limit,
            offset=offset,
        )
    finally:
        conn.close()


@router.get("/api/catalog/mesh/{sha256}/usages")
def api_catalog_mesh_usages(sha256: str) -> dict[str, Any]:
    cfg = _cfg()
    conn = _db_connect(config=cfg, readonly=True)
    try:
        detail = get_mesh_crossref_detail(conn, sha256)
        if detail is None:
            raise HTTPException(status_code=404, detail=f"Mesh not found: {sha256}")
        return detail
    finally:
        conn.close()


@router.post("/api/catalog/meshes/export")
def api_catalog_meshes_export(unit_models_only: bool = Query(True)) -> dict[str, Any]:
    cfg = _cfg()
    out_dir = cfg.exports_dir if hasattr(cfg, "exports_dir") else (cfg.workspace_root / "exports")
    conn = _db_connect(config=cfg, readonly=True)
    try:
        return export_mesh_crossref(
            conn,
            json_path=out_dir / "mesh_cross_mod_units.json",
            csv_path=out_dir / "mesh_cross_mod_units.csv",
            unit_models_only=unit_models_only,
        )
    finally:
        conn.close()

@router.post("/api/reconstruct")
def api_reconstruct(req: ReconstructReq) -> dict[str, Any]:
    cfg = _cfg()
    if req.mode not in {"raw", "m2ex"}:
        raise HTTPException(status_code=400, detail="mode must be 'raw' or 'm2ex'")
    base_slug = req.target_name.strip() or f"{req.mod_id.split('@')[0]}_{req.mode}"
    out_dir = (cfg.game_root / "mods" / base_slug) if cfg.game_root else (cfg.projects_dir / "_reconstructed" / base_slug)
    try:
        rep = reconstruct_mod(
            req.mod_id,
            out_dir,
            cfg,
            workers=cfg.workers,
            mode=req.mode,
            ui_lang=req.ui_lang or None,
        )
        return rep.to_dict()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.post("/api/convert-m2ex")
def api_convert_m2ex(req: ConvertM2exReq) -> dict[str, Any]:
    cfg = _cfg()
    try:
        rep = convert_mod_to_m2ex(
            source=req.source,
            mod_name=req.mod_name,
            config=cfg,
            output_dir=req.output_dir or None,
            ui_lang=req.ui_lang or None,
            fix_text_encoding=req.fix_text_encoding,
        )
        return rep.to_dict()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.get("/api/texture/{sha256}.png")
def api_texture_preview_png(
    sha256: str,
    tier: str = Query("orig"),
    tint: str = Query(""),
    strength: int = Query(30, ge=0, le=85),
    max_px: int = Query(512, ge=128, le=2048),
    keep_alpha: bool = Query(False),
    upgrade_normal: bool = Query(False),
) -> Response:
    cfg = _cfg()
    if len(sha256) != 64:
        raise HTTPException(status_code=400, detail="Invalid sha256")
    p = object_path(cfg.media_objects_dir, sha256)
    if not p.is_file():
        gz = p.with_suffix(".gz")
        if gz.is_file():
            p = gz
        else:
            raise HTTPException(status_code=404, detail="Texture object not found")
    png_bytes = _render_texture_preview_png(str(p), tier, tint, strength, max_px=max_px, keep_alpha=keep_alpha)
    if not png_bytes:
        raise HTTPException(status_code=422, detail="Could not decode texture")
    if upgrade_normal:
        from PIL import Image

        with Image.open(io.BytesIO(png_bytes)) as im:
            upgraded = upgrade_normal_image(im)
        out = io.BytesIO()
        (upgraded.convert("RGBA") if keep_alpha else upgraded.convert("RGB")).save(out, format="PNG")
        png_bytes = out.getvalue()
    return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=3600"})


@router.get("/api/inbox")
def api_list_inbox() -> dict[str, Any]:
    cfg = _cfg()
    cfg.inbox_dir.mkdir(parents=True, exist_ok=True)
    items = []
    for entry in sorted(cfg.inbox_dir.iterdir()):
        if entry.name.endswith(".part"):
            continue
        items.append({
            "name": entry.name,
            "path": str(entry),
            "is_dir": entry.is_dir(),
            "size_mb": round(entry.stat().st_size / (1024 * 1024), 1) if entry.is_file() else None,
        })
    return {"inbox_dir": str(cfg.inbox_dir), "items": items, "jobs": list_fetch_jobs(FETCH_JOBS)}

@router.post("/api/inbox/ingest")
def api_inbox_ingest(req: IngestReq) -> dict[str, Any]:
    cfg = _cfg()
    try:
        rep = ingest_mod(
            source_dir=req.source_path,
            mod_name=req.name,
            version=req.ver,
            config=cfg,
            commit=req.commit,
            purge=req.purge,
            patch_of=req.patch_of or None,
            notes=req.notes,
            workers=cfg.workers,
        )
        if req.commit:
            enrich_units_catalog_from_cas(cfg)
        return rep.to_dict()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.post("/api/inbox/fetch-url")
def api_inbox_fetch_url(req: FetchUrlReq) -> dict[str, Any]:
    cfg = _cfg()
    job = start_fetch_and_ingest_job(
        url=req.url,
        mod_name=req.name,
        version=req.ver,
        config=cfg,
        auto_ingest=req.auto_ingest,
        commit=req.commit,
        purge=req.purge,
        patch_of=req.patch_of,
        manager=FETCH_JOBS,
    )
    return job.to_dict()

@router.get("/api/inbox/jobs")
def api_inbox_jobs() -> dict[str, Any]:
    return {"jobs": list_fetch_jobs(FETCH_JOBS)}

@router.get("/api/inbox/jobs/{job_id}")
def api_inbox_job_detail(job_id: str) -> dict[str, Any]:
    j = get_fetch_job(job_id, manager=FETCH_JOBS)
    if not j:
        raise HTTPException(status_code=404, detail="Job not found")
    return j

# --- v0.5/v0.6 Cloud Backup & CAS Garbage Collection APIs ---
@router.get("/api/vault/gc")
def api_vault_gc_preview() -> dict[str, Any]:
    return gc_orphaned_objects(_cfg(), dry_run=True).to_dict()

@router.post("/api/vault/gc")
def api_vault_gc_run() -> dict[str, Any]:
    return gc_orphaned_objects(_cfg(), dry_run=False).to_dict()

@router.delete("/api/indexes/{mod_id}")
def api_delete_index(
    mod_id: str,
    dry_run: bool = Query(False),
    force: bool = Query(False),
    gc: bool = Query(True),
) -> dict[str, Any]:
    try:
        return remove_mod_index(mod_id, _cfg(), dry_run=dry_run, force=force, run_gc=gc).to_dict()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc))

@router.get("/api/backup/status")
def api_backup_status() -> dict[str, Any]:
    cfg = _cfg()
    dry = pack_cloud_backup(cfg, dry_run=True)
    manifest = load_backup_manifest(cfg)
    return {"dry_run": dry.to_dict(), "batches": manifest.get("batches", [])}

@router.post("/api/backup/pack")
def api_backup_pack(req: PackBackupReq) -> dict[str, Any]:
    cfg = _cfg()
    try:
        rep = pack_cloud_backup(
            cfg,
            dry_run=req.dry_run,
            volume_mb=req.volume_mb,
            include_m2ex=req.include_m2ex,
        )
        return rep.to_dict()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

