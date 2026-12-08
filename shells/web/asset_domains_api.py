"""Atomic FastAPI router for Asset Domain registry overrides."""
from __future__ import annotations

import logging
from typing import Any

from fastapi import APIRouter, HTTPException, Query

from m2tw_core.cas import object_path
from shells.web.deps import get_cfg as _cfg

logger = logging.getLogger(__name__)

router = APIRouter(tags=["asset-domains"])

@router.get("/api/asset-domains")
def api_list_asset_domains(
    mod_id: str = Query("vanilla@m2tw"),
    domain: str = Query(""),
    q: str = Query(""),
    overridden_only: bool = Query(False),
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=500),
) -> dict[str, Any]:
    from orchestrator.asset_domain_registry import (
        apply_domain_overrides,
        build_domain_registry_from_index,
        load_domain_overrides,
        summarize_domain_registry,
    )

    cfg = _cfg()
    try:
        registry = build_domain_registry_from_index(cfg, mod_id=mod_id)
    except FileNotFoundError:
        registry = {}
    saved = load_domain_overrides(cfg, mod_id=mod_id)
    if saved:
        registry = apply_domain_overrides(registry, saved)

    dom_low = domain.strip().lower()
    q_low = q.strip().lower()
    filtered: list[dict[str, Any]] = []
    for entry in registry.values():
        if dom_low and str(entry.get("domain") or "").lower() != dom_low:
            continue
        if overridden_only and not entry.get("overridden"):
            continue
        if q_low and q_low not in str(entry.get("rel_path") or "").lower() and q_low not in str(entry.get("effective_sha256") or "").lower():
            continue
        filtered.append(entry)

    total = len(filtered)
    page_items = filtered[offset : offset + limit]
    return {
        "ok": True,
        "mod_id": mod_id,
        "total": total,
        "offset": offset,
        "limit": limit,
        "items": page_items,
        "summary": summarize_domain_registry(registry),
    }

@router.post("/api/asset-domains/override")
def api_override_asset_domain(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.asset_domain_registry import (
        apply_domain_overrides,
        build_domain_registry_from_index,
        is_valid_sha256,
        load_domain_overrides,
        normalize_domain_rel_path,
        save_domain_overrides,
        summarize_domain_registry,
    )

    cfg = _cfg()
    mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip() or "vanilla@m2tw"
    rel_path = normalize_domain_rel_path(str(payload.get("rel_path") or ""))
    rep_sha = str(payload.get("replacement_sha256") or "").strip().lower()
    if not rel_path or not is_valid_sha256(rep_sha):
        raise HTTPException(status_code=400, detail="Valid rel_path and 64-char replacement_sha256 are required")
    if bool(payload.get("verify_cas", False)):
        if not object_path(cfg.media_objects_dir, rep_sha).is_file() and not object_path(cfg.data_objects_dir, rep_sha).is_file():
            raise HTTPException(status_code=404, detail="replacement_sha256 not found in CAS")

    try:
        registry = build_domain_registry_from_index(cfg, mod_id=mod_id)
    except FileNotFoundError:
        registry = {}
    saved = load_domain_overrides(cfg, mod_id=mod_id)
    if saved:
        registry = apply_domain_overrides(registry, saved)
    item = {
        "rel_path": rel_path,
        "replacement_sha256": rep_sha,
        "replacement_vault": str(payload.get("replacement_vault") or "media"),
        "notes": str(payload.get("notes") or ""),
    }
    updated = apply_domain_overrides(registry, [item])
    saved[rel_path] = item
    out_path = save_domain_overrides(cfg, saved, mod_id=mod_id)
    return {
        "ok": True,
        "mod_id": mod_id,
        "rel_path": rel_path,
        "replacement_sha256": rep_sha,
        "overrides_path": str(out_path),
        "summary": summarize_domain_registry(updated),
    }

@router.delete("/api/asset-domains/override")
def api_delete_asset_domain_override(
    mod_id: str = Query("vanilla@m2tw"),
    rel_path: str = Query(""),
    clear_all: bool = Query(False),
) -> dict[str, Any]:
    from orchestrator.asset_domain_registry import (
        load_domain_overrides,
        normalize_domain_rel_path,
        save_domain_overrides,
    )

    cfg = _cfg()
    saved = load_domain_overrides(cfg, mod_id=mod_id)
    if clear_all:
        n = len(saved)
        save_domain_overrides(cfg, {}, mod_id=mod_id)
        return {"ok": True, "mod_id": mod_id, "removed": n}
    norm = normalize_domain_rel_path(rel_path)
    by_low = {k.lower(): k for k in saved.keys()}
    key = by_low.get(norm.lower())
    if key is None:
        raise HTTPException(status_code=404, detail=f"Override not found for {norm}")
    saved.pop(key)
    save_domain_overrides(cfg, saved, mod_id=mod_id)
    return {"ok": True, "mod_id": mod_id, "removed": 1, "rel_path": key}

