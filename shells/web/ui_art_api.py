"""Atomic FastAPI router for UI Art Registry, Asset Domains, and Texture Painter."""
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

router = APIRouter(tags=["ui-art", "asset-domains"])

@router.get("/api/ui-art")
def api_list_ui_art(
    mod_id: str = Query("vanilla@m2tw"),
    category: str = Query(""),
    only_overridden: bool = Query(False),
) -> dict[str, Any]:
    from orchestrator.ui_art_registry import (
        UI_ART_CATEGORIES,
        apply_ui_art_overrides,
        build_ui_art_registry_from_index,
        load_ui_art_overrides,
        summarize_ui_art_registry,
    )

    cfg = _cfg()
    cat_filter = category.strip().lower()
    if cat_filter and cat_filter not in UI_ART_CATEGORIES:
        raise HTTPException(status_code=400, detail=f"Invalid category: {category!r}")
    try:
        registry = build_ui_art_registry_from_index(cfg, mod_id=mod_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
    if saved_overrides:
        registry = apply_ui_art_overrides(registry, saved_overrides)

    entries = list(registry.values())
    if cat_filter:
        entries = [e for e in entries if e.get("category") == cat_filter]
    if only_overridden:
        entries = [e for e in entries if e.get("is_overridden")]

    return {
        "mod_id": mod_id,
        "summary": summarize_ui_art_registry(registry),
        "filtered_count": len(entries),
        "entries": entries,
    }

@router.post("/api/ui-art/override")
def api_override_ui_art(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.ui_art_registry import (
        apply_ui_art_overrides,
        build_ui_art_registry_from_index,
        is_valid_sha256,
        load_ui_art_overrides,
        normalize_ui_rel_path,
        save_ui_art_overrides,
        summarize_ui_art_registry,
    )

    cfg = _cfg()
    mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip() or "vanilla@m2tw"
    verify_cas = bool(payload.get("verify_cas", False))

    raw_items = payload.get("overrides")
    if raw_items is None:
        raw_items = [
            {
                "rel_path": payload.get("rel_path"),
                "replacement_sha256": payload.get("replacement_sha256"),
                "source_sha256": payload.get("source_sha256"),
                "category": payload.get("category"),
                "replacement_vault": payload.get("replacement_vault"),
                "notes": payload.get("notes"),
            }
        ]

    try:
        registry = build_ui_art_registry_from_index(cfg, mod_id=mod_id)
    except FileNotFoundError:
        registry = {}

    saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
    if saved_overrides:
        registry = apply_ui_art_overrides(registry, saved_overrides)

    try:
        updated_registry = apply_ui_art_overrides(registry, raw_items)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    cas_missing: list[str] = []
    new_overrides = dict(saved_overrides)
    items_list = raw_items if isinstance(raw_items, list) else [
        {"rel_path": k, **(v if isinstance(v, dict) else {"replacement_sha256": v})}
        for k, v in raw_items.items()
    ]
    touched_paths: list[str] = []
    for item in items_list:
        rel_norm = normalize_ui_rel_path(str(item.get("rel_path") or ""))
        if not rel_norm:
            continue
        touched_paths.append(rel_norm)
        entry = updated_registry.get(rel_norm)
        rep_sha = str((entry or {}).get("replacement_sha256") or "").strip().lower()
        if rep_sha:
            vault = str((entry or {}).get("replacement_vault") or "media")
            in_cas = (
                object_path(cfg.objects_dir_for_vault(vault), rep_sha).is_file()
                or object_path(cfg.media_objects_dir, rep_sha).is_file()
                or object_path(cfg.data_objects_dir, rep_sha).is_file()
            )
            if not in_cas:
                cas_missing.append(f"{rel_norm}:{rep_sha}")
            new_overrides[rel_norm] = {
                "rel_path": rel_norm,
                "replacement_sha256": rep_sha,
                "category": (entry or {}).get("category"),
                "replacement_vault": vault,
                "notes": (entry or {}).get("notes") or "",
            }
            if (entry or {}).get("source_sha256"):
                new_overrides[rel_norm]["source_sha256"] = entry["source_sha256"]
        else:
            new_overrides.pop(rel_norm, None)

    if verify_cas and cas_missing:
        raise HTTPException(
            status_code=404,
            detail=f"Replacement SHA-256 object(s) not found in CAS: {', '.join(cas_missing)}",
        )

    overrides_path = save_ui_art_overrides(cfg, new_overrides, mod_id=mod_id)
    return {
        "ok": True,
        "mod_id": mod_id,
        "overrides_path": str(overrides_path),
        "touched_paths": touched_paths,
        "cas_missing": cas_missing,
        "summary": summarize_ui_art_registry(updated_registry),
        "entries": [updated_registry[p] for p in touched_paths if p in updated_registry],
    }

@router.delete("/api/ui-art/override")
def api_delete_ui_art_override(
    mod_id: str = Query("vanilla@m2tw"),
    rel_path: str = Query(""),
    clear_all: bool = Query(False),
) -> dict[str, Any]:
    from orchestrator.ui_art_registry import (
        load_ui_art_overrides,
        normalize_ui_rel_path,
        save_ui_art_overrides,
    )

    cfg = _cfg()
    saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
    if clear_all:
        removed = len(saved_overrides)
        save_ui_art_overrides(cfg, {}, mod_id=mod_id)
        return {"ok": True, "mod_id": mod_id, "removed": removed}

    if not rel_path.strip():
        raise HTTPException(status_code=400, detail="rel_path is required unless clear_all=true")
    norm = normalize_ui_rel_path(rel_path)
    by_low = {k.lower(): k for k in saved_overrides}
    key = by_low.get(norm.lower())
    if key is None:
        raise HTTPException(status_code=404, detail=f"Override not found for {norm}")
    saved_overrides.pop(key)
    save_ui_art_overrides(cfg, saved_overrides, mod_id=mod_id)
    return {"ok": True, "mod_id": mod_id, "removed": 1, "rel_path": key}

@router.get("/api/ui-art/preview/{sha256}.png")
def api_ui_art_preview_png(sha256: str) -> Response:
    from orchestrator.ui_art_registry import is_valid_sha256

    cfg = _cfg()
    if not is_valid_sha256(sha256):
        raise HTTPException(status_code=400, detail="Invalid sha256")
    p = object_path(cfg.media_objects_dir, sha256.lower())
    if not p.is_file():
        p = object_path(cfg.data_objects_dir, sha256.lower())
    if not p.is_file():
        raise HTTPException(status_code=404, detail="UI art object not found")
    raw = p.read_bytes()
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return Response(content=raw, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})
    png_bytes = _render_tga_to_png(str(p)) or _render_texture_preview_png(str(p), "orig", "", 0, max_px=1024, keep_alpha=True)
    if not png_bytes:
        raise HTTPException(status_code=422, detail="Could not decode UI art image")
    return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})


