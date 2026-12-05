"""Safe Mod Index removal & Content-Addressable Storage (CAS) Garbage Collection (`factory remove-mod` / `factory gc`).

Protects active projects and shared assets:
  1. Refuses to remove a mod index still referenced as `base_index` by any Private Project (unless `force=True`).
  2. Computes the exact union of live `(vault, sha256)` references across ALL remaining indexes before deleting
     a single CAS object, so objects shared with other mods (e.g. ROCSS) are never touched.
  3. Clears Windows read-only attributes (`stat.S_IWRITE`) before unlinking orphaned CAS files.
  4. Defaults to safe `dry_run=True` unless explicitly committed.
"""

from __future__ import annotations

import json
import os
import stat
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from m2tw_core.config import FactoryConfig


@dataclass
class GcReport:
    mode: str  # "dry_run" | "commit"
    live_data_objects: int
    live_media_objects: int
    orphan_data_objects: int
    orphan_data_bytes: int
    orphan_media_objects: int
    orphan_media_bytes: int

    @property
    def total_reclaimed_bytes(self) -> int:
        return self.orphan_data_bytes + self.orphan_media_bytes

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["total_reclaimed_bytes"] = self.total_reclaimed_bytes
        return d


@dataclass
class RemoveModReport:
    mod_id: str
    mode: str  # "dry_run" | "commit"
    index_removed: bool
    catalog_units_removed: int
    blocking_projects: list[str] = field(default_factory=list)
    child_indexes: list[str] = field(default_factory=list)
    gc_report: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def find_projects_using_base(mod_id: str, config: FactoryConfig) -> list[str]:
    """Return names of Private Projects whose project.json or any profile references `mod_id`."""
    hits: list[str] = []
    if not config.projects_dir.is_dir():
        return hits
    for pdir in sorted(config.projects_dir.iterdir()):
        if not pdir.is_dir():
            continue
        used = False
        pj = pdir / "project.json"
        if pj.is_file():
            try:
                if json.loads(pj.read_text(encoding="utf-8")).get("default_base") == mod_id:
                    used = True
            except Exception:
                pass
        if not used and (pdir / "profiles").is_dir():
            for prof in (pdir / "profiles").glob("*.json"):
                try:
                    if json.loads(prof.read_text(encoding="utf-8")).get("base_index") == mod_id:
                        used = True
                        break
                except Exception:
                    pass
        if used:
            hits.append(pdir.name)
    return hits


def collect_live_cas_references(config: FactoryConfig, *, exclude_mod_id: str | None = None) -> dict[str, set[str]]:
    """Collect all live `(vault -> set[sha256])` hashes referenced by remaining indexes."""
    refs: dict[str, set[str]] = {"data": set(), "media": set(), "unit_cards": set()}
    if not config.indexes_dir.is_dir():
        return refs
    for idx_file in config.indexes_dir.glob("*.json"):
        if exclude_mod_id and idx_file.stem == exclude_mod_id:
            continue
        try:
            raw = json.loads(idx_file.read_text(encoding="utf-8"))
        except Exception:
            continue
        for meta in raw.get("files", {}).values():
            sha = meta.get("sha256")
            v = meta.get("vault")
            if sha and v in refs:
                refs[v].add(sha)
    return refs


