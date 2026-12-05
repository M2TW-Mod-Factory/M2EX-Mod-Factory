"""FastAPI router for Shield Emblem UV Fitting & UV Island Overlap Detection."""

from __future__ import annotations

import base64
import gzip
import io
import os
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import Response
from pydantic import BaseModel, Field

from m2tw_atlas.emblem_uv import detect_uv_overlaps, fit_emblem_to_texture
from m2tw_atlas.reskin import decode_texture_bytes
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_mesh.mesh import extract_mesh_geometry_bytes

router = APIRouter(prefix="/api/emblem", tags=["emblem"])


class UvCheckReq(BaseModel):
    mesh_sha256: str | None = None
    geom: dict[str, Any] | None = None
    target_group: str = "shield0"


class EmblemFitReq(BaseModel):
    base_tex_sha256: str | None = None
    base_tex_b64: str | None = None
    emblem_png_b64: str
    uv_box: list[float] = Field(default_factory=lambda: [0.05, 0.05, 0.30, 0.30], min_length=4, max_length=4)
    opacity: float = Field(default=1.0, ge=0.0, le=1.0)
    return_format: str = "json"


def _get_cfg(request: Request) -> FactoryConfig:
    cfg_path = getattr(request.app.state, "config_path", None) or os.environ.get("M2EX_CONFIG") or None
    return FactoryConfig.load(cfg_path)


def _read_cas_bytes(cfg: FactoryConfig, sha256: str) -> bytes:
    sha_clean = sha256.strip().lower()
    if len(sha_clean) != 64:
        raise HTTPException(status_code=400, detail="Invalid sha256")
    for root in (cfg.media_objects_dir, cfg.data_objects_dir):
        p = object_path(root, sha_clean)
        if p.is_file():
            return p.read_bytes()
        gz = p.with_suffix(".gz")
        if gz.is_file():
            return gzip.decompress(gz.read_bytes())
    raise HTTPException(status_code=404, detail=f"CAS object not found: {sha_clean}")


def _decode_b64(data: str, label: str) -> bytes:
    try:
        raw = data.split(",", 1)[1] if "," in data and data.startswith("data:") else data
        return base64.b64decode(raw, validate=True)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid base64 for {label}") from exc


@router.get("/uv-check")
def api_uv_check_get(
    request: Request,
    mesh_sha256: str = Query(...),
    target_group: str = Query("shield0"),
) -> dict[str, Any]:
    raw = _read_cas_bytes(_get_cfg(request), mesh_sha256)
    geom = extract_mesh_geometry_bytes(raw)
    return detect_uv_overlaps(geom, target_group=target_group)


@router.post("/uv-check")
def api_uv_check_post(request: Request, req: UvCheckReq) -> dict[str, Any]:
    if req.geom is not None:
        geom = req.geom
    elif req.mesh_sha256:
        raw = _read_cas_bytes(_get_cfg(request), req.mesh_sha256)
        geom = extract_mesh_geometry_bytes(raw)
    else:
        raise HTTPException(status_code=400, detail="Provide either 'mesh_sha256' or 'geom'")
    return detect_uv_overlaps(geom, target_group=req.target_group)


@router.post("/fit")
def api_fit_emblem(request: Request, req: EmblemFitReq) -> Any:
    if req.base_tex_b64:
        base_tex_bytes = _decode_b64(req.base_tex_b64, "base_tex_b64")
    elif req.base_tex_sha256:
        base_tex_bytes = _read_cas_bytes(_get_cfg(request), req.base_tex_sha256)
    else:
        raise HTTPException(status_code=400, detail="Provide either 'base_tex_sha256' or 'base_tex_b64'")

    emblem_png_bytes = _decode_b64(req.emblem_png_b64, "emblem_png_b64")
    uv_box = (float(req.uv_box[0]), float(req.uv_box[1]), float(req.uv_box[2]), float(req.uv_box[3]))

    try:
        out_tex_bytes = fit_emblem_to_texture(
            base_tex_bytes,
            emblem_png_bytes,
            uv_box=uv_box,
            opacity=req.opacity,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    if req.return_format.lower() == "texture":
        return Response(content=out_tex_bytes, media_type="application/octet-stream")

    out_img, hdr = decode_texture_bytes(out_tex_bytes)
    png_buf = io.BytesIO()
    out_img.save(png_buf, format="PNG")
    dds_idx = out_tex_bytes.find(b"DDS ")
    has_dxt5 = dds_idx != -1 and out_tex_bytes[dds_idx + 84 : dds_idx + 88] == b"DXT5"

    return {
        "ok": True,
        "bytes": len(out_tex_bytes),
        "width": out_img.width,
        "height": out_img.height,
        "has_m2_header": bool(hdr and len(hdr) == 48),
        "has_dxt5": has_dxt5,
        "uv_box": list(uv_box),
        "texture_b64": base64.b64encode(out_tex_bytes).decode("ascii"),
        "preview_png_b64": base64.b64encode(png_buf.getvalue()).decode("ascii"),
    }