@router.get("/api/asset-domains")
def api_list_asset_domains(
    mod_id: str = Query("vanilla@m2tw"),
    domain: str = Query(""),
    q: str = Query(""),
    overridden_only: bool = Query(False),
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=500),
) -> dict[str, Any]:
    from orchestrator.asset_domain_registry import (
        apply_domain_overrides,
        build_domain_registry_from_index,
        load_domain_overrides,
        summarize_domain_registry,
    )

    cfg = _cfg()
    try:
        registry = build_domain_registry_from_index(cfg, mod_id=mod_id)
    except FileNotFoundError:
        registry = {}
    saved = load_domain_overrides(cfg, mod_id=mod_id)
    if saved:
        registry = apply_domain_overrides(registry, saved)

    dom_low = domain.strip().lower()
    q_low = q.strip().lower()
    filtered: list[dict[str, Any]] = []
    for entry in registry.values():
        if dom_low and str(entry.get("domain") or "").lower() != dom_low:
            continue
        if overridden_only and not entry.get("overridden"):
            continue
        if q_low and q_low not in str(entry.get("rel_path") or "").lower() and q_low not in str(entry.get("effective_sha256") or "").lower():
            continue
        filtered.append(entry)

    total = len(filtered)
    page_items = filtered[offset : offset + limit]
    return {
        "ok": True,
        "mod_id": mod_id,
        "total": total,
        "offset": offset,
        "limit": limit,
        "items": page_items,
        "summary": summarize_domain_registry(registry),
    }

