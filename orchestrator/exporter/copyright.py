"""Source-tier classification, spec limits audit, and Copyright Manifest writers."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import CopyrightManifest, DiagnosticReport
from m2tw_indexer import db as fdb
from m2tw_linter.limits_audit import audit_mod_limits

from orchestrator.exporter.vault_io import _strip_data_prefix


def audit_mod_spec(
    spec: dict[str, Any],
    *,
    target_runtime: str = "vanilla",
    m2ex_version: str | None = None,
) -> DiagnosticReport:
    """Run runtime-aware engine limit checks on a mod spec prior to or during compilation."""
    return audit_mod_limits(spec, target_runtime=target_runtime, m2ex_version=m2ex_version)


def infer_source_tier(mod_id: str, index_tier: str = "") -> tuple[str, str]:
    """Return ``(source_tier, copyright_status)`` from a mod identifier and optional index tier."""
    low = mod_id.lower()
    t_low = (index_tier or "").strip().lower()
    if low.startswith("vanilla@") or t_low in {"vanilla", "official_base"}:
        if "dlc" in low or "kingdoms" in low:
            return ("official_dlc", "verified")
        return ("vanilla", "verified")
    if low.startswith("kingdoms_") or "official_dlc" in low or t_low == "official_dlc":
        return ("official_dlc", "verified")
    if t_low in {"generated", "original", "original_author"} or low in {"", "generated", "custom"}:
        return (t_low if t_low == "original_author" else "generated", "original")
    return ("third_party_mod", "unverified_third_party")


def build_copyright_entry(
    *,
    sha256: str,
    source_tier: str,
    copyright_status: str,
    observed_in_mods: list[str],
    imported_mod_filename: str = "",
    mod_declared_credits: str = "",
    generated_at: str = "",
    attribution: str = "",
) -> dict[str, Any]:
    """Build a normalized ``CopyrightManifest`` entry dictionary."""
    return {
        "sha256": sha256,
        "source_tier": source_tier,
        "copyright_status": copyright_status,
        "observed_in_mods": list(observed_in_mods),
        "imported_mod_filename": imported_mod_filename,
        "mod_declared_credits": mod_declared_credits,
        "generated_at": generated_at,
        "attribution": attribution or mod_declared_credits or (", ".join(observed_in_mods) if observed_in_mods else source_tier),
    }


def write_copyright_manifest(out_dir: Path, manifest: CopyrightManifest) -> tuple[Path, Path]:
    """Write ``copyright_manifest.json`` and ``COPYRIGHT_MANIFEST.md`` to ``out_dir``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "copyright_manifest.json"
    md_path = out_dir / "COPYRIGHT_MANIFEST.md"
    json_path.write_text(json.dumps(manifest.to_dict(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(manifest.to_markdown(), encoding="utf-8")
    return json_path, md_path


def _collect_spec_copyright_manifest(cfg: FactoryConfig, spec: dict[str, Any], out_path: Path) -> CopyrightManifest:
    mod_id = str(spec.get("mod_id") or out_path.name)
    now_iso = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    index_tier = ""
    index_notes = ""
    idx_file = cfg.indexes_dir / f"{mod_id}.json"
    if idx_file.is_file():
        try:
            idx_raw = json.loads(idx_file.read_text(encoding="utf-8"))
            index_tier = str(idx_raw.get("tier") or "")
            index_notes = str(idx_raw.get("source_notes") or "")
        except Exception:
            pass

    source_tier, copyright_status = infer_source_tier(mod_id, index_tier)
    credits = str(spec.get("mod_declared_credits") or spec.get("copyright_credits") or index_notes or "")
    imported_name = str(spec.get("imported_mod_filename") or "")
    observed = [mod_id] if mod_id else []

    entries_by_sha: dict[str, dict[str, Any]] = {}

    def _add(sha: Any, fname: str = "") -> None:
        s = str(sha or "").strip()
        if not s or s in entries_by_sha:
            return
        entries_by_sha[s] = build_copyright_entry(
            sha256=s,
            source_tier=source_tier,
            copyright_status=copyright_status,
            observed_in_mods=observed,
            imported_mod_filename=fname or imported_name,
            mod_declared_credits=credits,
            generated_at=now_iso,
        )

    for u in (spec.get("edu") or {}).get("units") or []:
        _add(u.get("record_sha256"), "data/export_descr_unit.txt")
    for b in ((spec.get("edb") or {}).get("buildings") or {}).values():
        _add(b.get("record_sha256"), "data/export_descr_buildings.txt")
    for m in ((spec.get("modeldb") or {}).get("models") or {}).values():
        _add(m.get("record_sha256"), "data/unit_models/battle_models.modeldb")
        for k in ("diffuse_sha256", "normal_sha256", "sprite_sha256"):
            _add(m.get(k))
        for msha in m.get("mesh_sha256s") or []:
            _add(msha)
    for mt in ((spec.get("mount") or {}).get("mounts") or {}).values():
        _add(mt.get("record_sha256"), "data/descr_mount.txt")
    for sc in spec.get("scripts") or []:
        rel = str(sc.get("rel_path") or "")
        _add(sc.get("source_sha256"), rel)
        _add(sc.get("template_sha256"), rel)
    for rel, ui_entry in (spec.get("ui_art") or {}).items():
        if isinstance(ui_entry, dict):
            _add(ui_entry.get("replacement_sha256") or ui_entry.get("source_sha256"), str(rel))
    for rel, dom_entry in (spec.get("asset_domains") or {}).items():
        if isinstance(dom_entry, dict):
            _add(dom_entry.get("effective_sha256") or dom_entry.get("replacement_sha256") or dom_entry.get("source_sha256"), str(rel))

    return CopyrightManifest(
        mod_name=mod_id,
        generated_at=now_iso,
        entries=list(entries_by_sha.values()),
    )