def gc_orphaned_objects(
    config: FactoryConfig,
    *,
    dry_run: bool = True,
    exclude_mod_id: str | None = None,
) -> GcReport:
    """Scan dual CAS vaults and remove unreferenced orphaned objects (safe Dry-Run by default)."""
    live = collect_live_cas_references(config, exclude_mod_id=exclude_mod_id)
    counts = {"data": 0, "media": 0}
    reclaimed = {"data": 0, "media": 0}

    for kind, root in (
        ("data", config.data_objects_dir),
        ("media", config.media_objects_dir),
        ("unit_cards", config.unit_cards_dir),
    ):
        if not root.is_dir():
            continue
        bucket = "data" if kind == "data" else "media"
        for obj in list(root.rglob("*")):
            if not obj.is_file() or obj.name == ".gitkeep":
                continue
            if obj.name not in live[kind]:
                counts[bucket] += 1
                try:
                    reclaimed[bucket] += obj.stat().st_size
                except OSError:
                    pass
                if not dry_run:
                    try:
                        os.chmod(obj, stat.S_IWRITE)
                        obj.unlink()
                    except OSError:
                        pass
        if not dry_run:
            for d in sorted(root.iterdir()):
                if d.is_dir():
                    try:
                        if not any(d.iterdir()):
                            d.rmdir()
                    except OSError:
                        pass

    return GcReport(
        mode="dry_run" if dry_run else "commit",
        live_data_objects=len(live["data"]),
        live_media_objects=len(live["media"]) + len(live["unit_cards"]),
        orphan_data_objects=counts["data"],
        orphan_data_bytes=reclaimed["data"],
        orphan_media_objects=counts["media"],
        orphan_media_bytes=reclaimed["media"],
    )


def remove_mod_index(
    mod_id: str,
    config: FactoryConfig,
    *,
    dry_run: bool = True,
    force: bool = False,
    run_gc: bool = True,
) -> RemoveModReport:
    """Remove an ingested Mod Index & its catalog entries, optionally running CAS orphan GC."""
    idx_path = config.indexes_dir / f"{mod_id}.json"
    if not idx_path.is_file():
        raise FileNotFoundError(f"Mod index not found: {mod_id}")

    blocking = find_projects_using_base(mod_id, config)
    if blocking and not force:
        raise ValueError(
            f"Refusing to remove '{mod_id}': still referenced as base_index by project(s): {', '.join(blocking)}. "
            "Pass force=True / --force to override."
        )

    # Identify any child patch indexes for informational visibility (children stay independently reconstructable)
    children: list[str] = []
    for p in sorted(config.indexes_dir.glob("*.json")):
        if p.stem == mod_id:
            continue
        try:
            if json.loads(p.read_text(encoding="utf-8")).get("parent_mod_id") == mod_id:
                children.append(p.stem)
        except Exception:
            continue

    # Count catalog units belonging to this mod
    cat_file = config.catalog_dir / "units_catalog.json"
    removed_units = 0
    cat_data: dict[str, Any] | None = None
    if cat_file.is_file():
        cat_data = json.loads(cat_file.read_text(encoding="utf-8"))
        units = cat_data.get("units", {})
        removed_units = sum(1 for u in units.values() if u.get("source_mod") == mod_id)

    if dry_run:
        gc_rep = gc_orphaned_objects(config, dry_run=True, exclude_mod_id=mod_id) if run_gc else None
        return RemoveModReport(
            mod_id=mod_id,
            mode="dry_run",
            index_removed=False,
            catalog_units_removed=removed_units,
            blocking_projects=blocking,
            child_indexes=children,
            gc_report=gc_rep.to_dict() if gc_rep else None,
        )

    # Commit removal
    idx_path.unlink()
    if cat_data is not None and removed_units > 0:
        cat_data["units"] = {k: v for k, v in cat_data.get("units", {}).items() if v.get("source_mod") != mod_id}
        cat_file.write_text(json.dumps(cat_data, ensure_ascii=False, indent=2), encoding="utf-8")

    hist_file = config.catalog_dir / "sources_history.json"
    if hist_file.is_file():
        hist = json.loads(hist_file.read_text(encoding="utf-8"))
        hist["history"] = [h for h in hist.get("history", []) if h.get("mod_id") != mod_id]
        hist_file.write_text(json.dumps(hist, ensure_ascii=False, indent=2), encoding="utf-8")

    gc_rep = gc_orphaned_objects(config, dry_run=False) if run_gc else None
    return RemoveModReport(
        mod_id=mod_id,
        mode="commit",
        index_removed=True,
        catalog_units_removed=removed_units,
        blocking_projects=blocking,
        child_indexes=children,
        gc_report=gc_rep.to_dict() if gc_rep else None,
    )
