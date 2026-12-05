"""Tactical City 3D Assembler combining `.world`/`.worldpkgdesc`, `config_records`, and `.cas` meshes."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, db_path
from m2tw_indexer.parsers.settlement_world import parse_world_bytes, parse_worldpkgdesc_bytes
from m2tw_mesh.cas_mesh import parse_cas_static_bytes
from m2tw_studio.composer_service import read_media_blob

_SLOT_CATEGORY_HINTS: dict[str, tuple[str, ...]] = {
    "church": ("church", "abbey", "cathedral", "chapel", "temple", "mosque", "minaret"),
    "smithy": ("smith", "armourer", "armoury", "blacksmith", "foundry", "forge"),
    "market": ("market", "trader", "merchant", "bank", "exchange", "fair"),
    "tavern": ("tavern", "inn", "brothel", "alehouse"),
    "guild": ("guild", "chapter", "lodge"),
    "cultural_building_large": ("palace", "academy", "university", "town_hall", "civic", "art", "library"),
    "cultural_building_small": ("art", "school", "clinic", "hospital", "well", "shrine"),
    "generic": (),
}


def _open_readonly_db(cfg: FactoryConfig | None) -> sqlite3.Connection | None:
    if cfg is None or not db_path(cfg).is_file():
        return None
    try:
        return connect(config=cfg, readonly=True)
    except Exception:
        return None


def _load_config_records(conn: sqlite3.Connection | None, kind: str) -> dict[str, dict[str, Any]]:
    if conn is None:
        return {}
    records: dict[str, dict[str, Any]] = {}
    rows = conn.execute(
        "SELECT record_key, doc_json FROM config_records WHERE kind = ? ORDER BY record_key",
        (kind,),
    ).fetchall()
    for row in rows:
        key = str(row[0])
        try:
            doc = json.loads(row[1])
        except Exception:
            continue
        if isinstance(doc, dict):
            records[key.lower()] = doc
    return records


def _resolve_cas_sha256(conn: sqlite3.Connection | None, cas_ref: str) -> tuple[str, str]:
    """Resolve a `.cas` relative path or filename to `(sha256, rel_path)` via `files`."""
    if conn is None or not cas_ref:
        return "", ""
    norm = cas_ref.replace("\\", "/").strip().lower().lstrip("/")
    stem = Path(norm).name
    for op, pat in (
        ("=", norm),
        ("LIKE", f"%/{norm}"),
        ("LIKE", f"%/{stem}"),
    ):
        row = conn.execute(
            f"SELECT sha256, rel_path FROM files WHERE LOWER(REPLACE(rel_path, '\\', '/')) {op} ? LIMIT 1",
            (pat,),
        ).fetchone()
        if row:
            return str(row[0]), str(row[1])
    return "", ""


def _extract_cas_candidates(
    building_key: str,
    battle_docs: dict[str, dict[str, Any]],
    edb_docs: dict[str, dict[str, Any]],
    culture: str,
) -> list[str]:
    """Collect candidate `.cas` paths for a building key from `building_battle` and `edb`."""
    key_low = building_key.strip().lower()
    candidates: list[str] = []
    seen: set[str] = set()

    def _add(val: Any) -> None:
        if isinstance(val, str) and ".cas" in val.lower():
            norm = val.replace("\\", "/").strip()
            if norm.lower() not in seen:
                seen.add(norm.lower())
                candidates.append(norm)

    bdoc = battle_docs.get(key_low)
    if bdoc is None:
        # Check if `building_key` is a level name inside an EDB building.
        for parent_key, edoc in edb_docs.items():
            levels = edoc.get("levels") or {}
            if key_low in {str(k).lower() for k in levels}:
                bdoc = battle_docs.get(parent_key)
                if bdoc is not None:
                    break

    if bdoc is not None:
        cult_low = culture.strip().lower()
        cultures_map = bdoc.get("cultures") or {}
        if cult_low and isinstance(cultures_map.get(cult_low), dict):
            c_doc = cultures_map[cult_low]
            for cp in c_doc.get("cas_paths") or []:
                _add(cp)
            _add(c_doc.get("item"))
        for cp in bdoc.get("cas_paths") or []:
            _add(cp)
        for item in bdoc.get("items") or []:
            _add(item)
        for lvl in bdoc.get("levels") or []:
            if isinstance(lvl, dict):
                for cp in lvl.get("cas_paths") or []:
                    _add(cp)
                _add(lvl.get("item"))

    return candidates


def _resolve_building_cas(
    conn: sqlite3.Connection | None,
    building_key: str,
    battle_docs: dict[str, dict[str, Any]],
    edb_docs: dict[str, dict[str, Any]],
    culture: str,
) -> tuple[str, str]:
    """Resolve `(cas_sha256, cas_path)` for a building key."""
    for cand in _extract_cas_candidates(building_key, battle_docs, edb_docs, culture):
        sha, rel_path = _resolve_cas_sha256(conn, cand)
        if sha:
            return sha, rel_path

    if conn is not None and building_key:
        key_low = building_key.strip().lower()
        row = conn.execute(
            "SELECT sha256, rel_path FROM files "
            "WHERE LOWER(rel_path) LIKE '%.cas' AND LOWER(rel_path) LIKE ? LIMIT 1",
            (f"%{key_low}%",),
        ).fetchone()
        if row:
            return str(row[0]), str(row[1])
    return "", ""


def _pick_building_for_slot(
    slot_category: str,
    available_keys: list[str],
    used_keys: set[str],
) -> str:
    """Select the best matching `building_key` for a `TechTreeSlot` category."""
    cat_low = slot_category.strip().lower()
    hints = _SLOT_CATEGORY_HINTS.get(cat_low, (cat_low,) if cat_low else ())

    # Prefer unused keys matching hints, then any key matching hints.
    for allow_reuse in (False, True):
        for hint in hints:
            for key in available_keys:
                if not allow_reuse and key in used_keys:
                    continue
                if hint in key.lower():
                    return key

    # Fallback for generic/unmatched categories: pick first unused available key.
    for key in available_keys:
        if key not in used_keys:
            return key
    return available_keys[0] if available_keys else ""


def _inspect_cas_mesh(
    cfg: FactoryConfig | None,
    cas_sha256: str,
    *,
    include_geometry: bool = False,
) -> dict[str, Any]:
    """Read a `.cas` blob and decode it via `parse_cas_static_bytes`."""
    empty = {
        "mesh_valid": False,
        "vertex_count": 0,
        "tri_count": 0,
        "bounds": {"min": [0.0, 0.0, 0.0], "max": [0.0, 0.0, 0.0], "center": [0.0, 0.0, 0.0], "radius": 0.25},
        "texture_refs": [],
    }
    if cfg is None or len(cas_sha256) != 64:
        return empty
    try:
        raw = read_media_blob(cfg, cas_sha256)
    except Exception:
        return empty
    decoded = parse_cas_static_bytes(raw)
    result: dict[str, Any] = {
        "mesh_valid": bool(decoded.get("valid")),
        "vertex_count": int(decoded.get("vertex_count", 0)),
        "tri_count": int(decoded.get("tri_count", 0)),
        "bounds": decoded.get("bounds") or empty["bounds"],
        "texture_refs": list(decoded.get("texture_refs") or []),
    }
    if include_geometry:
        result["mesh"] = decoded
    return result


def assemble_tactical_city(
    *,
    cfg: FactoryConfig | None = None,
    conn: sqlite3.Connection | None = None,
    worldpkgdesc: bytes | dict[str, Any] | None = None,
    world: bytes | dict[str, Any] | None = None,
    culture: str = "",
    buildings: list[str] | None = None,
    include_geometry: bool = False,
) -> dict[str, Any]:
    """Assemble a tactical city 3D placement list from `.world`/`.worldpkgdesc`, `config_records`, and `.cas` meshes."""
    errors: list[str] = []
    own_conn = False
    if conn is None and cfg is not None:
        conn = _open_readonly_db(cfg)
        own_conn = conn is not None

    try:
        pkg_doc: dict[str, Any] = {}
        if isinstance(worldpkgdesc, (bytes, bytearray)):
            pkg_doc = parse_worldpkgdesc_bytes(bytes(worldpkgdesc))
            if not pkg_doc.get("valid"):
                errors.append(f"worldpkgdesc:{pkg_doc.get('error', 'invalid')}")
        elif isinstance(worldpkgdesc, dict):
            pkg_doc = worldpkgdesc

        world_doc: dict[str, Any] = {}
        if isinstance(world, (bytes, bytearray)):
            world_doc = parse_world_bytes(bytes(world))
            if not world_doc.get("valid"):
                errors.append(f"world:{world_doc.get('error', 'invalid')}")
        elif isinstance(world, dict):
            world_doc = world

        eff_culture = (culture or pkg_doc.get("culture") or "").strip().lower()
        battle_docs = _load_config_records(conn, "building_battle")
        edb_docs = _load_config_records(conn, "edb")

        if buildings is not None:
            available_keys = [b.strip().lower() for b in buildings if b and b.strip()]
        else:
            seen_keys: set[str] = set()
            available_keys = []
            for k in list(battle_docs.keys()) + list(edb_docs.keys()):
                if k not in seen_keys:
                    seen_keys.add(k)
                    available_keys.append(k)

        placements: list[dict[str, Any]] = []
        unmatched_slots: list[dict[str, Any]] = []
        mesh_cache: dict[str, dict[str, Any]] = {}

        def _get_mesh_info(sha: str) -> dict[str, Any]:
            if sha and sha in mesh_cache:
                return mesh_cache[sha]
            info = _inspect_cas_mesh(cfg, sha, include_geometry=include_geometry)
            if sha:
                mesh_cache[sha] = info
            return info

        # 1. Direct `.cas` placements embedded in `.world` (if any).
        for xf in world_doc.get("transforms") or []:
            if xf.get("kind") != "cas_prop":
                continue
            cas_ref = str(xf.get("ref", ""))
            cas_sha, cas_path = _resolve_cas_sha256(conn, cas_ref)
            b_key = Path(cas_ref).stem.lower()
            mesh_info = _get_mesh_info(cas_sha)
            placements.append({
                "building_key": b_key,
                "cas_sha256": cas_sha,
                "cas_path": cas_path or cas_ref,
                "position": list(xf.get("position") or [0.0, 0.0, 0.0]),
                "rotation": list(xf.get("rotation") or [0.0, 0.0, 0.0]),
                "slot_category": str(xf.get("category") or ""),
                "slot_size": str(xf.get("size") or ""),
                "source": "world_cas",
                **mesh_info,
            })

        # 2. Match `TechTreeSlot`s from `.world` against `building_battle` + `edb` + `.cas`.
        slots = list(world_doc.get("building_slots") or [])
        used_keys: set[str] = set()
        for slot in slots:
            slot_cat = str(slot.get("category") or "")
            slot_size = str(slot.get("size") or "")
            b_key = _pick_building_for_slot(slot_cat, available_keys, used_keys)
            if not b_key:
                unmatched_slots.append({
                    "category": slot_cat,
                    "size": slot_size,
                    "position": list(slot.get("position") or [0.0, 0.0, 0.0]),
                    "rotation": list(slot.get("rotation") or [0.0, 0.0, 0.0]),
                    "reason": "no_matching_building_key",
                })
                continue

            used_keys.add(b_key)
            cas_sha, cas_path = _resolve_building_cas(conn, b_key, battle_docs, edb_docs, eff_culture)
            mesh_info = _get_mesh_info(cas_sha)
            placements.append({
                "building_key": b_key,
                "cas_sha256": cas_sha,
                "cas_path": cas_path,
                "position": list(slot.get("position") or [0.0, 0.0, 0.0]),
                "rotation": list(slot.get("rotation") or [0.0, 0.0, 0.0]),
                "slot_category": slot_cat,
                "slot_size": slot_size,
                "source": "tech_tree_slot",
                **mesh_info,
            })

        return {
            "settlement": {
                "name": pkg_doc.get("name", ""),
                "category": pkg_doc.get("category", ""),
                "culture": eff_culture,
                "size": pkg_doc.get("size", ""),
                "type": pkg_doc.get("type", ""),
                "world_path": pkg_doc.get("world_path", ""),
            },
            "slot_count": len(slots),
            "placement_count": len(placements),
            "placements": placements,
            "unmatched_slots": unmatched_slots,
            "errors": errors,
        }
    finally:
        if own_conn and conn is not None:
            conn.close()


def list_settlement_worlds(cfg: FactoryConfig, *, culture: str = "", limit: int = 100) -> list[dict[str, Any]]:
    """List tactical settlement `.world` files (excluding ambient settlements) from `factory.db`."""
    conn = _open_readonly_db(cfg)
    if conn is None:
        return []
    try:
        rows = conn.execute(
            """
            SELECT f.sha256, f.rel_path, f.mod_id
            FROM files f
            JOIN blobs b ON f.sha256 = b.sha256
            WHERE LOWER(f.rel_path) LIKE 'data/settlements/%.world'
              AND LOWER(f.rel_path) NOT LIKE '%ambient%'
            ORDER BY LOWER(f.rel_path)
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        out: list[dict[str, Any]] = []
        cult_filter = culture.strip().lower()
        for sha, rel_path, mod_id in rows:
            parts = rel_path.replace("\\", "/").split("/")
            cult_guess = parts[2].lower() if len(parts) > 3 else ""
            if cult_filter and cult_filter not in cult_guess:
                continue
            out.append({
                "world_sha256": sha,
                "rel_path": rel_path,
                "name": Path(rel_path).stem,
                "culture": cult_guess,
                "mod_id": mod_id,
            })
        return out
    finally:
        conn.close()


