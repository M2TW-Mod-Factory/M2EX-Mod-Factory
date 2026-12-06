"""Structured UI Art & Loading Screen SHA-256 registry, override spec, and reconstruction."""

from __future__ import annotations

import copy
import json
import re
import shutil
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable

from m2tw_core.cas import classify_vault, object_path, sha256_file
from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import normalize_rel_path
from m2tw_indexer import db as fdb
from m2tw_indexer.reconstruct import load_mod_index

UI_ART_CATEGORIES: tuple[str, ...] = ("loading_screen", "menu", "ui_icon", "ui_hd")
UI_ART_EXTENSIONS: frozenset[str] = frozenset({".tga", ".dds", ".png", ".bmp", ".jpg", ".jpeg", ".bik"})
_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def is_valid_sha256(value: str) -> bool:
    """Return True if ``value`` is a 64-character hex SHA-256 digest."""
    return bool(isinstance(value, str) and _SHA256_RE.fullmatch(value.strip()))


def normalize_ui_rel_path(rel_path: str) -> str:
    """Normalize a mod-relative path using forward slashes and no leading slash."""
    return normalize_rel_path(rel_path)


def classify_ui_art_category(rel_path: str) -> str | None:
    """Classify a mod-relative path into a UI art category, or None if not UI art.

    Excludes derived unit cards under ``data/ui/units/``, ``data/ui/unit_info/``,
    ``#*``, and ``*_info.tga``.
    """
    norm = normalize_ui_rel_path(rel_path)
    low = norm.lower()
    ext = Path(low).suffix
    if ext not in UI_ART_EXTENSIONS:
        return None
    if low.startswith("data/loading_screen/"):
        return "loading_screen"
    if low.startswith("data/menu/"):
        return "menu"
    if low.startswith("data/ui_hd/"):
        return "ui_hd"
    if low.startswith("data/ui/"):
        name = low.rsplit("/", 1)[-1]
        if (
            "/ui/units/" in f"/{low}"
            or "/ui/unit_info/" in f"/{low}"
            or name.startswith("#")
            or name.endswith("_info.tga")
        ):
            return None
        return "ui_icon"
    return None


@dataclass
class UIArtEntry:
    """Structured SHA-256 definition and optional override for a UI art asset."""

    rel_path: str
    category: str
    source_sha256: str
    replacement_sha256: str | None = None
    vault: str = "media"
    replacement_vault: str | None = None
    size: int | None = None
    format: str = ""
    mod_id: str = ""
    notes: str = ""

    @property
    def effective_sha256(self) -> str:
        return self.replacement_sha256 or self.source_sha256

    @property
    def is_overridden(self) -> bool:
        return bool(self.replacement_sha256 and self.replacement_sha256 != self.source_sha256)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["effective_sha256"] = self.effective_sha256
        d["is_overridden"] = self.is_overridden
        return d


def build_ui_art_registry_from_file_rows(
    rows: Iterable[dict[str, Any]],
    *,
    mod_id: str = "",
) -> dict[str, dict[str, Any]]:
    """Build a ``{rel_path: entry_dict}`` UI art registry from indexed file rows."""
    registry: dict[str, dict[str, Any]] = {}
    for row in rows:
        rel_raw = str(row.get("rel_path") or "")
        if not rel_raw:
            continue
        rel_norm = normalize_ui_rel_path(rel_raw)
        category = classify_ui_art_category(rel_norm)
        if category is None:
            continue
        sha = str(row.get("sha256") or "").strip().lower()
        if not is_valid_sha256(sha):
            continue
        size_raw = row.get("size")
        size = int(size_raw) if size_raw is not None else None
        vault = str(row.get("vault") or classify_vault(rel_norm, size or 0))
        fmt = Path(rel_norm).suffix.lower().lstrip(".")
        entry = UIArtEntry(
            rel_path=rel_norm,
            category=category,
            source_sha256=sha,
            replacement_sha256=None,
            vault=vault,
            replacement_vault=None,
            size=size,
            format=fmt,
            mod_id=mod_id or str(row.get("mod_id") or ""),
        )
        registry[rel_norm] = entry.to_dict()
    return dict(sorted(registry.items(), key=lambda kv: kv[0].lower()))


