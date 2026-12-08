"""Atomic FastAPI router for UI Art registry, overrides and crop."""
from __future__ import annotations

import io
import logging
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import Response

from m2tw_core.cas import object_path
from m2tw_studio.composer_service import render_texture_preview_png as _render_texture_preview_png, render_tga_to_png as _render_tga_to_png
from shells.web.deps import get_cfg as _cfg

logger = logging.getLogger(__name__)

router = APIRouter(tags=["ui-art"])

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