def assemble_settlement_city(
    cfg: FactoryConfig,
    world_sha: str,
    *,
    culture: str = "",
    include_geometry: bool = True,
) -> dict[str, Any]:
    """Load a `.world` (and sibling `.worldpkgdesc` if present) by SHA-256 and assemble 3D city."""
    world_bytes = read_media_blob(cfg, world_sha)
    pkg_bytes: bytes | None = None
    conn = _open_readonly_db(cfg)
    try:
        if conn is not None:
            row = conn.execute(
                "SELECT rel_path FROM files WHERE sha256 = ? LIMIT 1",
                (world_sha,),
            ).fetchone()
            if row and row[0]:
                pkg_rel = str(Path(row[0]).with_suffix(".worldpkgdesc")).replace("\\", "/").lower()
                prow = conn.execute(
                    "SELECT sha256 FROM files WHERE LOWER(REPLACE(rel_path, '\\', '/')) = ? LIMIT 1",
                    (pkg_rel,),
                ).fetchone()
                if prow:
                    pkg_bytes = read_media_blob(cfg, prow[0])
        return assemble_tactical_city(
            cfg=cfg,
            conn=conn,
            worldpkgdesc=pkg_bytes,
            world=world_bytes,
            culture=culture,
            include_geometry=include_geometry,
        )
    finally:
        if conn is not None:
            conn.close()