def build_ui_art_registry_from_index(
    cfg: FactoryConfig,
    mod_id: str = "vanilla@m2tw",
) -> dict[str, dict[str, Any]]:
    """Build the UI art registry for ``mod_id`` from catalog DB or index JSON."""
    rows: list[dict[str, Any]] = []
    db_file = fdb.db_path(cfg)
    if db_file.is_file():
        conn = fdb.connect(cfg, readonly=True)
        try:
            db_rows = conn.execute(
                """
                SELECT f.rel_path, f.sha256, b.vault, b.size
                FROM files f
                JOIN blobs b ON f.sha256 = b.sha256
                WHERE f.mod_id = ?
                ORDER BY f.rel_path
                """,
                (mod_id,),
            ).fetchall()
            rows = [
                {
                    "rel_path": r["rel_path"],
                    "sha256": r["sha256"],
                    "vault": r["vault"],
                    "size": r["size"],
                }
                for r in db_rows
            ]
        finally:
            conn.close()

    if not rows:
        idx = load_mod_index(mod_id, cfg)
        files_map = idx.get("files") or {}
        rows = [
            {
                "rel_path": rel_path,
                "sha256": meta.get("sha256"),
                "vault": meta.get("vault") or "media",
                "size": meta.get("size"),
            }
            for rel_path, meta in files_map.items()
        ]

    return build_ui_art_registry_from_file_rows(rows, mod_id=mod_id)


def _normalize_override_items(overrides: list[dict[str, Any]] | dict[str, Any]) -> list[dict[str, Any]]:
    if isinstance(overrides, dict):
        items: list[dict[str, Any]] = []
        for rel_path, val in overrides.items():
            if isinstance(val, dict):
                item = dict(val)
                item.setdefault("rel_path", rel_path)
                items.append(item)
            else:
                items.append({"rel_path": rel_path, "replacement_sha256": val})
        return items
    if isinstance(overrides, list):
        return [dict(item) for item in overrides if isinstance(item, dict)]
    raise ValueError("overrides must be a dict or list of override objects")


def apply_ui_art_overrides(
    registry: dict[str, dict[str, Any]],
    overrides: list[dict[str, Any]] | dict[str, Any],
) -> dict[str, dict[str, Any]]:
    """Return a new registry with SHA-256 overrides applied."""
    updated = copy.deepcopy(registry)
    by_lower = {k.lower(): k for k in updated}

    for item in _normalize_override_items(overrides):
        rel_raw = str(item.get("rel_path") or "").strip()
        if not rel_raw:
            raise ValueError("Override item is missing 'rel_path'")
        rel_norm = normalize_ui_rel_path(rel_raw)
        existing_key = by_lower.get(rel_norm.lower())

        rep_raw = item.get("replacement_sha256")
        rep_sha = str(rep_raw).strip().lower() if rep_raw is not None else ""
        if rep_sha and not is_valid_sha256(rep_sha):
            raise ValueError(f"Invalid replacement_sha256 for {rel_norm}: {rep_sha!r}")

        cat_raw = str(item.get("category") or "").strip().lower()
        if cat_raw and cat_raw not in UI_ART_CATEGORIES:
            raise ValueError(f"Invalid UI art category {cat_raw!r}; expected one of {UI_ART_CATEGORIES}")

        if existing_key is not None:
            entry = updated[existing_key]
            entry["replacement_sha256"] = rep_sha or None
            if rep_sha:
                entry["replacement_vault"] = str(item.get("replacement_vault") or entry.get("vault") or "media")
            else:
                entry["replacement_vault"] = None
            if cat_raw:
                entry["category"] = cat_raw
            if "notes" in item and item["notes"] is not None:
                entry["notes"] = str(item["notes"])
            entry["effective_sha256"] = entry["replacement_sha256"] or entry["source_sha256"]
            entry["is_overridden"] = bool(
                entry["replacement_sha256"] and entry["replacement_sha256"] != entry["source_sha256"]
            )
            continue

        # New custom UI art entry
        inferred_cat = cat_raw or classify_ui_art_category(rel_norm)
        if not inferred_cat:
            raise ValueError(f"Cannot infer UI art category for {rel_norm!r}; specify 'category' explicitly")
        src_raw = str(item.get("source_sha256") or "").strip().lower()
        if src_raw and not is_valid_sha256(src_raw):
            raise ValueError(f"Invalid source_sha256 for {rel_norm}: {src_raw!r}")
        if not rep_sha and not src_raw:
            continue

        vault = str(item.get("vault") or classify_vault(rel_norm, 0))
        rep_vault = str(item.get("replacement_vault") or vault) if rep_sha else None
        new_entry = UIArtEntry(
            rel_path=rel_norm,
            category=inferred_cat,
            source_sha256=src_raw,
            replacement_sha256=rep_sha or None,
            vault=vault,
            replacement_vault=rep_vault,
            size=item.get("size"),
            format=Path(rel_norm).suffix.lower().lstrip("."),
            mod_id=str(item.get("mod_id") or ""),
            notes=str(item.get("notes") or ""),
        ).to_dict()
        updated[rel_norm] = new_entry
        by_lower[rel_norm.lower()] = rel_norm

    return dict(sorted(updated.items(), key=lambda kv: kv[0].lower()))


