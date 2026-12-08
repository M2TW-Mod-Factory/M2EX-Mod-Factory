"""Atomic FastAPI router for In-Game Acceptance Test Plan & system.log.txt Trace."""

from __future__ import annotations

import re
from typing import Any

from fastapi import APIRouter, HTTPException, Request

from m2tw_core.config import FactoryConfig

router = APIRouter(prefix="/api/acceptance", tags=["acceptance"])


def _cfg(request: Request) -> FactoryConfig:
    getter = getattr(request.app.state, "get_cfg", None)
    if callable(getter):
        return getter()
    from shells.web.api import FactoryConfig as _FC
    return _FC.load(getattr(request.app.state, "config_path", None))


def _safe_mod_id(raw: Any) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", str(raw or "")).strip("_")


@router.post("/test-plan")
def api_acceptance_test_plan(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    """Generate a mod-specific in-game acceptance test plan from spec or project_db."""
    from orchestrator.acceptance_trace import generate_acceptance_test_plan
    from orchestrator.project_db import export_full_spec_json

    spec = payload.get("spec")
    if not isinstance(spec, dict):
        mod_id = _safe_mod_id(payload.get("mod_id"))
        db_file = _cfg(request).projects_dir / mod_id / "project.db"
        spec = export_full_spec_json(db_file) if (mod_id and db_file.is_file()) else payload
    return generate_acceptance_test_plan(spec)


@router.post("/trace-log")
def api_acceptance_trace_log(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    """Trace and verify a submitted system.log.txt against the mod's acceptance plan."""
    from orchestrator.acceptance_trace import analyze_system_log
    from orchestrator.project_db import export_full_spec_json

    log_text = str(payload.get("log_text") or "")
    if not log_text.strip():
        raise HTTPException(status_code=400, detail="log_text is required")
    spec = payload.get("spec")
    if not isinstance(spec, dict):
        mod_id = _safe_mod_id(payload.get("mod_id"))
        db_file = _cfg(request).projects_dir / mod_id / "project.db"
        if mod_id and db_file.is_file():
            spec = export_full_spec_json(db_file)
    return analyze_system_log(log_text, spec)
