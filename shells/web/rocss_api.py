"""Web API router exposing integrated ROCSS Toolkit, Belotool & CUE audit/repair tools."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from m2tw_linter.rocss_audit import (
    audit_mod_with_rocss,
    fix_edu_armory,
    parse_api_d_nut_catalog,
    scan_eop_lua,
)
from m2tw_linter.rocss_toolkit import factionaudit, mapcheck, mod as mod_mod

router = APIRouter(prefix="/api/rocss", tags=["rocss-toolkit"])


class RocssAuditRequest(BaseModel):
    mod_dir: str
    campaign: str = "imperial_campaign"
    run_cue: bool = True


class ArmoryFixRequest(BaseModel):
    mod_dir: str
    dry_run: bool = True


class FactionRepairRequest(BaseModel):
    mod_dir: str
    campaign: str = "imperial_campaign"


@router.post("/audit")
def api_rocss_audit(req: RocssAuditRequest) -> dict[str, Any]:
    root = Path(req.mod_dir).expanduser().resolve()
    if not root.is_dir():
        raise HTTPException(status_code=404, detail=f"Mod directory not found: {root}")
    return audit_mod_with_rocss(root, campaign=req.campaign, run_cue=req.run_cue)


@router.post("/armory-fix")
def api_armory_fix(req: ArmoryFixRequest) -> dict[str, Any]:
    root = Path(req.mod_dir).expanduser().resolve()
    if not root.is_dir():
        raise HTTPException(status_code=404, detail=f"Mod directory not found: {root}")
    return fix_edu_armory(root, dry_run=req.dry_run)


@router.post("/faction-repair-plan")
def api_faction_repair_plan(req: FactionRepairRequest) -> dict[str, Any]:
    root = Path(req.mod_dir).expanduser().resolve()
    if not root.is_dir():
        raise HTTPException(status_code=404, detail=f"Mod directory not found: {root}")
    m = mod_mod.Mod(root)
    return factionaudit.audit(m, campaign=req.campaign)


@router.post("/lua-scan")
def api_lua_scan(req: FactionRepairRequest) -> dict[str, Any]:
    root = Path(req.mod_dir).expanduser().resolve()
    if not root.is_dir():
        raise HTTPException(status_code=404, detail=f"Mod directory not found: {root}")
    return scan_eop_lua(root)


@router.get("/squirrel-api-symbols")
def api_squirrel_symbols() -> dict[str, Any]:
    cat = parse_api_d_nut_catalog()
    return {
        "top_level_count": len(cat["top_level"]),
        "class_count": len(cat["classes"]),
        "method_count": len(cat["all_methods"]),
        "catalog": cat,
    }


@router.post("/map-check")
def api_rocss_map_check(req: RocssAuditRequest) -> dict[str, Any]:
    root = Path(req.mod_dir).expanduser().resolve()
    if not root.is_dir():
        raise HTTPException(status_code=404, detail=f"Mod directory not found: {root}")
    m = mod_mod.Mod(root)
    camp_dir = root / "data" / "world" / "maps" / "campaign" / req.campaign
    if not camp_dir.is_dir():
        raise HTTPException(status_code=404, detail=f"Campaign directory not found: {camp_dir}")
    fn = getattr(mapcheck, "run", None) or getattr(mapcheck, "check", None)
    if callable(fn):
        return {"campaign": req.campaign, "result": fn(m, req.campaign)}
    return {"campaign": req.campaign, "available_helpers": [k for k in dir(mapcheck) if not k.startswith("_")]}