@router.post("/api/asset-domains/override")
def api_override_asset_domain(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.asset_domain_registry import (
        apply_domain_overrides,
        build_domain_registry_from_index,
        is_valid_sha256,
        load_domain_overrides,
        normalize_domain_rel_path,
        save_domain_overrides,
        summarize_domain_registry,
    )

    cfg = _cfg()
    mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip() or "vanilla@m2tw"
    rel_path = normalize_domain_rel_path(str(payload.get("rel_path") or ""))
    rep_sha = str(payload.get("replacement_sha256") or "").strip().lower()
    if not rel_path or not is_valid_sha256(rep_sha):
        raise HTTPException(status_code=400, detail="Valid rel_path and 64-char replacement_sha256 are required")
    if bool(payload.get("verify_cas", False)):
        if not object_path(cfg.media_objects_dir, rep_sha).is_file() and not object_path(cfg.data_objects_dir, rep_sha).is_file():
            raise HTTPException(status_code=404, detail="replacement_sha256 not found in CAS")

    try:
        registry = build_domain_registry_from_index(cfg, mod_id=mod_id)
    except FileNotFoundError:
        registry = {}
    saved = load_domain_overrides(cfg, mod_id=mod_id)
    if saved:
        registry = apply_domain_overrides(registry, saved)
    item = {
        "rel_path": rel_path,
        "replacement_sha256": rep_sha,
        "replacement_vault": str(payload.get("replacement_vault") or "media"),
        "notes": str(payload.get("notes") or ""),
    }
    updated = apply_domain_overrides(registry, [item])
    saved[rel_path] = item
    out_path = save_domain_overrides(cfg, saved, mod_id=mod_id)
    return {
        "ok": True,
        "mod_id": mod_id,
        "rel_path": rel_path,
        "replacement_sha256": rep_sha,
        "overrides_path": str(out_path),
        "summary": summarize_domain_registry(updated),
    }

@router.delete("/api/asset-domains/override")
def api_delete_asset_domain_override(
    mod_id: str = Query("vanilla@m2tw"),
    rel_path: str = Query(""),
    clear_all: bool = Query(False),
) -> dict[str, Any]:
    from orchestrator.asset_domain_registry import (
        load_domain_overrides,
        normalize_domain_rel_path,
        save_domain_overrides,
    )

    cfg = _cfg()
    saved = load_domain_overrides(cfg, mod_id=mod_id)
    if clear_all:
        n = len(saved)
        save_domain_overrides(cfg, {}, mod_id=mod_id)
        return {"ok": True, "mod_id": mod_id, "removed": n}
    norm = normalize_domain_rel_path(rel_path)
    by_low = {k.lower(): k for k in saved.keys()}
    key = by_low.get(norm.lower())
    if key is None:
        raise HTTPException(status_code=404, detail=f"Override not found for {norm}")
    saved.pop(key)
    save_domain_overrides(cfg, saved, mod_id=mod_id)
    return {"ok": True, "mod_id": mod_id, "removed": 1, "rel_path": key}

@router.post("/api/texture/flood-recolor")
def api_texture_flood_recolor(payload: dict[str, Any]) -> dict[str, Any]:
    import base64
    import hashlib
    from m2tw_atlas.reskin import flood_recolor_texture_bytes
    from orchestrator.ui_art_registry import is_valid_sha256

    cfg = _cfg()
    src_sha = str(payload.get("source_sha256") or "").strip().lower()
    if not is_valid_sha256(src_sha):
        raise HTTPException(status_code=400, detail="Valid source_sha256 is required")
    p = object_path(cfg.media_objects_dir, src_sha)
    if not p.is_file():
        p = object_path(cfg.data_objects_dir, src_sha)
    if not p.is_file():
        raise HTTPException(status_code=404, detail="Source texture not found in CAS")

    try:
        res = flood_recolor_texture_bytes(
            p.read_bytes(),
            seed_x=int(payload.get("seed_x") or 0),
            seed_y=int(payload.get("seed_y") or 0),
            target_color=str(payload.get("target_color") or "#b92222"),
            tolerance=int(payload.get("tolerance") if payload.get("tolerance") is not None else 28),
            contiguous=bool(payload.get("contiguous", True)),
            preserve_shading=bool(payload.get("preserve_shading", True)),
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    tex_bytes = res["texture_bytes"]
    new_sha = hashlib.sha256(tex_bytes).hexdigest()
    if resolve_app_mode() != "demo":
        try:
            dst = object_path(cfg.media_objects_dir, new_sha)
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.is_file():
                dst.write_bytes(tex_bytes)
        except OSError:
            pass

    return {
        "ok": True,
        "source_sha256": src_sha,
        "texture_sha256": new_sha,
        "width": res["width"],
        "height": res["height"],
        "pixels_changed": res["pixels_changed"],
        "preview_png_b64": base64.b64encode(res["png_bytes"]).decode("ascii"),
    }

@router.post("/api/texture/stamp-emblem")
def api_texture_stamp_emblem(payload: dict[str, Any]) -> dict[str, Any]:
    import base64
    import hashlib
    from m2tw_atlas.reskin import stamp_emblem_on_texture_bytes
    from orchestrator.ui_art_registry import is_valid_sha256

    cfg = _cfg()
    src_sha = str(payload.get("source_sha256") or "").strip().lower()
    if not is_valid_sha256(src_sha):
        raise HTTPException(status_code=400, detail="Valid source_sha256 is required")
    p = object_path(cfg.media_objects_dir, src_sha)
    if not p.is_file():
        p = object_path(cfg.data_objects_dir, src_sha)
    if not p.is_file():
        raise HTTPException(status_code=404, detail="Source texture not found in CAS")

    emb_b64 = str(payload.get("emblem_b64") or "").strip()
    if not emb_b64:
        raise HTTPException(status_code=400, detail="emblem_b64 is required")
    if "," in emb_b64 and emb_b64.startswith("data:"):
        emb_b64 = emb_b64.split(",", 1)[1]
    try:
        emb_bytes = base64.b64decode(emb_b64, validate=False)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid emblem_b64: {exc}")

    try:
        res = stamp_emblem_on_texture_bytes(
            p.read_bytes(),
            emb_bytes,
            x=int(payload.get("x") or 0),
            y=int(payload.get("y") or 0),
            width=int(payload.get("width") or 0),
            height=int(payload.get("height") or 0),
            opacity=float(payload.get("opacity") if payload.get("opacity") is not None else 0.95),
            blend_shading=bool(payload.get("blend_shading", True)),
            rotate_deg=float(payload.get("rotate_deg") or 0.0),
            flip_x=bool(payload.get("flip_x", False)),
            flip_y=bool(payload.get("flip_y", False)),
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    tex_bytes = res["texture_bytes"]
    new_sha = hashlib.sha256(tex_bytes).hexdigest()
    if resolve_app_mode() != "demo":
        try:
            dst = object_path(cfg.media_objects_dir, new_sha)
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.is_file():
                dst.write_bytes(tex_bytes)
        except OSError:
            pass

    return {
        "ok": True,
        "source_sha256": src_sha,
        "texture_sha256": new_sha,
        "width": res["width"],
        "height": res["height"],
        "emblem_box": res["emblem_box"],
        "preview_png_b64": base64.b64encode(res["png_bytes"]).decode("ascii"),
    }

@router.get("/api/ui-art/spec/{sha256}")
def api_ui_art_spec(sha256: str) -> dict[str, Any]:
    from PIL import Image
    from orchestrator.ui_art_registry import is_valid_sha256

    cfg = _cfg()
    if not is_valid_sha256(sha256):
        raise HTTPException(status_code=400, detail="Invalid sha256")
    p = object_path(cfg.media_objects_dir, sha256.lower())
    if not p.is_file():
        p = object_path(cfg.data_objects_dir, sha256.lower())
    if not p.is_file():
        raise HTTPException(status_code=404, detail="UI art object not found")
    with Image.open(p) as im:
        return {
            "ok": True,
            "sha256": sha256.lower(),
            "width": int(im.width),
            "height": int(im.height),
            "format": str(im.format or "TGA"),
            "mode": str(im.mode),
        }

@router.post("/api/ui-art/crop-override")
def api_crop_override_ui_art(payload: dict[str, Any]) -> dict[str, Any]:
    import base64
    import hashlib
    import io
    from PIL import Image
    from orchestrator.ui_art_registry import (
        apply_ui_art_overrides,
        build_ui_art_registry_from_index,
        classify_ui_art_category,
        load_ui_art_overrides,
        normalize_ui_rel_path,
        save_ui_art_overrides,
        summarize_ui_art_registry,
    )

    cfg = _cfg()
    mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip() or "vanilla@m2tw"
    rel_path = normalize_ui_rel_path(str(payload.get("rel_path") or ""))
    if not rel_path:
        raise HTTPException(status_code=400, detail="rel_path is required")
    raw_b64 = str(payload.get("image_b64") or "").strip()
    if not raw_b64:
        raise HTTPException(status_code=400, detail="image_b64 is required")
    if "," in raw_b64 and raw_b64.startswith("data:"):
        raw_b64 = raw_b64.split(",", 1)[1]
    try:
        src_bytes = base64.b64decode(raw_b64, validate=False)
        src_im = Image.open(io.BytesIO(src_bytes)).convert("RGBA")
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Invalid image data: {exc}")

    try:
        registry = build_ui_art_registry_from_index(cfg, mod_id=mod_id)
    except FileNotFoundError:
        registry = {}
    saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
    if saved_overrides:
        registry = apply_ui_art_overrides(registry, saved_overrides)
    existing = registry.get(rel_path)

    target_w = int(payload.get("target_width") or 0)
    target_h = int(payload.get("target_height") or 0)
    if (target_w <= 0 or target_h <= 0) and existing and existing.get("source_sha256"):
        sp = object_path(cfg.media_objects_dir, str(existing.get("source_sha256")))
        if not sp.is_file():
            sp = object_path(cfg.data_objects_dir, existing.source_sha256)
        if sp.is_file():
            try:
                with Image.open(sp) as sim:
                    target_w, target_h = int(sim.width), int(sim.height)
            except Exception:
                pass
    if target_w <= 0 or target_h <= 0:
        low = rel_path.lower()
        if "loading_logo" in low:
            target_w, target_h = 256, 256
        elif "loading_screen" in low:
            target_w, target_h = 1024, 768
        else:
            target_w, target_h = src_im.width, src_im.height

    crop = payload.get("crop")
    if isinstance(crop, dict) and float(crop.get("w") or 0) > 0 and float(crop.get("h") or 0) > 0:
        cx = max(0, int(round(float(crop.get("x") or 0))))
        cy = max(0, int(round(float(crop.get("y") or 0))))
        cw = max(1, int(round(float(crop.get("w")))))
        ch = max(1, int(round(float(crop.get("h")))))
        cx2 = min(src_im.width, cx + cw)
        cy2 = min(src_im.height, cy + ch)
        if cx2 > cx and cy2 > cy:
            src_im = src_im.crop((cx, cy, cx2, cy2))
    else:
        # Center-crop to match target aspect ratio
        target_ratio = target_w / max(1, target_h)
        src_ratio = src_im.width / max(1, src_im.height)
        if src_ratio > target_ratio * 1.01:
            new_w = max(1, int(round(src_im.height * target_ratio)))
            x0 = max(0, (src_im.width - new_w) // 2)
            src_im = src_im.crop((x0, 0, x0 + new_w, src_im.height))
        elif src_ratio < target_ratio * 0.99:
            new_h = max(1, int(round(src_im.width / target_ratio)))
            y0 = max(0, (src_im.height - new_h) // 2)
            src_im = src_im.crop((0, y0, src_im.width, y0 + new_h))

    out_im = src_im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    out_buf = io.BytesIO()
    out_fmt = "PNG" if rel_path.lower().endswith(".png") else "TGA"
    if out_fmt == "PNG":
        out_im.save(out_buf, format="PNG")
    else:
        out_im.save(out_buf, format="TGA", compression=None)
    out_bytes = out_buf.getvalue()
    rep_sha = hashlib.sha256(out_bytes).hexdigest()

    obj_dst = object_path(cfg.media_objects_dir, rep_sha)
    obj_dst.parent.mkdir(parents=True, exist_ok=True)
    if not obj_dst.is_file():
        obj_dst.write_bytes(out_bytes)

    category = str(payload.get("category") or (existing.get("category") if existing else "") or classify_ui_art_category(rel_path) or "ui_icon")
    source_sha = str(payload.get("source_sha256") or (existing.get("source_sha256") if existing else "") or "").strip().lower()
    new_item = {
        "rel_path": rel_path,
        "replacement_sha256": rep_sha,
        "source_sha256": source_sha,
        "category": category,
        "replacement_vault": "media",
        "notes": str(payload.get("notes") or f"Cropped & converted ({target_w}x{target_h} {out_fmt})"),
    }
    updated_registry = apply_ui_art_overrides(registry, [new_item])
    new_overrides: dict[str, dict[str, Any]] = dict(saved_overrides)
    new_overrides[rel_path] = new_item
    overrides_path = save_ui_art_overrides(cfg, new_overrides, mod_id=mod_id)
    return {
        "ok": True,
        "mod_id": mod_id,
        "rel_path": rel_path,
        "replacement_sha256": rep_sha,
        "width": target_w,
        "height": target_h,
        "format": out_fmt,
        "overrides_path": str(overrides_path),
        "summary": summarize_ui_art_registry(updated_registry),
    }

