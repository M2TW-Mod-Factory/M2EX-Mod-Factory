"""FastAPI router for the Building Editor (`🏛 建築工坊`)."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel, Field

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_studio.building_checker import check_city_placements
from m2tw_studio.building_service import (
    analyze_building_cas_navmesh,
    check_settlement_city_placements,
    export_building_json,
    get_building_cas_mesh3d,
    get_building_detail,
    import_building_json,
    list_building_cas_assets,
    list_building_cultures,
    list_buildings,
    validate_building_json,
)
from m2tw_studio.city_assembler import assemble_settlement_city, list_settlement_worlds
from m2tw_studio.city_scene import get_city_scene
from m2tw_studio.composer_service import (
    render_texture_preview_png as _render_texture_preview_png,
    render_tga_to_png as _render_tga_to_png,
)

STATIC_DIR = Path(__file__).resolve().parent / "static"

router = APIRouter(prefix="/api/buildings", tags=["buildings"])


class BuildingJsonReq(BaseModel):
    building_def: dict[str, Any] | None = None
    building: str | None = None
    convert_to: str | None = None
    religion: str | None = None
    levels_order: list[str] | None = None
    levels: dict[str, Any] | None = None
    plugins: list[str] | None = None
    has_plugins: bool | None = None
    convert_cost: Any = None
    downgrade_cost: Any = None
    sidegrade_cost: Any = None
    dismantle_cost: Any = None
    extra: dict[str, Any] = Field(default_factory=dict)

    def to_payload(self) -> dict[str, Any]:
        if self.building_def is not None:
            return {"building_def": self.building_def}
        data = self.model_dump(exclude_none=True, exclude={"extra"})
        data.update(self.extra)
        return data


class CityCheckReq(BaseModel):
    placements: list[dict[str, Any]] = Field(default_factory=list)
    slots: list[dict[str, Any]] | None = None
    float_tolerance: float = 0.25
    sink_tolerance: float = 0.5
    footprint_tolerance: float = 0.05
    overlap_tolerance: float = 0.05
    max_tris_per_building: int = 5000
    max_total_tris: int = 100000


def _get_cfg(request: Request) -> FactoryConfig:
    cfg_path = getattr(request.app.state, "config_path", None) or os.environ.get("M2EX_CONFIG") or None
    return FactoryConfig.load(cfg_path)


def _resolve_cas_object(cfg: FactoryConfig, sha256: str) -> Path:
    sha_clean = sha256.strip().lower()
    if len(sha_clean) != 64:
        raise HTTPException(status_code=400, detail="Invalid sha256")
    p = object_path(cfg.media_objects_dir, sha_clean)
    if p.is_file():
        return p
    gz = p.with_suffix(".gz")
    if gz.is_file():
        return gz
    raise HTTPException(status_code=404, detail="Media object not found")


@router.get("/ui", response_class=HTMLResponse)
def building_editor_ui() -> HTMLResponse:
    html_file = STATIC_DIR / "buildings.html"
    if not html_file.is_file():
        raise HTTPException(status_code=404, detail="buildings.html not found")
    return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})


@router.get("")
def api_list_buildings(
    request: Request,
    q: str = Query(""),
    mod_id: str = Query(""),
    culture: str = Query(""),
    religion: str = Query(""),
    category: str = Query(""),
    has_m2ex: bool = Query(False),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    return list_buildings(
        _get_cfg(request),
        q=q,
        mod_id=mod_id,
        culture=culture,
        religion=religion,
        category=category,
        has_m2ex=has_m2ex,
        limit=limit,
        offset=offset,
    )


@router.get("/cultures")
def api_building_cultures(request: Request) -> dict[str, Any]:
    return {"cultures": list_building_cultures(_get_cfg(request))}


@router.get("/cas")
def api_list_building_cas(
    request: Request,
    q: str = Query(""),
    mod_id: str = Query(""),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    return list_building_cas_assets(_get_cfg(request), q=q, mod_id=mod_id, limit=limit, offset=offset)


@router.get("/cities")
def api_list_settlement_cities(
    request: Request,
    culture: str = Query(""),
    limit: int = Query(100, ge=1, le=300),
) -> dict[str, Any]:
    return {"cities": list_settlement_worlds(_get_cfg(request), culture=culture, limit=limit)}


@router.get("/cities/assemble")
def api_assemble_settlement_city(
    request: Request,
    world_sha: str = Query(...),
    culture: str = Query(""),
) -> dict[str, Any]:
    try:
        return assemble_settlement_city(_get_cfg(request), world_sha, culture=culture, include_geometry=True)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/city-scene")
def api_city_scene(
    request: Request,
    world_sha: str = Query(""),
    world_path: str = Query(""),
    culture: str = Query(""),
    buildings: str = Query(""),
) -> dict[str, Any]:
    b_list = [b.strip() for b in buildings.split(",") if b.strip()] if buildings.strip() else None
    try:
        return get_city_scene(
            _get_cfg(request),
            world_sha=world_sha,
            world_path=world_path,
            culture=culture,
            buildings=b_list,
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/cities/check")
def api_check_settlement_city(
    request: Request,
    world_sha: str = Query(...),
    culture: str = Query(""),
    float_tolerance: float = Query(0.25),
    sink_tolerance: float = Query(0.5),
    footprint_tolerance: float = Query(0.05),
    overlap_tolerance: float = Query(0.05),
    max_tris_per_building: int = Query(5000, ge=1),
    max_total_tris: int = Query(100000, ge=1),
) -> dict[str, Any]:
    try:
        return check_settlement_city_placements(
            _get_cfg(request),
            world_sha,
            culture=culture,
            float_tolerance=float_tolerance,
            sink_tolerance=sink_tolerance,
            footprint_tolerance=footprint_tolerance,
            overlap_tolerance=overlap_tolerance,
            max_tris_per_building=max_tris_per_building,
            max_total_tris=max_total_tris,
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/cities/check")
def api_check_city_placements_post(req: CityCheckReq) -> dict[str, Any]:
    return check_city_placements(
        req.placements,
        req.slots,
        float_tolerance=req.float_tolerance,
        sink_tolerance=req.sink_tolerance,
        footprint_tolerance=req.footprint_tolerance,
        overlap_tolerance=req.overlap_tolerance,
        max_tris_per_building=req.max_tris_per_building,
        max_total_tris=req.max_total_tris,
    )


@router.get("/cas/{sha256}/mesh3d")
def api_building_cas_mesh3d(
    request: Request,
    sha256: str,
    include_symbol: bool = Query(False),
) -> dict[str, Any]:
    try:
        return get_building_cas_mesh3d(_get_cfg(request), sha256, include_symbol=include_symbol)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/cas/{sha256}/navmesh")
def api_building_cas_navmesh(
    request: Request,
    sha256: str,
    include_symbol: bool = Query(False),
    max_slope_deg: float = Query(45.0, ge=1.0, le=89.0),
    min_clearance_m: float = Query(1.8, ge=0.1, le=20.0),
    wall_ny_threshold: float = Query(0.25, ge=0.01, le=0.95),
) -> dict[str, Any]:
    try:
        return analyze_building_cas_navmesh(
            _get_cfg(request),
            sha256,
            include_symbol=include_symbol,
            max_slope_deg=max_slope_deg,
            min_clearance_m=min_clearance_m,
            wall_ny_threshold=wall_ny_threshold,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/icon/{sha256}.png")
def api_building_icon_png(request: Request, sha256: str) -> Response:
    p = _resolve_cas_object(_get_cfg(request), sha256)
    png_bytes = _render_tga_to_png(str(p))
    if not png_bytes:
        png_bytes = _render_texture_preview_png(str(p), "orig", "", 0, max_px=256, keep_alpha=True)
    if not png_bytes:
        raise HTTPException(status_code=422, detail="Could not decode building icon")
    return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})


@router.get("/texture/{sha256}.png")
def api_building_texture_png(
    request: Request,
    sha256: str,
    max_px: int = Query(1024, ge=64, le=2048),
    keep_alpha: bool = Query(True),
) -> Response:
    p = _resolve_cas_object(_get_cfg(request), sha256)
    png_bytes = _render_texture_preview_png(str(p), "orig", "", 0, max_px=max_px, keep_alpha=keep_alpha)
    if not png_bytes:
        png_bytes = _render_tga_to_png(str(p))
    if not png_bytes:
        raise HTTPException(status_code=422, detail="Could not decode building texture")
    return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=3600"})


@router.post("/validate")
def api_validate_building(request: Request, req: BuildingJsonReq) -> dict[str, Any]:
    return validate_building_json(req.to_payload(), cfg=_get_cfg(request))


@router.post("/import")
def api_import_building(request: Request, req: BuildingJsonReq) -> dict[str, Any]:
    try:
        return import_building_json(req.to_payload(), cfg=_get_cfg(request))
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/{building_key}/export")
def api_export_building(
    request: Request,
    building_key: str,
    mod_id: str = Query(""),
) -> dict[str, Any]:
    try:
        return export_building_json(_get_cfg(request), building_key, mod_id=mod_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/{building_key}")
def api_building_detail(
    request: Request,
    building_key: str,
    mod_id: str = Query(""),
) -> dict[str, Any]:
    try:
        return get_building_detail(_get_cfg(request), building_key, mod_id=mod_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
