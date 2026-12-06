"""Harvest vanilla + 4 Kingdoms DLC `.mesh` / `.texture` / `.cas` assets from official `.pack`
archives into `asset-vault/objects/` and update official indexes.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, rebuild_db
from m2tw_indexer.parsers.packfile import list_pack_entries, read_pack_entry_bytes
from m2tw_mesh.cas_idx import iter_pack_anim_entries, iter_skeleton_dat_entries

OFFICIAL_PACK_MAP: dict[str, str] = {
    "vanilla@m2tw": "packs",
    "kingdoms_americas@official": "mods/americas/packs",
    "kingdoms_british_isles@official": "mods/british_isles/packs",
    "kingdoms_crusades@official": "mods/crusades/packs",
    "kingdoms_teutonic@official": "mods/teutonic/packs",
}


def _has_blob(cfg: FactoryConfig, sha: str) -> bool:
    for root in (cfg.media_objects_dir, cfg.data_objects_dir):
        p = object_path(root, sha)
        if p.is_file() or p.with_suffix(".gz").is_file():
            return True
    return False


def harvest_official_packs(
    cfg: FactoryConfig,
    *,
    kinds: tuple[str, ...] = ("mesh", "texture"),
    scope: str = "referenced",
    dry_run: bool = False,
    rebuild: bool = False,
) -> dict[str, Any]:
    """Extract missing official `.mesh`/`.texture`/`.cas` assets from Steam `.pack` files.

    - `scope="referenced"`: only extracts assets whose `sha256` (or `rel_path`) appears in
      already-ingested official indexes and is missing from `asset-vault`.
    - `scope="all"`: extracts every matching asset inside `data_*.pack` across vanilla + 4 DLCs.
    """
    game_root = Path(cfg.game_root) if cfg.game_root else None
    if not game_root or not game_root.is_dir():
        raise FileNotFoundError(f"game_root directory not found: {cfg.game_root}")

    exts = tuple(f".{k.lstrip('.').lower()}" for k in kinds)

    # Collect referenced official paths/shas when scope == "referenced"
    ref_paths: dict[str, set[str]] = {}
    for mod_id in OFFICIAL_PACK_MAP:
        idx_p = cfg.indexes_dir / f"{mod_id}.json"
        if not idx_p.is_file():
            continue
        idx = json.loads(idx_p.read_text(encoding="utf-8"))
        paths_set: set[str] = set()
        for rel, meta in idx.get("files", {}).items():
            low = rel.replace("\\", "/").lstrip("/").lower()
            if not low.endswith(exts):
                continue
            sha = meta.get("sha256", "")
            if sha and _has_blob(cfg, sha):
                continue
            paths_set.add(low)
        ref_paths[mod_id] = paths_set

    per_mod: dict[str, dict[str, int]] = {}
    total_extracted = 0
    total_already = 0
    total_bytes = 0

    for mod_id, pack_sub in OFFICIAL_PACK_MAP.items():
        pack_dir = game_root / pack_sub
        plist = sorted(pack_dir.glob("data_*.pack")) if pack_dir.is_dir() else []
        idx_path = cfg.indexes_dir / f"{mod_id}.json"
        idx_doc = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.is_file() else None
        idx_files = idx_doc.get("files", {}) if idx_doc else {}
        idx_lower = {k.replace("\\", "/").lstrip("/").lower(): k for k in idx_files}

        mod_new = 0
        mod_bytes = 0
        mod_skip = 0
        wanted_set = ref_paths.get(mod_id, set())

        for pack_path in plist:
            entries = list_pack_entries(pack_path)
            wanted = []
            for e in entries:
                low = e.rel_path.replace("\\", "/").lstrip("/").lower()
                if not low.endswith(exts):
                    continue
                if scope == "referenced" and wanted_set and low not in wanted_set:
                    continue
                wanted.append((e, low))
            if not wanted:
                continue

            with pack_path.open("rb") as fp:
                for e, low in wanted:
                    if dry_run:
                        mod_new += 1
                        mod_bytes += int(getattr(e, "uncompressed_size", getattr(e, "compressed_size", 0)))
                        continue
                    raw = read_pack_entry_bytes(fp, e)
                    sha = hashlib.sha256(raw).hexdigest()
                    if _has_blob(cfg, sha):
                        mod_skip += 1
                    else:
                        dst = object_path(cfg.media_objects_dir, sha)
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        dst.write_bytes(raw)
                        mod_new += 1
                        mod_bytes += len(raw)
                    if idx_doc is not None:
                        orig_key = idx_lower.get(low, low)
                        idx_files[orig_key] = {"vault": "media", "sha256": sha, "size": len(raw)}

        if not dry_run and idx_doc is not None and mod_new > 0:
            idx_path.write_text(json.dumps(idx_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        per_mod[mod_id] = {"extracted": mod_new, "skipped_existing": mod_skip, "bytes": mod_bytes}
        total_extracted += mod_new
        total_already += mod_skip
        total_bytes += mod_bytes

    db_stats = rebuild_db(cfg) if (rebuild and not dry_run) else None
    return {
        "dry_run": dry_run,
        "scope": scope,
        "kinds": list(kinds),
        "total_extracted": total_extracted,
        "total_skipped_existing": total_already,
        "total_mb": round(total_bytes / (1024 * 1024), 2),
        "per_mod": per_mod,
        "db_stats": db_stats,
    }


def import_animation_dir(
    cfg: FactoryConfig,
    anim_dir: Path,
    *,
    mod_id: str = "vanilla@m2tw",
) -> dict[str, Any]:
    """Unpack `skeletons.idx`+`skeletons.dat` and `pack.idx`+`pack.dat` into `asset-vault` & DB."""
    entries: list[tuple[str, bytes]] = []
    skel_idx = anim_dir / "skeletons.idx"
    skel_dat = anim_dir / "skeletons.dat"
    skel_count = 0
    if skel_idx.is_file() and skel_dat.is_file():
        for name, raw in iter_skeleton_dat_entries(skel_idx.read_bytes(), skel_dat.read_bytes()):
            entries.append((f"data/animations/_skeletons/{name.lower()}.cas", raw))
            skel_count += 1

    pack_idx = anim_dir / "pack.idx"
    pack_dat = anim_dir / "pack.dat"
    anim_count = 0
    if pack_idx.is_file() and pack_dat.is_file():
        for rel, raw in iter_pack_anim_entries(pack_idx.read_bytes(), pack_dat.read_bytes()):
            norm = rel.replace("\\", "/").lstrip("/").lower()
            if not norm.startswith("data/animations/") and not norm.startswith("mods/"):
                norm = f"data/animations/{norm}"
            entries.append((norm, raw))
            anim_count += 1

    if not entries:
        raise ValueError("No valid skeleton or animation entries found in uploaded files")

    idx_path = cfg.indexes_dir / f"{mod_id}.json"
    idx_doc = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.is_file() else None
    idx_files = idx_doc.get("files", {}) if idx_doc else None

    conn = connect(config=cfg)
    conn.execute(
        "INSERT OR IGNORE INTO mods(mod_id, engine, name, official_base) VALUES (?, 'm2tw', ?, 1)",
        (mod_id, mod_id),
    )

    new_blobs = 0
    skipped_blobs = 0
    total_bytes = 0
    for rel_path, raw in entries:
        sha = hashlib.sha256(raw).hexdigest()
        total_bytes += len(raw)
        if _has_blob(cfg, sha):
            skipped_blobs += 1
        else:
            dst = object_path(cfg.media_objects_dir, sha)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(raw)
            new_blobs += 1
        conn.execute(
            "INSERT OR IGNORE INTO blobs(sha256, vault, size) VALUES (?, 'media', ?)",
            (sha, len(raw)),
        )
        conn.execute(
            "INSERT OR REPLACE INTO files(mod_id, rel_path, sha256) VALUES (?, ?, ?)",
            (mod_id, rel_path, sha),
        )
        if idx_files is not None:
            idx_files[rel_path] = {"vault": "media", "sha256": sha, "size": len(raw)}

    conn.commit()
    if idx_doc is not None:
        idx_path.write_text(json.dumps(idx_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return {
        "ok": True,
        "mod_id": mod_id,
        "skeletons_extracted": skel_count,
        "animations_extracted": anim_count,
        "new_blobs": new_blobs,
        "skipped_existing": skipped_blobs,
        "total_mb": round(total_bytes / (1024 * 1024), 2),
    }
