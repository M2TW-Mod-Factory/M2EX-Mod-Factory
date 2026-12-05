"""Stateless static-asset scanner producing `AssetIndexEntry` records."""

from __future__ import annotations

from pathlib import Path

from m2tw_core.cas import sha256_file
from m2tw_core.contracts import AssetIndexEntry, normalize_rel_path, resolve_case_insensitive

_AUDIO_EXTS = {".wav", ".mp3", ".ogg", ".idx", ".dat"}
_UI_EXTS = {".tga", ".dds", ".png"}


def scan_static_assets(mod_dir: Path | str, *, mod_id: str = "unknown") -> list[AssetIndexEntry]:
    """Scan static/opaque assets (`data/ui`, `data/sounds`, `data/world/maps`) into `AssetIndexEntry`."""
    root = Path(mod_dir).resolve()
    entries: list[AssetIndexEntry] = []

    scan_targets = (
        ("data/ui", "ui_image", _UI_EXTS),
        ("data/sounds", "audio", _AUDIO_EXTS),
        ("data/world/maps", "map", None),
    )
    for rel_dir, category, exts in scan_targets:
        target = resolve_case_insensitive(root, rel_dir)
        if not target or not target.is_dir():
            continue
        for f in sorted(target.rglob("*")):
            if not f.is_file():
                continue
            rel = normalize_rel_path(str(f.relative_to(root)))
            rel_low = rel.lower()
            # Exclude derived unit cards (#unit.tga / _info.tga) per ARCHITECTURE.md
            if category == "ui_image" and ("/units/" in rel_low or "/unit_info/" in rel_low):
                continue
            if exts is not None and f.suffix.lower() not in exts:
                continue
            digest = sha256_file(f)
            entries.append(
                AssetIndexEntry(
                    asset_id=digest,
                    category=category,
                    sub_type=f.suffix.lower().lstrip(".") or "bin",
                    sha256=digest,
                    provenance={"mod_id": mod_id, "rel_path": rel},
                    bindings={},
                    metadata={"size": f.stat().st_size},
                )
            )
    return entries
