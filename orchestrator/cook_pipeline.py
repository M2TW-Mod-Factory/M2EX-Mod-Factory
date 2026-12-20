"""One-Click Cook Pipeline + Semantic Diff for M2EX Mod Factory projects."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_core.i18n import decode_m2tw_text
from m2tw_indexer import db as fdb
from m2tw_indexer.parsers.edu import parse_edu_text
from m2tw_linter.linter import lint_mod_dir, resolve_case_insensitive
from orchestrator.asset_domain_registry import (
    classify_asset_domain,
    load_domain_overrides,
)
from orchestrator.project import build_project
from orchestrator.ui_art_registry import (
    classify_ui_art_category,
    load_ui_art_overrides,
)


def _read_json_safe(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _resolve_profile_and_base(
    pdir: Path,
    profile_name: str | None = None,
) -> tuple[str, dict[str, Any], str]:
    """Return ``(resolved_profile_name, profile_dict, base_mod_id)``."""
    project_meta = _read_json_safe(pdir / "project.json")
    default_base = str(project_meta.get("default_base") or "vanilla@m2tw")

    prof_dir = pdir / "profiles"
    resolved_name = profile_name or "dev"
    prof_path = prof_dir / f"{resolved_name}.json"
    if not prof_path.is_file() and profile_name is None and prof_dir.is_dir():
        candidates = sorted(prof_dir.glob("*.json"))
        if candidates:
            prof_path = candidates[0]
            resolved_name = prof_path.stem

    prof = _read_json_safe(prof_path)
    base_mod_id = str(prof.get("base_index") or default_base or "vanilla@m2tw")
    return resolved_name, prof, base_mod_id


def _collect_unit_spec_files(pdir: Path, prof: dict[str, Any]) -> list[tuple[str, Path]]:
    """Collect ``(layer_id, units_spec_path)`` from enabled layers (or fallback scan)."""
    specs: list[tuple[str, Path]] = []
    layers = prof.get("layers")
    if isinstance(layers, list) and layers:
        for layer in layers:
            if not isinstance(layer, dict) or not layer.get("enabled", True):
                continue
            lid = str(layer.get("id") or "")
            lrel = str(layer.get("path") or "")
            if not lrel:
                continue
            lpath = (pdir / lrel).resolve()
            if not lpath.is_dir():
                continue
            for sp in sorted(lpath.rglob("units_spec.json")):
                specs.append((lid or lpath.name, sp))
        return specs

    layers_dir = pdir / "layers"
    if layers_dir.is_dir():
        for sp in sorted(layers_dir.rglob("units_spec.json")):
            try:
                lid = sp.relative_to(layers_dir).parts[0]
            except Exception:
                lid = sp.parent.name
            specs.append((lid, sp))
    return specs


def _load_base_units_by_type(cfg: FactoryConfig, base_mod_id: str) -> dict[str, dict[str, Any]]:
    """Best-effort lookup of base mod units keyed by lowercase ``original_type``."""
    db_file = fdb.db_path(cfg)
    if not db_file.is_file():
        return {}
    out: dict[str, dict[str, Any]] = {}
    conn = fdb.connect(cfg, readonly=True)
    try:
        rows = conn.execute(
            "SELECT original_type, doc_json FROM units WHERE mod_id = ?",
            (base_mod_id,),
        ).fetchall()
        for r in rows:
            otype = str(r["original_type"] or "").strip()
            if not otype:
                continue
            try:
                doc = json.loads(r["doc_json"])
            except Exception:
                doc = {}
            out[otype.lower()] = doc
    except Exception:
        return {}
    finally:
        conn.close()
    return out


def compute_project_semantic_diff(
    project_dir: Path | str,
    cfg: FactoryConfig,
    *,
    profile_name: str | None = None,
) -> dict[str, Any]:
    """Compare project `units_spec.json`, `ui_art`, and `asset_domains` overrides against base mod."""
    pdir = Path(project_dir).resolve()
    if not pdir.is_dir():
        raise FileNotFoundError(f"Project directory not found: {pdir}")

    resolved_profile, prof, base_mod_id = _resolve_profile_and_base(pdir, profile_name)
    spec_files = _collect_unit_spec_files(pdir, prof)
    base_units = _load_base_units_by_type(cfg, base_mod_id)

    added_units_diff: list[dict[str, Any]] = []
    base_overrides_diff: list[dict[str, Any]] = []

    for layer_id, sp in spec_files:
        spec = _read_json_safe(sp)
        for au in spec.get("added_units") or []:
            if not isinstance(au, dict):
                continue
            factions = list(au.get("factions") or au.get("ownership") or [])
            added_units_diff.append(
                {
                    "id": str(au.get("id") or au.get("unit_id") or ""),
                    "type": str(au.get("new_type") or au.get("type") or au.get("native_name") or ""),
                    "dictionary": str(au.get("dictionary") or ""),
                    "factions": factions,
                    "recipe_code": str(au.get("recipe_code") or ""),
                    "layer": layer_id,
                    "stat_overrides": dict(au.get("stat_overrides") or {}),
                }
            )

        for ov in spec.get("base_overrides") or []:
            if not isinstance(ov, dict):
                continue
            target_type = str(ov.get("base_unit_type") or "").strip()
            if not target_type:
                continue
            base_doc = base_units.get(target_type.lower()) or {}
            base_stats = base_doc.get("stats") if isinstance(base_doc.get("stats"), dict) else {}
            stat_changes: dict[str, dict[str, Any]] = {}
            for k, new_val in (ov.get("stat_overrides") or {}).items():
                stat_changes[str(k)] = {
                    "old": base_stats.get(k) if base_stats else None,
                    "new": new_val,
                }
            ownership_diff = None
            if ov.get("ownership") is not None:
                ownership_diff = {
                    "old": base_doc.get("ownership") if base_doc else None,
                    "new": list(ov.get("ownership") or []),
                }
            base_overrides_diff.append(
                {
                    "base_unit_type": target_type,
                    "layer": layer_id,
                    "found_in_base": bool(base_doc),
                    "stat_overrides": stat_changes,
                    "ownership": ownership_diff,
                    "armour_ug_models": ov.get("armour_ug_models"),
                    "i18n_updated": bool(ov.get("native_name") or ov.get("i18n")),
                }
            )

    # UI Art overrides
    ui_art_saved = load_ui_art_overrides(cfg, mod_id=base_mod_id)
    ui_art_diffs: list[dict[str, Any]] = []
    for rel_path, entry in sorted(ui_art_saved.items(), key=lambda kv: kv[0].lower()):
        if not isinstance(entry, dict):
            continue
        rep_sha = str(entry.get("replacement_sha256") or "").strip().lower()
        src_sha = str(entry.get("source_sha256") or "").strip().lower()
        if not rep_sha or rep_sha == src_sha:
            continue
        ui_art_diffs.append(
            {
                "rel_path": str(entry.get("rel_path") or rel_path),
                "category": str(entry.get("category") or classify_ui_art_category(rel_path) or "ui_icon"),
                "source_sha256": src_sha,
                "replacement_sha256": rep_sha,
                "notes": str(entry.get("notes") or ""),
            }
        )

    # Asset domain overrides
    domain_saved = load_domain_overrides(cfg, mod_id=base_mod_id)
    asset_domain_diffs: list[dict[str, Any]] = []
    for rel_path, entry in sorted(domain_saved.items(), key=lambda kv: kv[0].lower()):
        if not isinstance(entry, dict):
            continue
        rep_sha = str(entry.get("replacement_sha256") or "").strip().lower()
        src_sha = str(entry.get("source_sha256") or "").strip().lower()
        if not rep_sha or rep_sha == src_sha:
            continue
        classified = classify_asset_domain(rel_path)
        dom = str(entry.get("domain") or (classified[0] if classified else "environment"))
        sub = str(entry.get("sub_type") or (classified[1] if classified else "custom"))
        asset_domain_diffs.append(
            {
                "rel_path": str(entry.get("rel_path") or rel_path),
                "domain": dom,
                "sub_type": sub,
                "source_sha256": src_sha,
                "replacement_sha256": rep_sha,
                "notes": str(entry.get("notes") or ""),
            }
        )

    total_changes = (
        len(added_units_diff)
        + len(base_overrides_diff)
        + len(ui_art_diffs)
        + len(asset_domain_diffs)
    )

    return {
        "project_name": pdir.name,
        "project_dir": str(pdir),
        "base_mod_id": base_mod_id,
        "profile_name": resolved_profile,
        "units_spec": {
            "added_units": added_units_diff,
            "base_overrides": base_overrides_diff,
        },
        "ui_art": {
            "overrides": ui_art_diffs,
            "count": len(ui_art_diffs),
        },
        "asset_domains": {
            "overrides": asset_domain_diffs,
            "count": len(asset_domain_diffs),
        },
        "summary": {
            "added_units_count": len(added_units_diff),
            "base_overrides_count": len(base_overrides_diff),
            "ui_art_overrides_count": len(ui_art_diffs),
            "asset_domain_overrides_count": len(asset_domain_diffs),
            "total_changes": total_changes,
        },
    }


_TEXT_KEY_RE = re.compile(r"^\{([^}]+)\}", re.M)


def auto_fill_missing_unit_cards_and_texts(mod_dir: Path | str) -> dict[str, Any]:
    """Compose atomic card and text generators *before* the strict missing-asset gate."""
    from m2tw_atlas.unit_card import fill_missing_unit_cards
    from m2tw_core.unit_text import fill_missing_unit_texts
    from m2tw_linter.unit_assets import collect_mod_units

    units = collect_mod_units(mod_dir)
    if not units:
        return {"generated_cards": [], "generated_info": [], "added_text_keys": []}

    cards_rep = fill_missing_unit_cards(mod_dir, units)
    added_text_keys = fill_missing_unit_texts(mod_dir, units)
    return {
        "generated_cards": cards_rep["generated_cards"],
        "generated_info": cards_rep["generated_info"],
        "added_text_keys": added_text_keys,
    }


def check_missing_unit_cards_and_texts(mod_dir: Path | str) -> dict[str, Any]:
    """Strict read-only gate delegated to `m2tw_linter.unit_assets`."""
    from m2tw_linter.unit_assets import check_missing_unit_cards_and_texts as _check

    return _check(mod_dir)


def run_one_click_cook(
    project_dir: Path | str,
    profile_name: str,
    cfg: FactoryConfig,
    *,
    output_override: Path | str | None = None,
    workers: int | None = None,
    auto_fill: bool = False,
) -> dict[str, Any]:
    """Orchestrate semantic diff, `build_project`, optional auto-fill, strict missing card/text gate, and `lint_mod_dir`."""
    pdir = Path(project_dir).resolve()
    semantic_diff = compute_project_semantic_diff(pdir, cfg, profile_name=profile_name)
    build_rep = build_project(
        pdir,
        profile_name,
        cfg,
        output_override=output_override,
        workers=workers,
    )
    auto_fill_report: dict[str, Any] | None = None
    if auto_fill:
        auto_fill_report = auto_fill_missing_unit_cards_and_texts(build_rep.output_dir)
    missing_cards = check_missing_unit_cards_and_texts(build_rep.output_dir)
    lint_rep = lint_mod_dir(build_rep.output_dir)
    lint_dict = lint_rep.to_dict()

    return {
        "ok": bool(lint_rep.is_valid and missing_cards["ok"]),
        "project_name": pdir.name,
        "profile_name": profile_name,
        "output_dir": build_rep.output_dir,
        "semantic_diff": semantic_diff,
        "build": build_rep.to_dict(),
        "auto_fill": auto_fill_report,
        "missing_cards": missing_cards,
        "lint": lint_dict,
    }
