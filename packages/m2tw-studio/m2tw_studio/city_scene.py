"""Tactical City 3D Scene builder parsing `.world`, `.worldpkgdesc`, and `descr_building_battle.txt`."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, db_path
from m2tw_indexer.parsers.building_battle import parse_descr_building_battle_text
from m2tw_indexer.parsers.settlement_world import parse_world_bytes, parse_worldpkgdesc_bytes
from m2tw_studio.city_assembler import (
    _extract_cas_candidates,
    _pick_building_for_slot,
    _resolve_building_cas,
    _resolve_cas_sha256,
)
from m2tw_studio.composer_service import read_media_blob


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


def _infer_role(cas_rel_path: str, slot_category: str = "", default_role: str = "prop") -> str:
    if slot_category:
        return slot_category.strip().lower()
    low = cas_rel_path.replace("\\", "/").lower()
    for kw, role in (
        ("wall", "wall"),
        ("gate", "gate"),
        ("tower", "tower"),
        ("keep", "keep"),
        ("citadel", "keep"),
        ("church", "church"),
        ("cathedral", "church"),
        ("mosque", "church"),
        ("market", "market"),
        ("barracks", "barracks"),
        ("terrain", "terrain"),
        ("ground", "terrain"),
        ("blockset", "block"),
    ):
        if kw in low:
            return role
    return default_role


def _norm_pos(pos: Any) -> list[float]:
    if isinstance(pos, (list, tuple)) and len(pos) >= 3:
        return [round(float(pos[0]), 6), round(float(pos[1]), 6), round(float(pos[2]), 6)]
    return [0.0, 0.0, 0.0]


def _norm_rot_y(rot: Any) -> float:
    if isinstance(rot, (list, tuple)) and len(rot) >= 2:
        return round(float(rot[1]), 6)
    if isinstance(rot, (int, float)):
        return round(float(rot), 6)
    return 0.0


def _resolve_db_world_by_path(conn: sqlite3.Connection | None, world_path: str) -> tuple[str, str]:
    if conn is None or not world_path:
        return "", ""
    norm = world_path.replace("\\", "/").strip().lower().lstrip("/")
    for op, pat in (("=", norm), ("LIKE", f"%/{norm}")):
        row = conn.execute(
            f"SELECT sha256, rel_path FROM files WHERE LOWER(REPLACE(rel_path, '\\', '/')) {op} ? LIMIT 1",
            (pat,),
        ).fetchone()
        if row:
            return str(row[0]), str(row[1])
    return "", ""


def _resolve_sibling_worldpkgdesc_bytes(
    cfg: FactoryConfig | None,
    conn: sqlite3.Connection | None,
    world_rel_path: str,
    world_disk_path: Path | None,
) -> bytes | None:
    if world_disk_path is not None:
        sib = world_disk_path.with_suffix(".worldpkgdesc")
        if sib.is_file():
            try:
                return sib.read_bytes()
            except OSError:
                pass
    if cfg is not None and conn is not None and world_rel_path:
        pkg_rel = str(Path(world_rel_path).with_suffix(".worldpkgdesc")).replace("\\", "/").lower()
        row = conn.execute(
            "SELECT sha256 FROM files WHERE LOWER(REPLACE(rel_path, '\\', '/')) = ? LIMIT 1",
            (pkg_rel,),
        ).fetchone()
        if row and row[0]:
            try:
                return read_media_blob(cfg, str(row[0]))
            except Exception:
                return None
    return None


def build_city_scene(
    *,
    cfg: FactoryConfig | None = None,
    conn: sqlite3.Connection | None = None,
    world_sha: str = "",
    world_path: str | Path | None = None,
    world: bytes | dict[str, Any] | None = None,
    worldpkgdesc_path: str | Path | None = None,
    worldpkgdesc: bytes | dict[str, Any] | None = None,
    building_battle_path: str | Path | None = None,
    building_battle_text: str | None = None,
    culture: str = "",
    buildings: list[str] | None = None,
) -> dict[str, Any]:
    """Parse settlement layout files into a structured 3D scene list with graceful fallback.

    Each entry in ``scene`` has the shape:
    ``{cas_rel_path, sha256, pos: [x, y, z], rot_y, scale, role, ...}``.
    Optional files (``.worldpkgdesc``, ``descr_building_battle.txt``, or even ``.world``)
    are handled gracefully without raising when absent.
    """
    warnings: list[str] = []
    errors: list[str] = []
    own_conn = False
    if conn is None and cfg is not None:
        conn = _open_readonly_db(cfg)
        own_conn = conn is not None

    try:
        resolved_world_sha = (world_sha or "").strip().lower()
        resolved_world_rel = ""
        world_disk_path: Path | None = None

        # 1. Load `.world` source (bytes/dict, SHA-256 in vault, or disk/DB path).
        world_raw: bytes | dict[str, Any] | None = world
        if world_raw is None and resolved_world_sha:
            if conn is not None:
                row = conn.execute(
                    "SELECT rel_path FROM files WHERE sha256 = ? LIMIT 1",
                    (resolved_world_sha,),
                ).fetchone()
                if row and row[0]:
                    resolved_world_rel = str(row[0])
            if cfg is not None:
                try:
                    world_raw = read_media_blob(cfg, resolved_world_sha)
                except Exception as exc:
                    warnings.append(f"missing_world_blob:{resolved_world_sha}:{exc}")
            else:
                warnings.append(f"no_config_for_world_sha:{resolved_world_sha}")
        elif world_raw is None and world_path is not None:
            wp = Path(world_path)
            if wp.is_file():
                world_disk_path = wp
                resolved_world_rel = str(wp).replace("\\", "/")
                try:
                    world_raw = wp.read_bytes()
                except OSError as exc:
                    warnings.append(f"unreadable_world_file:{wp}:{exc}")
            else:
                db_sha, db_rel = _resolve_db_world_by_path(conn, str(world_path))
                if db_sha and cfg is not None:
                    resolved_world_sha = db_sha
                    resolved_world_rel = db_rel
                    try:
                        world_raw = read_media_blob(cfg, db_sha)
                    except Exception as exc:
                        warnings.append(f"missing_world_blob:{db_sha}:{exc}")
                else:
                    warnings.append(f"missing_optional_world:{world_path}")

        world_doc: dict[str, Any] = {}
        if isinstance(world_raw, (bytes, bytearray)):
            world_doc = parse_world_bytes(bytes(world_raw), rel_path=resolved_world_rel)
            if not world_doc.get("valid"):
                errors.append(f"world:{world_doc.get('error', 'invalid')}")
        elif isinstance(world_raw, dict):
            world_doc = world_raw

        # 2. Load optional `.worldpkgdesc` (bytes/dict, explicit path, or sibling).
        pkg_raw: bytes | dict[str, Any] | None = worldpkgdesc
        if pkg_raw is None and worldpkgdesc_path is not None:
            pp = Path(worldpkgdesc_path)
            if pp.is_file():
                try:
                    pkg_raw = pp.read_bytes()
                except OSError as exc:
                    warnings.append(f"unreadable_worldpkgdesc:{pp}:{exc}")
            else:
                warnings.append(f"missing_optional_worldpkgdesc:{worldpkgdesc_path}")
        if pkg_raw is None and (resolved_world_rel or world_disk_path is not None):
            pkg_raw = _resolve_sibling_worldpkgdesc_bytes(cfg, conn, resolved_world_rel, world_disk_path)

        pkg_doc: dict[str, Any] = {}
        if isinstance(pkg_raw, (bytes, bytearray)):
            pkg_doc = parse_worldpkgdesc_bytes(bytes(pkg_raw))
            if not pkg_doc.get("valid"):
                warnings.append(f"worldpkgdesc:{pkg_doc.get('error', 'invalid')}")
        elif isinstance(pkg_raw, dict):
            pkg_doc = pkg_raw

        eff_culture = (culture or pkg_doc.get("culture") or "").strip().lower()
        if not eff_culture and resolved_world_rel:
            parts = resolved_world_rel.replace("\\", "/").split("/")
            if len(parts) > 3 and parts[0].lower() == "data" and parts[1].lower() == "settlements":
                eff_culture = parts[2].lower()

        # 3. Load `building_battle` and `edb` docs (DB + optional `descr_building_battle.txt`).
        battle_docs = _load_config_records(conn, "building_battle")
        edb_docs = _load_config_records(conn, "edb")

        bb_text = building_battle_text
        if bb_text is None and building_battle_path is not None:
            bp = Path(building_battle_path)
            if bp.is_file():
                try:
                    bb_text = bp.read_text(encoding="utf-8", errors="replace")
                except OSError as exc:
                    warnings.append(f"unreadable_building_battle:{bp}:{exc}")
            else:
                warnings.append(f"missing_optional_building_battle:{building_battle_path}")
        if bb_text:
            parsed_bb = parse_descr_building_battle_text(bb_text)
            battle_docs.update(parsed_bb)

        if buildings is not None:
            available_keys = [b.strip().lower() for b in buildings if b and b.strip()]
        else:
            seen_keys: set[str] = set()
            available_keys = []
            for k in list(battle_docs.keys()) + list(edb_docs.keys()):
                if k not in seen_keys:
                    seen_keys.add(k)
                    available_keys.append(k)

        scene: list[dict[str, Any]] = []
        unmatched_slots: list[dict[str, Any]] = []
        seen_cas_positions: set[tuple[str, tuple[float, float, float]]] = set()

        def _append_item(
            *,
            cas_rel_path: str,
            sha256: str,
            pos: list[float],
            rot_y: float,
            scale: float,
            role: str,
            building_key: str = "",
            slot_category: str = "",
            slot_size: str = "",
            source: str = "",
        ) -> None:
            norm_rel = cas_rel_path.replace("\\", "/").strip()
            scene.append({
                "cas_rel_path": norm_rel,
                "sha256": sha256,
                "pos": pos,
                "rot_y": rot_y,
                "scale": scale,
                "role": role,
                "building_key": building_key,
                "slot_category": slot_category,
                "slot_size": slot_size,
                "source": source,
            })
            if norm_rel:
                seen_cas_positions.add((norm_rel.lower(), (pos[0], pos[1], pos[2])))

        # 4a. Direct `.cas` placements embedded in `.world` transforms.
        for xf in world_doc.get("transforms") or []:
            if xf.get("kind") != "cas_prop":
                continue
            cas_ref = str(xf.get("ref", "")).strip()
            if not cas_ref:
                continue
            cas_sha, db_rel = _resolve_cas_sha256(conn, cas_ref)
            pos = _norm_pos(xf.get("position"))
            rot_y = _norm_rot_y(xf.get("rotation"))
            scale = float(xf.get("scale", 1.0) or 1.0)
            b_key = Path(cas_ref).stem.lower()
            slot_cat = str(xf.get("category") or "")
            eff_rel = db_rel or cas_ref
            _append_item(
                cas_rel_path=eff_rel,
                sha256=cas_sha,
                pos=pos,
                rot_y=rot_y,
                scale=scale,
                role=_infer_role(eff_rel, slot_cat, "prop"),
                building_key=b_key,
                slot_category=slot_cat,
                slot_size=str(xf.get("size") or ""),
                source="world_cas",
            )

        # 4b. Unplaced `.cas` references in `.world` (fallback when no transform was adjacent).
        seen_cas_rels = {item["cas_rel_path"].lower() for item in scene if item["cas_rel_path"]}
        for cas_ref in world_doc.get("cas_refs") or []:
            norm_ref = str(cas_ref).replace("\\", "/").strip()
            if not norm_ref or norm_ref.lower() in seen_cas_rels:
                continue
            cas_sha, db_rel = _resolve_cas_sha256(conn, norm_ref)
            eff_rel = db_rel or norm_ref
            if eff_rel.lower() in seen_cas_rels:
                continue
            seen_cas_rels.add(eff_rel.lower())
            _append_item(
                cas_rel_path=eff_rel,
                sha256=cas_sha,
                pos=[0.0, 0.0, 0.0],
                rot_y=0.0,
                scale=1.0,
                role=_infer_role(eff_rel, default_role="block"),
                building_key=Path(eff_rel).stem.lower(),
                source="world_cas_ref",
            )

        # 4c. Match `TechTreeSlot`s from `.world` against `building_battle` + `edb` + `.cas`.
        slots = list(world_doc.get("building_slots") or [])
        used_keys: set[str] = set()
        for slot in slots:
            slot_cat = str(slot.get("category") or "")
            slot_size = str(slot.get("size") or "")
            pos = _norm_pos(slot.get("position"))
            rot_y = _norm_rot_y(slot.get("rotation"))
            b_key = _pick_building_for_slot(slot_cat, available_keys, used_keys)
            if not b_key:
                unmatched_slots.append({
                    "category": slot_cat,
                    "size": slot_size,
                    "pos": pos,
                    "rot_y": rot_y,
                    "reason": "no_matching_building_key",
                })
                continue

            used_keys.add(b_key)
            cas_sha, cas_path = _resolve_building_cas(conn, b_key, battle_docs, edb_docs, eff_culture)
            if not cas_path:
                cands = _extract_cas_candidates(b_key, battle_docs, edb_docs, eff_culture)
                cas_path = cands[0] if cands else ""
            if not cas_path and not cas_sha:
                unmatched_slots.append({
                    "category": slot_cat,
                    "size": slot_size,
                    "pos": pos,
                    "rot_y": rot_y,
                    "building_key": b_key,
                    "reason": "no_cas_resolved",
                })
                continue

            _append_item(
                cas_rel_path=cas_path,
                sha256=cas_sha,
                pos=pos,
                rot_y=rot_y,
                scale=1.0,
                role=_infer_role(cas_path, slot_cat, "building"),
                building_key=b_key,
                slot_category=slot_cat,
                slot_size=slot_size,
                source="tech_tree_slot",
            )

        # 4d. Graceful fallback: if `.world` was absent/empty but `buildings` or `descr_building_battle.txt`
        # supplied block placements, lay them out on a grid so the viewport still has a previewable scene.
        if not world_doc and (buildings is not None or bb_text):
            fallback_keys = available_keys[:32]
            for idx, b_key in enumerate(fallback_keys):
                cas_sha, cas_path = _resolve_building_cas(conn, b_key, battle_docs, edb_docs, eff_culture)
                if not cas_path:
                    cands = _extract_cas_candidates(b_key, battle_docs, edb_docs, eff_culture)
                    cas_path = cands[0] if cands else ""
                if not cas_path and not cas_sha:
                    continue
                col = idx % 4
                row_idx = idx // 4
                _append_item(
                    cas_rel_path=cas_path,
                    sha256=cas_sha,
                    pos=[float(col * 40.0), 0.0, float(row_idx * 40.0)],
                    rot_y=0.0,
                    scale=1.0,
                    role=_infer_role(cas_path, default_role="building"),
                    building_key=b_key,
                    source="building_battle",
                )

        if not world_doc and not scene:
            warnings.append("no_world_or_scene_placements")

        return {
            "settlement": {
                "name": pkg_doc.get("name") or (Path(resolved_world_rel).stem if resolved_world_rel else ""),
                "category": pkg_doc.get("category", ""),
                "culture": eff_culture,
                "size": pkg_doc.get("size", ""),
                "type": pkg_doc.get("type", ""),
                "world_path": pkg_doc.get("world_path") or resolved_world_rel,
                "world_sha256": resolved_world_sha,
            },
            "scene": scene,
            "scene_count": len(scene),
            "slot_count": len(slots),
            "unmatched_slots": unmatched_slots,
            "warnings": warnings,
            "errors": errors,
        }
    finally:
        if own_conn and conn is not None:
            conn.close()


def get_city_scene(
    cfg: FactoryConfig,
    *,
    world_sha: str = "",
    world_path: str = "",
    culture: str = "",
    buildings: list[str] | None = None,
) -> dict[str, Any]:
    """Load a tactical city 3D scene from `factory.db` / `media_vault` with graceful fallback."""
    return build_city_scene(
        cfg=cfg,
        world_sha=world_sha,
        world_path=world_path or None,
        culture=culture,
        buildings=buildings,
    )