def _resolve_cas_object(cfg: FactoryConfig, sha256: str, preferred_vault: str = "media") -> Path | None:
    vaults = [preferred_vault, "data" if preferred_vault == "media" else "media"]
    for vault in vaults:
        candidate = object_path(cfg.objects_dir_for_vault(vault), sha256)
        if candidate.is_file():
            return candidate
    return None


def reconstruct_ui_art_from_registry(
    cfg: FactoryConfig,
    registry: dict[str, dict[str, Any]],
    out_dir: str | Path,
    *,
    verify: bool = False,
) -> dict[str, Any]:
    """Reconstruct UI art & loading screen files from CAS using effective SHA-256s."""
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    written_files = 0
    skipped_unchanged = 0
    overridden_count = 0
    missing_objects: list[str] = []
    files_written: list[str] = []

    for rel_path in sorted(registry):
        entry = registry[rel_path]
        rep_sha = str(entry.get("replacement_sha256") or "").strip().lower()
        src_sha = str(entry.get("source_sha256") or "").strip().lower()
        target_sha = rep_sha or src_sha
        if not is_valid_sha256(target_sha):
            continue
        is_overridden = bool(rep_sha and rep_sha != src_sha)
        if is_overridden:
            overridden_count += 1

        preferred_vault = str(
            (entry.get("replacement_vault") if rep_sha else None)
            or entry.get("vault")
            or classify_vault(rel_path, 0)
        )
        src_obj = _resolve_cas_object(cfg, target_sha, preferred_vault=preferred_vault)
        if src_obj is None:
            missing_objects.append(f"{rel_path} ({preferred_vault}:{target_sha})")
            continue

        norm_rel = normalize_ui_rel_path(rel_path)
        dst_file = out_path / Path(*norm_rel.split("/"))
        if dst_file.is_file() and sha256_file(dst_file) == target_sha:
            skipped_unchanged += 1
            files_written.append(str(dst_file))
            continue

        dst_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_obj, dst_file)
        if verify and sha256_file(dst_file) != target_sha:
            raise RuntimeError(f"Post-reconstruct verification failed for UI art {norm_rel}")
        written_files += 1
        files_written.append(str(dst_file))

    return {
        "entries_total": len(registry),
        "written_files": written_files,
        "skipped_unchanged": skipped_unchanged,
        "overridden_count": overridden_count,
        "missing_objects": missing_objects,
        "files_written": files_written,
    }


def summarize_ui_art_registry(registry: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Return category counts and override statistics for a UI art registry."""
    by_category: dict[str, int] = {cat: 0 for cat in UI_ART_CATEGORIES}
    overridden = 0
    for entry in registry.values():
        cat = str(entry.get("category") or "")
        if cat in by_category:
            by_category[cat] += 1
        if entry.get("is_overridden") or (
            entry.get("replacement_sha256") and entry.get("replacement_sha256") != entry.get("source_sha256")
        ):
            overridden += 1
    return {
        "total": len(registry),
        "overridden": overridden,
        "by_category": by_category,
    }


def _overrides_file_path(cfg: FactoryConfig, mod_id: str) -> Path:
    safe_mod = re.sub(r"[^A-Za-z0-9_.@-]+", "_", str(mod_id or "vanilla@m2tw").strip()) or "vanilla@m2tw"
    return cfg.data_vault / "ui_art" / f"{safe_mod}.overrides.json"


def load_ui_art_overrides(cfg: FactoryConfig, mod_id: str = "vanilla@m2tw") -> dict[str, dict[str, Any]]:
    """Load persisted UI art overrides for ``mod_id``."""
    p = _overrides_file_path(cfg, mod_id)
    if not p.is_file():
        return {}
    raw = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and isinstance(raw.get("overrides"), dict):
        return dict(raw["overrides"])
    if isinstance(raw, dict):
        return dict(raw)
    return {}


def save_ui_art_overrides(
    cfg: FactoryConfig,
    overrides: dict[str, dict[str, Any]],
    mod_id: str = "vanilla@m2tw",
) -> Path:
    """Persist UI art overrides for ``mod_id`` atomically."""
    p = _overrides_file_path(cfg, mod_id)
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema": "m2ex-ui-art-overrides/v1",
        "mod_id": mod_id,
        "overrides": dict(sorted(overrides.items(), key=lambda kv: kv[0].lower())),
    }
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(p)
    return p
