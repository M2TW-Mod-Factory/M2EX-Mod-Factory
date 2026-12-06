"""FastAPI router for Project Semantic Diff & One-Click Cook Pipeline."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from pydantic import BaseModel

from m2tw_core.config import FactoryConfig
from orchestrator.cook_pipeline import (
    compute_project_semantic_diff,
    run_one_click_cook,
)

router = APIRouter(prefix="/api/projects", tags=["cook"])


class CookProjectReq(BaseModel):
    profile: str = "dev"


def _get_cfg(request: Request) -> FactoryConfig:
    cfg_path = getattr(request.app.state, "config_path", None) or os.environ.get("M2EX_CONFIG") or None
    return FactoryConfig.load(cfg_path)


def _is_demo_mode() -> bool:
    raw = (os.environ.get("M2EX_APP_MODE") or "").strip().lower()
    return raw in {"demo", "showcase"} or os.environ.get("M2EX_SHOWCASE_READONLY") == "1"


def _resolve_project_dir(cfg: FactoryConfig, project_name: str) -> Path:
    if not project_name or "/" in project_name or "\\" in project_name or project_name in {".", ".."}:
        raise HTTPException(status_code=400, detail="Invalid project name")
    base = cfg.projects_dir.resolve()
    pdir = (base / project_name).resolve()
    if pdir.parent != base or not pdir.is_dir():
        raise HTTPException(status_code=404, detail=f"Project not found: {project_name}")
    return pdir


@router.get("/{project_name}/semantic-diff")
def api_project_semantic_diff(
    request: Request,
    project_name: str,
    profile: str | None = Query(None),
) -> dict[str, Any]:
    cfg = _get_cfg(request)
    pdir = _resolve_project_dir(cfg, project_name)
    try:
        return compute_project_semantic_diff(pdir, cfg, profile_name=profile)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/{project_name}/cook")
def api_project_one_click_cook(
    request: Request,
    project_name: str,
    req: CookProjectReq | None = None,
) -> dict[str, Any]:
    if _is_demo_mode():
        raise HTTPException(
            status_code=403,
            detail=(
                "Demo 模式僅供 Showcase 展示；要實際建置或測試請 git clone 到本機進行。"
                " (Showcase Demo is read-only; please git clone locally to test.)"
            ),
        )
    cfg = _get_cfg(request)
    pdir = _resolve_project_dir(cfg, project_name)
    profile_name = (req.profile if req else None) or "dev"
    try:
        return run_one_click_cook(pdir, profile_name, cfg)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
