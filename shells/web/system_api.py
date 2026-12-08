"""Atomic FastAPI router for System Runtime, Updates, Diagnostics, Config, Fonts, and Logs."""

from __future__ import annotations

import json
from typing import Any

from fastapi import APIRouter, Query, Request
from pydantic import BaseModel

from m2tw_core.config import FactoryConfig
from m2tw_core.doctor import run_doctor
from m2tw_core.fonts import list_fonts_status, setup_fonts

router = APIRouter(tags=["system"])


class ConfigUpdateReq(BaseModel):
    paths: dict[str, str] = {}
    defaults: dict[str, int] = {}


def _cfg(request: Request) -> FactoryConfig:
    getter = getattr(request.app.state, "get_cfg", None)
    if callable(getter):
        return getter()
    from shells.web.api import FactoryConfig as _FC
    return _FC.load(getattr(request.app.state, "config_path", None))


def _load_catalog(cfg: FactoryConfig) -> dict[str, Any]:
    p = cfg.catalog_dir / "units_catalog.json"
    if not p.is_file():
        return {"units": {}}
    return json.loads(p.read_text(encoding="utf-8"))


@router.get("/api/system/runtime-and-updates")
def api_system_runtime_and_updates(request: Request) -> dict[str, Any]:
    """Detect Docker vs raw repo runtime and check GitHub for asset vs core code updates."""
    from orchestrator.updater import check_github_updates

    return check_github_updates(_cfg(request).factory_root)


@router.post("/api/system/apply-update")
def api_system_apply_update(request: Request) -> dict[str, Any]:
    """Apply safe online update (blocks core-code updates inside Docker with rebuild prompt)."""
    from orchestrator.updater import apply_hot_update

    return apply_hot_update(_cfg(request).factory_root)


@router.get("/api/doctor")
def api_doctor(request: Request, fix: bool = Query(False)) -> dict[str, Any]:
    return run_doctor(_cfg(request), fix=fix).to_dict()


@router.get("/api/status")
def api_status(request: Request) -> dict[str, Any]:
    cfg = _cfg(request)
    indexes = []
    if cfg.indexes_dir.is_dir():
        for p in sorted(cfg.indexes_dir.glob("*.json")):
            try:
                raw = json.loads(p.read_text(encoding="utf-8"))
                indexes.append({
                    "mod_id": raw.get("mod_id", p.stem),
                    "mod_name": raw.get("mod_name", p.stem),
                    "version": raw.get("version", ""),
                    "tier": raw.get("tier", "mod"),
                    "index_only": raw.get("index_only", False),
                    "parent_mod_id": raw.get("parent_mod_id"),
                    "stats": raw.get("stats", {}),
                })
            except Exception:
                continue

    cat = _load_catalog(cfg)
    units = cat.get("units", {})
    grade_counts = {"A": 0, "B": 0, "C": 0}
    mesh_counts = {"S": 0, "A": 0, "B": 0, "C": 0}
    skin_counts = {"A": 0, "B": 0, "C": 0}
    reskin_candidates = 0
    sources: set[str] = set()
    for u in units.values():
        g = u.get("quality_grade", "C")
        grade_counts[g] = grade_counts.get(g, 0) + 1
        mg = u.get("mesh_grade", "C")
        mesh_counts[mg] = mesh_counts.get(mg, 0) + 1
        sg = u.get("skin_grade", g)
        skin_counts[sg] = skin_counts.get(sg, 0) + 1
        if u.get("reskin_candidate"):
            reskin_candidates += 1
        sources.add(u.get("source_mod", ""))

    projects = []
    if cfg.projects_dir.is_dir():
        for pdir in sorted(cfg.projects_dir.iterdir()):
            if pdir.is_dir() and (pdir / "project.json").is_file():
                meta = json.loads((pdir / "project.json").read_text(encoding="utf-8"))
                profs = [x.stem for x in (pdir / "profiles").glob("*.json")] if (pdir / "profiles").is_dir() else []
                projects.append({
                    "name": pdir.name,
                    "path": str(pdir),
                    "default_base": meta.get("default_base", ""),
                    "created_at": meta.get("created_at", ""),
                    "profiles": profs,
                    "i18n": meta.get("i18n", {"ui_lang": "zh-TW", "title_mode": "native"}),
                })

    return {
        "version": "0.6.0",
        "config": cfg.to_dict(),
        "indexes": indexes,
        "catalog_stats": {
            "total_units": len(units),
            "grades": grade_counts,
            "mesh_grades": mesh_counts,
            "skin_grades": skin_counts,
            "reskin_candidates": reskin_candidates,
            "sources": sorted(s for s in sources if s),
        },
        "fonts": list_fonts_status(cfg),
        "projects": projects,
    }


@router.put("/api/config")
def api_update_config(request: Request, req: ConfigUpdateReq) -> dict[str, Any]:
    cfg = _cfg(request)
    data = cfg.to_dict()
    data.pop("config_source", None)
    for k, v in req.paths.items():
        if k != "factory_root" and k in data["paths"]:
            data["paths"][k] = v
    if req.defaults:
        for k, v in req.defaults.items():
            if k in data["defaults"]:
                data["defaults"][k] = int(v)
    data["paths"].pop("factory_root", None)
    out_path = cfg.factory_root / "factory.config.local.json"
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"ok": True, "saved": str(out_path)}


@router.post("/api/fonts/setup")
def api_setup_fonts(request: Request, force: bool = Query(False)) -> dict[str, Any]:
    return setup_fonts(_cfg(request), force=force)


@router.get("/api/logs/tail")
def api_logs_tail(request: Request, lines: int = Query(80, ge=10, le=500)) -> dict[str, Any]:
    cfg = _cfg(request)
    if not cfg.game_root:
        return {"path": None, "lines": []}
    log_path = cfg.game_root / "system.log.txt"
    if not log_path.is_file():
        return {"path": str(log_path), "lines": []}
    all_lines = log_path.read_text(encoding="latin-1", errors="ignore").splitlines()
    return {"path": str(log_path), "lines": all_lines[-lines:]}
