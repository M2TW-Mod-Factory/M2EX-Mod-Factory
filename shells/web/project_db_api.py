"""Atomic FastAPI router strictly for Per-Project SQLite DB, BOM Manifest, and Mind-Map State."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import Response

from m2tw_core.config import FactoryConfig

router = APIRouter(prefix="/api/project-db", tags=["project-db"])


def _cfg(request: Request) -> FactoryConfig:
    getter = getattr(request.app.state, "get_cfg", None)
    if callable(getter):
        return getter()
    from shells.web.api import FactoryConfig as _FC
    return _FC.load(getattr(request.app.state, "config_path", None))


def _safe_mod_id(raw: Any, default: str = "") -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(raw or "")).strip("_")
    return cleaned or default


def _require_project_db(cfg: FactoryConfig, mod_id: str) -> tuple[str, Path]:
    safe = _safe_mod_id(mod_id)
    db_file = cfg.projects_dir / safe / "project.db"
    if not safe or not db_file.is_file():
        raise HTTPException(status_code=404, detail=f"project.db not found for {safe or mod_id}")
    return safe, db_file


@router.post("/init")
def api_project_db_init(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.project_db import init_project_db

    cfg = _cfg(request)
    mod_id = _safe_mod_id(payload.get("mod_id"), default="custom_project")
    base_mod_id = str(payload.get("base_mod_id") or "vanilla@m2tw").strip()
    db_file = cfg.projects_dir / mod_id / "project.db"
    return init_project_db(cfg, db_file, mod_id=mod_id, base_mod_id=base_mod_id)


@router.get("/list")
def api_project_db_list(request: Request) -> dict[str, Any]:
    cfg = _cfg(request)
    items: list[dict[str, Any]] = []
    if cfg.projects_dir.is_dir():
        for p in sorted(cfg.projects_dir.iterdir()):
            db_f = p / "project.db"
            if p.is_dir() and db_f.is_file():
                items.append({"mod_id": p.name, "db_path": str(db_f)})
    return {"ok": True, "projects": items}


@router.post("/diff")
def api_project_db_diff(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.project_db import diff_fragment_against_db

    cfg = _cfg(request)
    fragment = payload.get("fragment")
    if not isinstance(fragment, dict):
        raise HTTPException(status_code=400, detail="fragment must be a JSON object")
    _, db_file = _require_project_db(cfg, str(payload.get("mod_id") or "custom_project"))
    return diff_fragment_against_db(db_file, fragment)


@router.post("/merge")
def api_project_db_merge(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.project_db import init_project_db, merge_fragment_into_db

    cfg = _cfg(request)
    mod_id = _safe_mod_id(payload.get("mod_id"), default="custom_project")
    fragment = payload.get("fragment")
    if not isinstance(fragment, dict):
        raise HTTPException(status_code=400, detail="fragment must be a JSON object")
    source_name = str(payload.get("source_name") or "manual_import.json").strip() or "manual_import.json"
    db_file = cfg.projects_dir / mod_id / "project.db"
    if not db_file.is_file():
        init_project_db(cfg, db_file, mod_id=mod_id, base_mod_id=str(fragment.get("base_mod_id") or "vanilla@m2tw"))
    return merge_fragment_into_db(db_file, fragment, source_name=source_name)


@router.get("/changelog")
def api_project_db_changelog(request: Request, mod_id: str, limit: int = 50) -> dict[str, Any]:
    from orchestrator.project_db import get_project_changelog

    safe, db_file = _require_project_db(_cfg(request), mod_id)
    return {"ok": True, "mod_id": safe, "entries": get_project_changelog(db_file, limit=limit)}


@router.get("/bom")
def api_project_db_bom(request: Request, mod_id: str) -> dict[str, Any]:
    from orchestrator.project_db import get_bom_manifest

    safe, db_file = _require_project_db(_cfg(request), mod_id)
    return {"ok": True, "mod_id": safe, "bom": get_bom_manifest(db_file)}


@router.get("/tree")
def api_project_db_get_tree(request: Request, mod_id: str) -> dict[str, Any]:
    from orchestrator.project_db import load_tree_state

    _, db_file = _require_project_db(_cfg(request), mod_id)
    return load_tree_state(db_file)


@router.post("/tree")
def api_project_db_save_tree(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.project_db import save_tree_state

    tree_state = payload.get("tree_state")
    if not isinstance(tree_state, dict):
        raise HTTPException(status_code=400, detail="mod_id and tree_state dict are required")
    _, db_file = _require_project_db(_cfg(request), str(payload.get("mod_id") or ""))
    return save_tree_state(db_file, tree_state)


@router.get("/export")
def api_project_db_export(request: Request, mod_id: str, section: str = "") -> dict[str, Any]:
    from orchestrator.project_db import export_full_spec_json, export_section_json

    _, db_file = _require_project_db(_cfg(request), mod_id)
    if section:
        return {"ok": True, "section": section, "data": export_section_json(db_file, section)}
    return {"ok": True, "spec": export_full_spec_json(db_file)}


@router.post("/check-assets")
def api_project_db_check_assets(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.project_db import audit_missing_sha256

    cfg = _cfg(request)
    if isinstance(payload.get("spec"), dict):
        return audit_missing_sha256(cfg, payload["spec"])
    _, db_file = _require_project_db(cfg, str(payload.get("mod_id") or ""))
    return audit_missing_sha256(cfg, db_file)


@router.post("/compile-zip")
def api_project_db_compile_zip(request: Request, payload: dict[str, Any]) -> Response:
    from orchestrator.project_db import export_full_spec_json

    _, db_file = _require_project_db(_cfg(request), str(payload.get("mod_id") or ""))
    spec = export_full_spec_json(db_file)
    compiler = getattr(request.app.state, "compile_spec_zip", None)
    if not callable(compiler):
        raise HTTPException(status_code=500, detail="compile_spec_zip handler not registered")
    return compiler(spec)
