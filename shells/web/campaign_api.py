"""FastAPI router for Campaign/Faction Editor & One-Click Mod Assembly + Runtime Audit."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel, Field

from m2tw_core.config import FactoryConfig
from m2tw_core.runtime_db import VALID_BLOCK_HISTORY_STATUSES, role_satisfies
from m2tw_studio.campaign_service import (
    apply_campaign_block_merge,
    audit_and_assemble_mod,
    audit_runtime_spec,
    build_mod_spec_from_db,
    compile_snapshot_workspace,
    derive_region_effects,
    diff_campaign_block,
    export_campaign_block,
    get_campaign_overview,
    list_beliefs,
    list_cultures,
    list_factions,
    list_regions,
    list_resources,
    list_strats,
    render_map_regions_png,
    seed_campaign_workspace,
)

STATIC_DIR = Path(__file__).resolve().parent / "static"

router = APIRouter(prefix="/api/campaign", tags=["campaign"])


class RuntimeAuditReq(BaseModel):
    mod_spec: dict[str, Any] = Field(default_factory=dict)
    target_runtime: str = "m2ex"
    m2ex_version: str = "1.5.3.0"


class ModAssembleReq(BaseModel):
    mod_spec: dict[str, Any] = Field(default_factory=dict)
    out_dir: str
    target_runtime: str = "m2ex"
    m2ex_version: str = "1.5.3.0"
    fail_on_error: bool = True


def _get_cfg(request: Request) -> FactoryConfig:
    cfg_path = getattr(request.app.state, "config_path", None) or os.environ.get("M2EX_CONFIG") or None
    return FactoryConfig.load(cfg_path)


def _resolve_app_mode() -> str:
    raw = (os.environ.get("M2EX_APP_MODE") or "").strip().lower()
    if raw in {"single_user", "single"}:
        return "single_user"
    if raw in {"multi_user", "multi", "team"}:
        return "multi_user"
    if raw in {"demo", "showcase"} or os.environ.get("M2EX_SHOWCASE_READONLY") == "1":
        return "demo"
    return "single_user"


def _require_campaign_mutation_access(
    request: Request,
    *,
    min_role: str = "editor",
) -> tuple[str, dict[str, Any] | None]:
    from .auth import get_current_user

    mode = _resolve_app_mode()
    if mode == "demo":
        raise HTTPException(
            status_code=403,
            detail="Demo mode is read-only; campaign block history persistence is disabled.",
        )
    user = get_current_user(request)
    if mode == "multi_user":
        if not user:
            raise HTTPException(status_code=401, detail="Multi-user mode requires login.")
        if not role_satisfies(str(user.get("role") or ""), min_role):
            raise HTTPException(
                status_code=403,
                detail=f"Insufficient permissions: requires '{min_role}' role",
            )
    return mode, user


@router.get("/ui", response_class=HTMLResponse)
def campaign_editor_ui() -> HTMLResponse:
    """Serve the Campaign/Faction Editor & One-Click Mod Assembly UI."""
    html_file = STATIC_DIR / "campaign.html"
    if not html_file.is_file():
        raise HTTPException(status_code=404, detail="campaign.html not found")
    return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})


@router.get("/overview")
def api_campaign_overview(request: Request, mod_id: str = Query("")) -> dict[str, Any]:
    """Return summary counts across faction, culture, belief, region, resource, and strat data."""
    return get_campaign_overview(_get_cfg(request), mod_id=mod_id)


@router.get("/factions")
def api_list_factions(
    request: Request,
    mod_id: str = Query(""),
    q: str = Query(""),
    culture: str = Query(""),
    religion: str = Query(""),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """List indexed faction definitions."""
    return list_factions(
        _get_cfg(request),
        mod_id=mod_id,
        q=q,
        culture=culture,
        religion=religion,
        limit=limit,
        offset=offset,
    )


@router.get("/cultures")
def api_list_cultures(
    request: Request,
    mod_id: str = Query(""),
    q: str = Query(""),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """List indexed culture definitions."""
    return list_cultures(_get_cfg(request), mod_id=mod_id, q=q, limit=limit, offset=offset)


@router.get("/beliefs")
def api_list_beliefs(
    request: Request,
    mod_id: str = Query(""),
    q: str = Query(""),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """List indexed belief/religion definitions."""
    return list_beliefs(_get_cfg(request), mod_id=mod_id, q=q, limit=limit, offset=offset)


@router.get("/regions")
def api_list_regions(
    request: Request,
    mod_id: str = Query(""),
    q: str = Query(""),
    faction: str = Query(""),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """List campaign regions."""
    return list_regions(_get_cfg(request), mod_id=mod_id, q=q, faction=faction, limit=limit, offset=offset)


@router.get("/resources")
def api_list_resources(
    request: Request,
    mod_id: str = Query(""),
    q: str = Query(""),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """List strategic map resources."""
    return list_resources(_get_cfg(request), mod_id=mod_id, q=q, limit=limit, offset=offset)


@router.get("/strats")
def api_list_strats(
    request: Request,
    mod_id: str = Query(""),
    q: str = Query(""),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """List descr_strat campaign setups."""
    return list_strats(_get_cfg(request), mod_id=mod_id, q=q, limit=limit, offset=offset)


@router.get("/spec-template")
def api_campaign_spec_template(
    request: Request,
    mod_id: str = Query("vanilla@m2tw"),
) -> dict[str, Any]:
    """Export a declarative mod_spec template from factory.db for one-click assembly."""
    try:
        return build_mod_spec_from_db(_get_cfg(request), mod_id=mod_id)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/audit")
def api_runtime_audit(req: RuntimeAuditReq) -> dict[str, Any]:
    """Run Vanilla vs M2EX engine-limits audit on a mod_spec."""
    try:
        return audit_runtime_spec(
            req.mod_spec,
            target_runtime=req.target_runtime,
            m2ex_version=req.m2ex_version,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/workspace/seed")
def api_campaign_workspace_seed(
    request: Request,
    mod_id: str = Query("vanilla@m2tw"),
) -> dict[str, Any]:
    """Seed a No-Code campaign workspace (`Snapshot 0` + scoped delta template)."""
    return seed_campaign_workspace(_get_cfg(request), base_mod_id=mod_id)


@router.get("/workspace/map.png")
def api_campaign_workspace_map_png(
    request: Request,
    mod_id: str = Query("vanilla@m2tw"),
    scale: int = Query(3, ge=1, le=5),
) -> Response:
    """Serve rendered PNG of ``map_regions.tga`` from the CAS vault."""
    png = render_map_regions_png(_get_cfg(request), mod_id=mod_id, scale=scale)
    if png is None:
        raise HTTPException(status_code=404, detail=f"map_regions.tga not found for {mod_id}")
    return Response(content=png, media_type="image/png", headers={"Cache-Control": "public, max-age=3600"})


@router.post("/workspace/derive-region")
def api_campaign_derive_region(payload: dict[str, Any]) -> dict[str, Any]:
    """Auto-derive AOR hidden_resources, buildings, and unit pool hints for a region."""
    return derive_region_effects(payload)


@router.post("/workspace/compile")
def api_campaign_compile_workspace(payload: dict[str, Any]) -> dict[str, Any]:
    """Compile Snapshot 0 + Scoped Incremental Delta Patches into mod_spec & M2EX .nut preview."""
    return compile_snapshot_workspace(payload)


@router.post("/workspace/export-block")
def api_campaign_export_block(payload: dict[str, Any]) -> dict[str, Any]:
    """Export current No-Code workspace into a portable composable block JSON."""
    ws = payload.get("workspace") if "workspace" in payload else payload
    return export_campaign_block(ws, block_id=str(payload.get("block_id") or "custom_block"))


@router.post("/workspace/diff-block")
def api_campaign_diff_block(payload: dict[str, Any]) -> dict[str, Any]:
    """Diff an incoming block against current workspace and return added items + conflicts."""
    return diff_campaign_block(payload.get("current") or {}, payload.get("incoming") or {})


@router.post("/workspace/merge-block")
def api_campaign_merge_block(payload: dict[str, Any]) -> dict[str, Any]:
    """Merge an incoming block using per-conflict user choices ('current'|'incoming')."""
    return apply_campaign_block_merge(
        payload.get("current") or {},
        payload.get("incoming") or {},
        payload.get("resolutions") or {},
    )


@router.post("/workspace/export-recipe-zip")
def api_campaign_export_recipe_zip(payload: dict[str, Any]) -> Response:
    """Export an asset-free self-building mod bundle (.zip) in memory (safe for Demo mode)."""
    import io
    import re
    import tempfile
    import zipfile
    from orchestrator.recipe_builder import export_recipe_bundle

    ws = payload.get("workspace") if isinstance(payload.get("workspace"), dict) else payload
    include_runner = bool(payload.get("include_runner", True))
    raw_name = str(payload.get("mod_name") or ws.get("base_mod_id") or "custom_m2ex_mod")
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", raw_name).strip("_") or "custom_m2ex_mod"
    compiled = compile_snapshot_workspace(ws)
    mod_spec = compiled.get("mod_spec_preview") or {}

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        export_recipe_bundle(
            None,
            mod_spec,
            tmp_path,
            campaign_workspace=ws,
            art_files=None,
            include_runner=include_runner,
        )
        compiled_files = compiled.get("compiled_files") or {}
        rel_map = {
            "descr_regions.txt": "data/world/maps/base/descr_regions.txt",
            "descr_strat_patch.txt": "data/world/maps/campaign/imperial_campaign/descr_strat_patch.txt",
            "m2ex_delta_events.nut": "data/script/modules/m2ex_delta_events.nut",
        }
        for key, rel in rel_map.items():
            txt = compiled_files.get(key)
            if isinstance(txt, str) and txt:
                dest = tmp_path / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(txt, encoding="utf-8")

        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(tmp_path.rglob("*")):
                if p.is_file():
                    zf.write(p, p.relative_to(tmp_path).as_posix())
        zip_bytes = buf.getvalue()

    return Response(
        content=zip_bytes,
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{safe_name}_asset_free.zip"'},
    )


@router.post("/assemble")
def api_assemble_mod(request: Request, req: ModAssembleReq) -> dict[str, Any]:
    """Atomically run engine-limits audit + mod_exporter compilation into out_dir."""
    if not req.out_dir.strip():
        raise HTTPException(status_code=400, detail="out_dir is required")
    try:
        return audit_and_assemble_mod(
            _get_cfg(request),
            req.mod_spec,
            req.out_dir,
            target_runtime=req.target_runtime,
            m2ex_version=req.m2ex_version,
            fail_on_error=req.fail_on_error,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/workspace/seed")
def api_campaign_workspace_seed(
    request: Request,
    mod_id: str = Query("vanilla@m2tw"),
) -> dict[str, Any]:
    """Seed a No-Code campaign workspace (`Snapshot 0` + scoped delta template)."""
    return seed_campaign_workspace(_get_cfg(request), base_mod_id=mod_id)


@router.get("/workspace/map.png")
def api_campaign_workspace_map_png(
    request: Request,
    mod_id: str = Query("vanilla@m2tw"),
    scale: int = Query(3, ge=1, le=5),
) -> Response:
    """Serve rendered PNG of ``map_regions.tga`` from the CAS vault."""
    png = render_map_regions_png(_get_cfg(request), mod_id=mod_id, scale=scale)
    if png is None:
        raise HTTPException(status_code=404, detail=f"map_regions.tga not found for {mod_id}")
    return Response(content=png, media_type="image/png", headers={"Cache-Control": "public, max-age=3600"})


@router.post("/workspace/derive-region")
def api_campaign_derive_region(payload: dict[str, Any]) -> dict[str, Any]:
    """Auto-derive AOR hidden_resources, buildings, and unit pool hints for a region."""
    return derive_region_effects(payload)


@router.post("/workspace/compile")
def api_campaign_compile_workspace(payload: dict[str, Any]) -> dict[str, Any]:
    """Compile Snapshot 0 + Scoped Incremental Delta Patches into mod_spec & M2EX .nut preview."""
    return compile_snapshot_workspace(payload)


@router.post("/workspace/export-block")
def api_campaign_export_block(payload: dict[str, Any]) -> dict[str, Any]:
    """Export current No-Code workspace into a portable composable block JSON."""
    ws = payload.get("workspace") if "workspace" in payload else payload
    return export_campaign_block(ws, block_id=str(payload.get("block_id") or "custom_block"))


@router.post("/workspace/diff-block")
def api_campaign_diff_block(payload: dict[str, Any]) -> dict[str, Any]:
    """Diff an incoming block against current workspace and return added items + conflicts."""
    return diff_campaign_block(payload.get("current") or {}, payload.get("incoming") or {})


@router.post("/workspace/merge-block")
def api_campaign_merge_block(payload: dict[str, Any]) -> dict[str, Any]:
    """Merge an incoming block using per-conflict user choices ('current'|'incoming')."""
    return apply_campaign_block_merge(
        payload.get("current") or {},
        payload.get("incoming") or {},
        payload.get("resolutions") or {},
    )


@router.post("/workspace/export-recipe-zip")
def api_campaign_export_recipe_zip(payload: dict[str, Any]) -> Response:
    """Export an asset-free self-building mod bundle (.zip) in memory (safe for Demo mode)."""
    import io
    import re
    import tempfile
    import zipfile
    from orchestrator.recipe_builder import export_recipe_bundle

    ws = payload.get("workspace") if isinstance(payload.get("workspace"), dict) else payload
    include_runner = bool(payload.get("include_runner", True))
    raw_name = str(payload.get("mod_name") or ws.get("base_mod_id") or "custom_m2ex_mod")
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", raw_name).strip("_") or "custom_m2ex_mod"
    compiled = compile_snapshot_workspace(ws)
    mod_spec = compiled.get("mod_spec_preview") or {}

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        export_recipe_bundle(
            None,
            mod_spec,
            tmp_path,
            campaign_workspace=ws,
            art_files=None,
            include_runner=include_runner,
        )
        compiled_files = compiled.get("compiled_files") or {}
        rel_map = {
            "descr_regions.txt": "data/world/maps/base/descr_regions.txt",
            "descr_strat_patch.txt": "data/world/maps/campaign/imperial_campaign/descr_strat_patch.txt",
            "m2ex_delta_events.nut": "data/script/modules/m2ex_delta_events.nut",
        }
        for key, rel in rel_map.items():
            txt = compiled_files.get(key)
            if isinstance(txt, str) and txt:
                dest = tmp_path / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(txt, encoding="utf-8")

        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(tmp_path.rglob("*")):
                if p.is_file():
                    zf.write(p, p.relative_to(tmp_path).as_posix())
        zip_bytes = buf.getvalue()

    return Response(
        content=zip_bytes,
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{safe_name}_asset_free.zip"'},
    )


class BlockHistorySubmitReq(BaseModel):
    project_id: str = "default"
    snapshot_id: str = "snapshot_0"
    block_id: str = ""
    block_sha256: str = ""
    current: dict[str, Any] = Field(default_factory=dict)
    incoming: dict[str, Any] = Field(default_factory=dict)
    block_payload: dict[str, Any] = Field(default_factory=dict)
    resolutions: dict[str, str] = Field(default_factory=dict)
    prev_snapshot: dict[str, Any] = Field(default_factory=dict)
    merged_snapshot: dict[str, Any] = Field(default_factory=dict)
    author: str = ""
    status: str = "pending"
    note: str = ""


class BlockHistoryActionReq(BaseModel):
    actor: str = ""
    note: str = ""


@router.get("/workspace/history")
def api_campaign_list_block_history(
    request: Request,
    project_id: str = Query(""),
    snapshot_id: str = Query(""),
    status: str = Query(""),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """List campaign block merge history entries persisted in `runtime.db`."""
    from .auth import get_runtime_db

    if status and status not in VALID_BLOCK_HISTORY_STATUSES:
        raise HTTPException(status_code=400, detail=f"Invalid status '{status}'")
    db = get_runtime_db(request)
    items = db.list_campaign_block_history(
        project_id=project_id or None,
        snapshot_id=snapshot_id or None,
        status=status or None,
        limit=limit,
        offset=offset,
    )
    return {
        "items": items,
        "count": len(items),
        "app_mode": _resolve_app_mode(),
    }


@router.post("/workspace/history")
def api_campaign_submit_block_history(
    request: Request,
    req: BlockHistorySubmitReq,
) -> dict[str, Any]:
    """Record a pending (or pre-approved) campaign block merge in `runtime.db` with rollback snapshot."""
    from .auth import get_runtime_db

    mode, user = _require_campaign_mutation_access(request, min_role="editor")
    if req.status not in {"pending", "approved"}:
        raise HTTPException(status_code=400, detail="Initial status must be 'pending' or 'approved'")

    prev_snap = req.prev_snapshot or req.current
    blk_payload = req.block_payload or req.incoming
    merged_snap = req.merged_snapshot
    if not merged_snap and prev_snap and blk_payload:
        merge_out = apply_campaign_block_merge(prev_snap, blk_payload, req.resolutions)
        merged_snap = merge_out.get("merged_workspace") or {}

    author = str((user or {}).get("username") or req.author or "local").strip()
    actor = author if req.status == "approved" else ""
    db = get_runtime_db(request)
    entry = db.record_campaign_block_history(
        project_id=req.project_id,
        snapshot_id=req.snapshot_id,
        block_id=req.block_id,
        block_sha256=req.block_sha256,
        block_payload=blk_payload,
        resolutions=req.resolutions,
        prev_snapshot=prev_snap,
        merged_snapshot=merged_snap,
        author=author,
        actor=actor,
        status=req.status,
        note=req.note,
    )
    return {"ok": True, "entry": entry, "app_mode": mode}


@router.post("/workspace/history/{history_id}/approve")
def api_campaign_approve_block_history(
    request: Request,
    history_id: int,
    req: BlockHistoryActionReq | None = None,
) -> dict[str, Any]:
    """Approve a pending campaign block merge entry in `runtime.db`."""
    from .auth import get_runtime_db

    mode, user = _require_campaign_mutation_access(request, min_role="editor")
    actor = str((user or {}).get("username") or (req.actor if req else "") or "local").strip()
    note = req.note if req else ""
    db = get_runtime_db(request)
    try:
        entry = db.approve_campaign_block_history(history_id, actor=actor, note=note)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    if not entry:
        raise HTTPException(status_code=404, detail=f"History entry #{history_id} not found")
    return {"ok": True, "entry": entry, "app_mode": mode}


@router.post("/workspace/history/{history_id}/rollback")
def api_campaign_rollback_block_history(
    request: Request,
    history_id: int,
    req: BlockHistoryActionReq | None = None,
) -> dict[str, Any]:
    """Roll back a campaign block merge entry and return its previous snapshot state."""
    from .auth import get_runtime_db

    mode, user = _require_campaign_mutation_access(request, min_role="editor")
    actor = str((user or {}).get("username") or (req.actor if req else "") or "local").strip()
    note = req.note if req else ""
    db = get_runtime_db(request)
    try:
        entry = db.rollback_campaign_block_history(history_id, actor=actor, note=note)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    if not entry:
        raise HTTPException(status_code=404, detail=f"History entry #{history_id} not found")
    return {
        "ok": True,
        "entry": entry,
        "restored_snapshot": entry["prev_snapshot"],
        "app_mode": mode,
    }
