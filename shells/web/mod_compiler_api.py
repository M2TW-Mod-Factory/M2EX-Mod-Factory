"""Atomic FastAPI router for Mod Spec seed/validate/compile and lint/debug."""
from __future__ import annotations

import io
import logging
import re
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from shells.web.deps import get_cfg as _cfg

logger = logging.getLogger(__name__)

from shells.web.unit_card_helpers import _generate_procedural_unit_cards, _prefer_vanilla_unit_cards
router = APIRouter(tags=["mod-compiler"])

@router.post("/api/lint")
def api_lint_mod(payload: dict[str, Any]) -> dict[str, Any]:
    from m2tw_linter.linter import lint_mod_dir

    mod_dir = str(payload.get("mod_dir") or "").strip()
    if not mod_dir:
        raise HTTPException(status_code=400, detail="mod_dir is required")
    try:
        return lint_mod_dir(mod_dir).to_dict()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

@router.post("/api/mod/debug-json")
def api_debug_mod_json(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.mod_exporter import debug_mod_spec_json

    if "raw_json" in payload and payload["raw_json"] is not None:
        return debug_mod_spec_json(str(payload["raw_json"]))
    if "spec" in payload and payload["spec"] is not None:
        return debug_mod_spec_json(payload["spec"])
    return debug_mod_spec_json(payload)


@router.post("/api/mod/seed-features")
def api_mod_seed_features(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.feature_preset_builder import seed_feature_defaults_from_base

    base_mod_id = str(payload.get("base_mod_id") or "vanilla@m2tw").strip()
    features = dict(payload.get("features") or {})
    seeded = seed_feature_defaults_from_base(_cfg(), base_mod_id, features)
    return {"ok": True, "spec": seeded}

@router.post("/api/mod/validate-spec")
def api_mod_validate_spec(payload: dict[str, Any]) -> dict[str, Any]:
    from orchestrator.feature_preset_builder import validate_enabled_features
    from orchestrator.mod_exporter import verify_edu_modeldb_refs

    errs = validate_enabled_features(payload)
    ref_rep = verify_edu_modeldb_refs(payload, Path("."))
    if not ref_rep.get("ok", True):
        errs.extend(ref_rep.get("errors") or [])
    return {"ok": len(errs) == 0, "errors": errs}

@router.get("/api/mod/sample-spec")
def api_mod_sample_spec(name: str = "teutonic_prussia_exp") -> dict[str, Any]:
    import json as _json
    import re as _re
    safe = _re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("_") or "teutonic_prussia_exp"
    sample_path = Path("exports") / f"{safe}.json"
    if sample_path.is_file():
        return {"ok": True, "spec": _json.loads(sample_path.read_text(encoding="utf-8"))}
    return {
        "ok": True,
        "spec": {
            "schema_version": "m2ex.mod_spec.v1",
            "mod_id": "m2ex_sample_mod",
            "base_mod_id": "vanilla@m2tw",
            "export_mode": "m2ex_squirrel",
            "features": {"hoi_logistics_refit": True, "aor_ethnicity": True, "vassal_tribute_rebellion": True},
            "descr_ex": {"max_factions": 35, "unit_replenish_rate": 15.0, "unit_replenish_cost": 0.5, "siege_surrender": True},
        },
    }

@router.post("/api/mod/compile-spec-zip")
def api_mod_compile_spec_zip(payload: dict[str, Any]) -> Response:
    import io
    import re
    import tempfile
    import zipfile
    from orchestrator.mod_exporter import compile_mod_from_spec_json
    from orchestrator.recipe_builder import export_recipe_bundle

    spec = dict(payload)
    spec.setdefault("schema_version", "m2ex.mod_spec.v1")
    spec.setdefault("export_mode", "m2ex_squirrel")
    raw_name = str(spec.get("mod_id") or spec.get("mod_name") or "m2ex_custom_mod")
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", raw_name).strip("_") or "m2ex_custom_mod"
    spec["mod_id"] = safe_name

    custom_units = list(spec.get("custom_units") or [])
    edu_units = list((spec.get("edu") or {}).get("units") or [])
    seen_dicts: set[str] = set()
    card_units: list[dict[str, Any]] = []
    for udoc in custom_units + edu_units:
        udict = str(udoc.get("dictionary") or "").strip()
        if udict and udict not in seen_dicts:
            seen_dicts.add(udict)
            card_units.append(udoc)
    art_files = _generate_procedural_unit_cards(
        card_units,
        default_faction=str(spec.get("default_faction") or "england"),
    )
    extra_vanilla_assets = list(spec.get("extra_vanilla_assets") or [])
    mesh_syntheses = list(spec.get("mesh_syntheses") or [])

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        try:
            compile_mod_from_spec_json(_cfg(), spec, tmp_path, check_lint=True)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        _prefer_vanilla_unit_cards(
            card_units,
            tmp_path,
            art_files,
            default_faction=str(spec.get("default_faction") or "england"),
        )
        export_recipe_bundle(
            None,
            spec,
            tmp_path,
            art_files=art_files,
            extra_vanilla_assets=extra_vanilla_assets,
            mesh_syntheses=mesh_syntheses,
            include_runner=True,
            include_installer=True,
        )
        for rel_path, raw_bytes in art_files.items():
            direct_path = tmp_path / rel_path
            if not direct_path.exists():
                direct_path.parent.mkdir(parents=True, exist_ok=True)
                direct_path.write_bytes(raw_bytes)
        from orchestrator.acceptance_trace import generate_acceptance_test_plan
        plan_rep = generate_acceptance_test_plan(spec)
        (tmp_path / "TEST_PLAN.md").write_text(plan_rep["markdown"], encoding="utf-8")
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(tmp_path.rglob("*")):
                if p.is_file():
                    zf.write(p, p.relative_to(tmp_path).as_posix())
        buf.seek(0)
        return Response(
            content=buf.getvalue(),
            media_type="application/zip",
            headers={"Content-Disposition": f'attachment; filename="{safe_name}.zip"'},
        )

