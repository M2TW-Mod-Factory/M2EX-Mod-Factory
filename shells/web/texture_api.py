"""Atomic FastAPI router for texture flood-recolor and emblem stamping."""
from __future__ import annotations

import logging
from typing import Any

from fastapi import APIRouter, HTTPException

from m2tw_core.cas import object_path
from shells.web.deps import get_cfg as _cfg, resolve_app_mode

logger = logging.getLogger(__name__)

router = APIRouter(tags=["texture"])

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

