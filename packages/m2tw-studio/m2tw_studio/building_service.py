"""Pure Python atomic service functions for the Building Editor (`🏛 建築工坊`)."""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, db_path
from m2tw_indexer.parsers.edb import serialize_edb_building
from m2tw_mesh.cas_mesh import parse_cas_static_bytes
from m2tw_mesh.navmesh_math import analyze_cas_navmesh
from m2tw_studio.building_checker import check_city_placements
from m2tw_studio.city_assembler import assemble_settlement_city
from m2tw_studio.composer_service import read_media_blob

_BUILDING_REQ_RE = re.compile(r"building_present(?:_min_level)?\s+([A-Za-z0-9_]+)", re.IGNORECASE)
_M2EX_COST_KEYS = ("convert_cost", "downgrade_cost", "sidegrade_cost", "dismantle_cost")
_M2EX_ALL_KEYS = _M2EX_COST_KEYS + ("convert_to", "religion")
_VALID_SETTLEMENT_TYPES = {"city", "castle"}


def _open_db(cfg: FactoryConfig) -> sqlite3.Connection | None:
    """Open `factory.db` in read-only mode if it exists on disk."""
    if not db_path(cfg).is_file():
        return None
    try:
        return connect(config=cfg, readonly=True)
    except Exception:
        return None


def _safe_num(val: Any) -> float | int | None:
    """Parse a numeric scalar (int or float) while rejecting booleans and empty values."""
    if isinstance(val, bool) or val is None:
        return None
    if isinstance(val, (int, float)):
        return val
    s = str(val).strip()
    if not s:
        return None
    try:
        return int(s) if s.isdigit() or (s.startswith("-") and s[1:].isdigit()) else float(s)
    except ValueError:
        return None


def _extract_m2ex_fields(bdoc: dict[str, Any]) -> dict[str, Any]:
    """Extract M2EX-aware EDB fields from building and level blocks."""
    b_m2ex: dict[str, Any] = {}
    for key in _M2EX_ALL_KEYS:
        val = bdoc.get(key)
        if val not in (None, "", []):
            b_m2ex[key] = val

    level_m2ex: dict[str, dict[str, Any]] = {}
    for lvl_name, lvl in (bdoc.get("levels") or {}).items():
        if not isinstance(lvl, dict):
            continue
        props = lvl.get("props") or {}
        found: dict[str, Any] = {}
        for key in _M2EX_ALL_KEYS:
            val = lvl.get(key) if key in lvl else props.get(key)
            if val not in (None, "", []):
                found[key] = val
        if found:
            level_m2ex[lvl_name] = found

    has_m2ex = bool(
        any(k in b_m2ex for k in _M2EX_COST_KEYS)
        or any(any(k in lm for k in _M2EX_COST_KEYS) for lm in level_m2ex.values())
        or bdoc.get("convert_to")
        or bdoc.get("plugins")
    )
    return {
        "has_m2ex": has_m2ex,
        "convert_to": bdoc.get("convert_to", ""),
        "religion": bdoc.get("religion", ""),
        "convert_cost": b_m2ex.get("convert_cost"),
        "downgrade_cost": b_m2ex.get("downgrade_cost"),
        "sidegrade_cost": b_m2ex.get("sidegrade_cost"),
        "dismantle_cost": b_m2ex.get("dismantle_cost"),
        "level_m2ex": level_m2ex,
    }


def list_building_cultures(cfg: FactoryConfig) -> list[str]:
    """Dynamically discover all building cultures present in `factory.db`."""
    conn = _open_db(cfg)
    if conn is None:
        return []
    try:
        cultures: set[str] = set()
        for (fac,) in conn.execute(
            "SELECT DISTINCT LOWER(faction) FROM asset_relations "
            "WHERE relation_type = 'has_building_icon' AND faction != ''"
        ).fetchall():
            if fac:
                cultures.add(str(fac).strip().lower())

        for (rp,) in conn.execute(
            "SELECT DISTINCT rel_path FROM files WHERE LOWER(rel_path) LIKE 'data/ui/%/buildings/#%'"
        ).fetchall():
            parts = str(rp).replace("\\", "/").split("/")
            if len(parts) >= 4 and parts[0].lower() == "data" and parts[1].lower() == "ui":
                cul = parts[2].strip().lower()
                if cul:
                    cultures.add(cul)
        return sorted(cultures)
    finally:
        conn.close()


def _load_edb_rows(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    return conn.execute(
        """
        SELECT c.record_sha256, c.record_key, c.doc_json,
               COALESCE(MIN(r.mod_id), '') AS mod_id,
               COALESCE(MIN(m.name), '') AS mod_name
        FROM config_records c
        LEFT JOIN mod_record_refs r
          ON r.record_sha256 = c.record_sha256 AND r.kind = 'edb'
        LEFT JOIN mods m ON m.mod_id = r.mod_id
        WHERE c.kind = 'edb'
        GROUP BY c.record_sha256, c.record_key, c.doc_json
        ORDER BY LOWER(c.record_key), c.record_sha256
        """
    ).fetchall()


def _load_building_relation_index(
    conn: sqlite3.Connection,
) -> tuple[dict[str, dict[str, int]], dict[str, set[str]], dict[str, tuple[str, str]]]:
    """Pre-aggregate relation counts, icon cultures, and default preview icons per building SHA."""
    rel_counts: dict[str, dict[str, int]] = {}
    icon_cultures_by_bsha: dict[str, set[str]] = {}
    first_icon_by_bsha: dict[str, tuple[str, str]] = {}
    rows = conn.execute(
        """
        SELECT parent_sha256, child_sha256, relation_type, LOWER(faction)
        FROM asset_relations
        WHERE relation_type IN ('has_building_icon', 'recruits_unit', 'requires_building')
        """
    ).fetchall()
    for parent_sha, child_sha, rtype, fac in rows:
        rc = rel_counts.setdefault(
            parent_sha,
            {"has_building_icon": 0, "recruits_unit": 0, "requires_building": 0},
        )
        rc[rtype] = rc.get(rtype, 0) + 1
        if rtype == "has_building_icon":
            if fac:
                icon_cultures_by_bsha.setdefault(parent_sha, set()).add(fac)
            first_icon_by_bsha.setdefault(parent_sha, (fac or "", child_sha))
    return rel_counts, icon_cultures_by_bsha, first_icon_by_bsha


def _load_mod_edb_shas(conn: sqlite3.Connection, mod_id: str) -> set[str] | None:
    """Return set of EDB record SHA-256s belonging to `mod_id`, or `None` if unfiltered."""
    mod_filter = mod_id.strip().lower()
    if not mod_filter:
        return None
    return {
        r[0]
        for r in conn.execute(
            "SELECT DISTINCT record_sha256 FROM mod_record_refs WHERE kind='edb' AND LOWER(mod_id)=?",
            (mod_filter,),
        ).fetchall()
    }


def _matches_building_filters(
    bname: str,
    b_religion: str,
    bdoc: dict[str, Any],
    levels_order: list[str],
    m2ex_info: dict[str, Any],
    b_cultures: list[str],
    *,
    has_m2ex: bool,
    rel_low: str,
    cul_low: str,
    q_low: str,
) -> bool:
    """Evaluate search, culture, religion, and M2EX filters for a building row."""
    if has_m2ex and not m2ex_info["has_m2ex"]:
        return False
    if rel_low and b_religion.lower() != rel_low:
        return False
    if cul_low and cul_low not in b_cultures:
        return False
    if q_low:
        hay = " ".join([bname, b_religion, str(bdoc.get("convert_to") or ""), *levels_order]).lower()
        if q_low not in hay:
            return False
    return True


def _pick_preview_icon(
    conn: sqlite3.Connection,
    bsha: str,
    cul_low: str,
    default_icon: tuple[str, str] | None,
) -> tuple[str, str] | None:
    """Pick culture-specific icon SHA if requested and available, else fall back to default."""
    if cul_low and default_icon:
        hit = conn.execute(
            "SELECT child_sha256 FROM asset_relations "
            "WHERE parent_sha256=? AND relation_type='has_building_icon' AND LOWER(faction)=? LIMIT 1",
            (bsha, cul_low),
        ).fetchone()
        if hit:
            return (cul_low, hit[0])
    return default_icon


def classify_building_category(building_name: str, bdoc: dict[str, Any]) -> str:
    """Classify an EDB building chain into a high-level functional category."""
    low = building_name.strip().lower()
    cls = str(bdoc.get("classification") or "").strip().lower()
    if bdoc.get("religion") or any(k in low for k in ("temple", "church", "abbey", "cathedral", "mosque", "chapel", "shrine", "pagan", "islam", "catholic", "orthodox", "heretic")):
        return "religion"
    if any(k in low for k in ("guild", "hansa", "order", "templar", "hospitaller", "teutonic", "assassins", "alchemist", "explorer", "masons", "theologians")):
        return "guild"
    if any(k in low for k in ("wall", "castle", "fort", "keep", "citadel", "tower", "gate", "moat", "port", "dock", "harbour", "sea_port")) or cls == "defence":
        return "defense"
    if any(k in low for k in ("barrack", "stable", "archery", "range", "siege", "foundry", "cannon", "gunpowder", "smith", "armour", "muster", "military", "arena", "tournament")) or cls == "military":
        return "military"
    if any(k in low for k in ("market", "farm", "mine", "road", "highway", "merchant", "trade", "caravan", "bank", "warehouse", "grain", "olive", "vineyard", "salt", "timber")):
        return "economy"
    return "civic"


def list_buildings(
    cfg: FactoryConfig,
    *,
    q: str = "",
    mod_id: str = "",
    culture: str = "",
    religion: str = "",
    category: str = "",
    has_m2ex: bool = False,
    limit: int = 50,
    offset: int = 0,
) -> dict[str, Any]:
    """List EDB building chains from `factory.db` with dynamic culture & relation metadata."""
    conn = _open_db(cfg)
    if conn is None:
        return {"total": 0, "offset": offset, "limit": limit, "cultures": [], "mods": [], "items": []}

    try:
        cultures = list_building_cultures(cfg)
        mods = [
            {"mod_id": r["mod_id"], "name": r["name"] or r["mod_id"]}
            for r in conn.execute("SELECT mod_id, name FROM mods ORDER BY name, mod_id").fetchall()
        ]
        rel_counts, icon_cultures_by_bsha, first_icon_by_bsha = _load_building_relation_index(conn)
        shas_for_mod = _load_mod_edb_shas(conn, mod_id)

        q_low = q.strip().lower()
        cul_low = culture.strip().lower()
        rel_low = religion.strip().lower()

        items: list[dict[str, Any]] = []
        for row in _load_edb_rows(conn):
            bsha = row["record_sha256"]
            if shas_for_mod is not None and bsha not in shas_for_mod:
                continue

            bdoc = json.loads(row["doc_json"])
            bname = str(bdoc.get("building") or row["record_key"])
            levels_order = bdoc.get("levels_order") or list((bdoc.get("levels") or {}).keys())
            b_religion = str(bdoc.get("religion") or "")
            m2ex_info = _extract_m2ex_fields(bdoc)
            b_cultures = sorted(icon_cultures_by_bsha.get(bsha, set()))
            b_cat = classify_building_category(bname, bdoc)
            if category and b_cat != category.strip().lower():
                continue

            if not _matches_building_filters(
                bname, b_religion, bdoc, levels_order, m2ex_info, b_cultures,
                has_m2ex=has_m2ex, rel_low=rel_low, cul_low=cul_low, q_low=q_low,
            ):
                continue

            rc = rel_counts.get(bsha, {})
            preview_icon = _pick_preview_icon(conn, bsha, cul_low, first_icon_by_bsha.get(bsha))
            items.append({
                "record_sha256": bsha,
                "record_key": row["record_key"],
                "building": bname,
                "category": b_cat,
                "mod_id": row["mod_id"],
                "mod_name": row["mod_name"],
                "religion": b_religion,
                "convert_to": m2ex_info["convert_to"],
                "has_m2ex": m2ex_info["has_m2ex"],
                "m2ex": m2ex_info,
                "level_count": len(levels_order),
                "levels_order": levels_order,
                "icon_cultures": b_cultures,
                "preview_icon_sha256": preview_icon[1] if preview_icon else "",
                "preview_icon_culture": preview_icon[0] if preview_icon else "",
                "relation_counts": {
                    "icons": rc.get("has_building_icon", 0),
                    "recruits_unit": rc.get("recruits_unit", 0),
                    "requires_building": rc.get("requires_building", 0),
                },
            })

        total = len(items)
        sliced = items[max(0, offset) : max(0, offset) + max(1, limit)]
        return {
            "total": total,
            "offset": offset,
            "limit": limit,
            "cultures": cultures,
            "mods": mods,
            "items": sliced,
        }
    finally:
        conn.close()


def _resolve_building_row(conn: sqlite3.Connection, key_or_sha: str, mod_id: str = "") -> sqlite3.Row | None:
    needle = key_or_sha.strip().lower()
    if not needle:
        return None
    if mod_id.strip():
        row = conn.execute(
            """
            SELECT c.record_sha256, c.record_key, c.doc_json, r.mod_id, COALESCE(m.name, r.mod_id) AS mod_name
            FROM config_records c
            JOIN mod_record_refs r ON r.record_sha256 = c.record_sha256 AND r.kind = 'edb'
            LEFT JOIN mods m ON m.mod_id = r.mod_id
            WHERE c.kind = 'edb' AND LOWER(r.mod_id) = ?
              AND (LOWER(c.record_key) = ? OR LOWER(c.record_sha256) = ?)
            LIMIT 1
            """,
            (mod_id.strip().lower(), needle, needle),
        ).fetchone()
        if row:
            return row

    return conn.execute(
        """
        SELECT c.record_sha256, c.record_key, c.doc_json,
               COALESCE(MIN(r.mod_id), '') AS mod_id,
               COALESCE(MIN(m.name), '') AS mod_name
        FROM config_records c
        LEFT JOIN mod_record_refs r ON r.record_sha256 = c.record_sha256 AND r.kind = 'edb'
        LEFT JOIN mods m ON m.mod_id = r.mod_id
        WHERE c.kind = 'edb' AND (LOWER(c.record_key) = ? OR LOWER(c.record_sha256) = ?)
        GROUP BY c.record_sha256, c.record_key, c.doc_json
        LIMIT 1
        """,
        (needle, needle),
    ).fetchone()


def _load_building_icons(conn: sqlite3.Connection, bsha: str) -> dict[str, list[dict[str, Any]]]:
    """Load building icons grouped by culture for a building record SHA."""
    icons_by_culture: dict[str, list[dict[str, Any]]] = {}
    icon_rows = conn.execute(
        """
        SELECT ar.child_sha256, LOWER(ar.faction) AS culture,
               COALESCE(MIN(f.rel_path), '') AS rel_path
        FROM asset_relations ar
        LEFT JOIN files f ON f.sha256 = ar.child_sha256
        WHERE ar.parent_sha256 = ? AND ar.relation_type = 'has_building_icon'
        GROUP BY ar.child_sha256, LOWER(ar.faction)
        ORDER BY culture, rel_path
        """,
        (bsha,),
    ).fetchall()
    for ir in icon_rows:
        cul = ir["culture"] or "default"
        icons_by_culture.setdefault(cul, []).append({
            "sha256": ir["child_sha256"],
            "culture": cul,
            "rel_path": ir["rel_path"],
            "url": f"/api/buildings/icon/{ir['child_sha256']}.png",
        })
    return icons_by_culture


def _load_building_recruits(conn: sqlite3.Connection, bsha: str) -> list[dict[str, Any]]:
    """Load recruited units and their unit card SHAs for a building record SHA."""
    recruits: list[dict[str, Any]] = []
    rec_rows = conn.execute(
        """
        SELECT ar.child_sha256, c.record_key, c.doc_json
        FROM asset_relations ar
        LEFT JOIN config_records c ON c.record_sha256 = ar.child_sha256 AND c.kind = 'edu'
        WHERE ar.parent_sha256 = ? AND ar.relation_type = 'recruits_unit'
        GROUP BY ar.child_sha256, c.record_key, c.doc_json
        ORDER BY LOWER(c.record_key)
        """,
        (bsha,),
    ).fetchall()
    for rr in rec_rows:
        udoc = json.loads(rr["doc_json"]) if rr["doc_json"] else {}
        card_row = conn.execute(
            "SELECT child_sha256 FROM asset_relations WHERE parent_sha256=? AND relation_type='has_unit_card' LIMIT 1",
            (rr["child_sha256"],),
        ).fetchone()
        recruits.append({
            "unit_sha256": rr["child_sha256"],
            "unit_key": rr["record_key"] or udoc.get("unit_key", ""),
            "dictionary": udoc.get("dictionary", ""),
            "category": udoc.get("category", ""),
            "card_sha256": card_row[0] if card_row else "",
        })
    return recruits


def _load_building_dependencies(
    conn: sqlite3.Connection,
    bsha: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Load outgoing prerequisites (`requires_building`) and incoming dependents (`required_by`)."""
    requires_buildings = [
        {
            "record_sha256": req_r["child_sha256"],
            "building": req_r["record_key"] or req_r["child_sha256"][:12],
        }
        for req_r in conn.execute(
            """
            SELECT ar.child_sha256, c.record_key
            FROM asset_relations ar
            LEFT JOIN config_records c ON c.record_sha256 = ar.child_sha256 AND c.kind = 'edb'
            WHERE ar.parent_sha256 = ? AND ar.relation_type = 'requires_building'
            GROUP BY ar.child_sha256, c.record_key
            ORDER BY LOWER(c.record_key)
            """,
            (bsha,),
        ).fetchall()
    ]
    required_by = [
        {
            "record_sha256": dep_r["parent_sha256"],
            "building": dep_r["record_key"] or dep_r["parent_sha256"][:12],
        }
        for dep_r in conn.execute(
            """
            SELECT ar.parent_sha256, c.record_key
            FROM asset_relations ar
            LEFT JOIN config_records c ON c.record_sha256 = ar.parent_sha256 AND c.kind = 'edb'
            WHERE ar.child_sha256 = ? AND ar.relation_type = 'requires_building'
            GROUP BY ar.parent_sha256, c.record_key
            ORDER BY LOWER(c.record_key)
            """,
            (bsha,),
        ).fetchall()
    ]
    return requires_buildings, required_by


def _collect_cas_refs_from_battle_docs(
    conn: sqlite3.Connection,
    bname: str,
    levels_order: list[str],
) -> list[str]:
    """Fallback scan of `building_battle` config records for `.cas` paths matching building tokens."""
    tokens = {bname.lower(), *(str(lv).lower() for lv in levels_order)}
    bb_rows = conn.execute("SELECT record_key, doc_json FROM config_records WHERE kind = 'building_battle'").fetchall()
    cas_refs: list[str] = []
    for bbr in bb_rows:
        rk = str(bbr["record_key"] or "").lower()
        if not any(tok and (tok in rk or rk in tok) for tok in tokens):
            continue
        try:
            bbdoc = json.loads(bbr["doc_json"]) or {}
        except Exception:
            continue
        for lv in (bbdoc.get("levels") or {}).values():
            if not isinstance(lv, dict):
                continue
            for k_m in ("model", "cas", "localised_name"):
                v = lv.get(k_m)
                if isinstance(v, str) and ".cas" in v.lower():
                    cas_refs.append(v.replace("\\", "/").strip().lower())
            for c_ov in (lv.get("cultures") or {}).values():
                if isinstance(c_ov, dict):
                    for v in c_ov.values():
                        if isinstance(v, str) and ".cas" in v.lower():
                            cas_refs.append(v.replace("\\", "/").strip().lower())
    return cas_refs


def _load_building_cas_assets(
    conn: sqlite3.Connection,
    bsha: str,
    bname: str,
    levels_order: list[str],
) -> list[dict[str, Any]]:
    """Resolve static `.cas` models via `has_building_model` relations or `building_battle` fallback."""
    matching_cas: list[dict[str, Any]] = []
    seen_cas: set[str] = set()
    rel_cas_rows = conn.execute(
        """
        SELECT r.child_sha256 AS sha256, r.faction AS culture_hint, f.rel_path, f.mod_id, COALESCE(m.name, f.mod_id) AS mod_name
        FROM asset_relations r
        JOIN files f ON r.child_sha256 = f.sha256
        LEFT JOIN mods m ON m.mod_id = f.mod_id
        WHERE r.parent_sha256 = ? AND r.relation_type = 'has_building_model'
        ORDER BY LOWER(f.rel_path)
        """,
        (bsha,),
    ).fetchall()
    for cr in rel_cas_rows:
        if cr["sha256"] not in seen_cas:
            seen_cas.add(cr["sha256"])
            matching_cas.append({
                "sha256": cr["sha256"],
                "rel_path": cr["rel_path"],
                "mod_id": cr["mod_id"],
                "mod_name": cr["mod_name"],
                "culture": cr["culture_hint"] or "",
                "name": Path(cr["rel_path"]).name,
            })

    if matching_cas:
        return matching_cas

    for cref in _collect_cas_refs_from_battle_docs(conn, bname, levels_order)[:24]:
        stem_name = Path(cref).name
        frow = conn.execute(
            """
            SELECT f.sha256, f.rel_path, f.mod_id, COALESCE(m.name, f.mod_id) AS mod_name
            FROM files f
            LEFT JOIN mods m ON m.mod_id = f.mod_id
            WHERE LOWER(REPLACE(f.rel_path, '\\', '/')) LIKE ?
            LIMIT 1
            """,
            (f"%/{stem_name}",),
        ).fetchone()
        if frow and frow["sha256"] not in seen_cas:
            seen_cas.add(frow["sha256"])
            matching_cas.append({
                "sha256": frow["sha256"],
                "rel_path": frow["rel_path"],
                "mod_id": frow["mod_id"],
                "mod_name": frow["mod_name"],
                "name": Path(frow["rel_path"]).name,
            })
    return matching_cas


def get_building_detail(cfg: FactoryConfig, building_key: str, *, mod_id: str = "") -> dict[str, Any]:
    """Return full EDB building definition, icons, recruited units, prerequisites, and matching `.cas` assets."""
    conn = _open_db(cfg)
    if conn is None:
        raise KeyError(f"Database not found for building: {building_key}")

    try:
        row = _resolve_building_row(conn, building_key, mod_id=mod_id)
        if not row:
            raise KeyError(f"Building not found: {building_key}")

        bsha = row["record_sha256"]
        bdoc = json.loads(row["doc_json"])
        bname = str(bdoc.get("building") or row["record_key"])
        levels_order = bdoc.get("levels_order") or list((bdoc.get("levels") or {}).keys())

        icons_by_culture = _load_building_icons(conn, bsha)
        recruits = _load_building_recruits(conn, bsha)
        requires_buildings, required_by = _load_building_dependencies(conn, bsha)
        matching_cas = _load_building_cas_assets(conn, bsha, bname, levels_order)

        return {
            "record_sha256": bsha,
            "record_key": row["record_key"],
            "building": bname,
            "mod_id": row["mod_id"],
            "mod_name": row["mod_name"],
            "building_def": bdoc,
            "m2ex": _extract_m2ex_fields(bdoc),
            "cultures": sorted(icons_by_culture.keys()),
            "icons": icons_by_culture,
            "recruits": recruits,
            "requires_buildings": requires_buildings,
            "required_by": required_by,
            "cas_assets": matching_cas,
            "edb_text": serialize_edb_building(bdoc),
        }
    finally:
        conn.close()


def list_building_cas_assets(
    cfg: FactoryConfig,
    *,
    q: str = "",
    mod_id: str = "",
    limit: int = 50,
    offset: int = 0,
) -> dict[str, Any]:
    """List static building `.cas` assets indexed in `factory.db`."""
    conn = _open_db(cfg)
    if conn is None:
        return {"total": 0, "offset": offset, "limit": limit, "items": []}

    try:
        rows = conn.execute(
            """
            SELECT f.sha256, f.rel_path, f.mod_id, COALESCE(m.name, f.mod_id) AS mod_name
            FROM files f
            LEFT JOIN mods m ON m.mod_id = f.mod_id
            WHERE LOWER(f.rel_path) LIKE '%.cas'
              AND (
                LOWER(f.rel_path) LIKE '%models_building%'
                OR LOWER(f.rel_path) LIKE '%residences%'
                OR LOWER(f.rel_path) LIKE '%building%'
              )
            ORDER BY LOWER(f.rel_path), f.mod_id
            """
        ).fetchall()
        q_low = q.strip().lower()
        mod_low = mod_id.strip().lower()
        items: list[dict[str, Any]] = []
        for r in rows:
            if mod_low and r["mod_id"].lower() != mod_low:
                continue
            if q_low and q_low not in r["rel_path"].lower():
                continue
            items.append({
                "sha256": r["sha256"],
                "rel_path": r["rel_path"],
                "mod_id": r["mod_id"],
                "mod_name": r["mod_name"],
                "name": Path(r["rel_path"]).name,
            })
        total = len(items)
        return {
            "total": total,
            "offset": offset,
            "limit": limit,
            "items": items[max(0, offset) : max(0, offset) + max(1, limit)],
        }
    finally:
        conn.close()


def _resolve_cas_texture_sha(conn: sqlite3.Connection, tex_ref: str) -> str:
    """Resolve a normalized `.cas` texture reference (e.g. `textures/foo.tga.dds`) to a `files.sha256`."""
    norm = tex_ref.replace("\\", "/").strip().lower()
    if not norm:
        return ""
    stem = Path(norm).name
    stem_no_dds = stem[:-4] if stem.endswith(".dds") else stem
    candidates = [norm, f"%/{norm}", f"%/{stem}", f"%/{stem_no_dds}%"]
    for pat in candidates:
        op = "=" if "%" not in pat else "LIKE"
        row = conn.execute(
            f"SELECT sha256 FROM files WHERE LOWER(REPLACE(rel_path, '\\', '/')) {op} ? LIMIT 1",
            (pat,),
        ).fetchone()
        if row:
            return str(row[0])
    return ""


def get_building_cas_mesh3d(
    cfg: FactoryConfig,
    sha256: str,
    *,
    include_symbol: bool = False,
) -> dict[str, Any]:
    """Decode a static `.cas` building asset into a WebGL-ready 3D payload with resolved texture URLs."""
    sha_clean = sha256.strip().lower()
    if len(sha_clean) != 64:
        raise ValueError(f"Invalid sha256: {sha256}")

    rel_path = ""
    conn = _open_db(cfg)
    if conn is not None:
        try:
            r = conn.execute("SELECT rel_path FROM files WHERE sha256 = ? LIMIT 1", (sha_clean,)).fetchone()
            if r:
                rel_path = str(r[0])
        finally:
            conn.close()

    raw = read_media_blob(cfg, sha_clean)
    parsed = parse_cas_static_bytes(raw, rel_path=rel_path, include_symbol=include_symbol)

    textures: list[dict[str, Any]] = []
    if parsed.get("texture_refs"):
        conn2 = _open_db(cfg)
        try:
            for ref in parsed["texture_refs"]:
                tex_sha = _resolve_cas_texture_sha(conn2, ref) if conn2 is not None else ""
                textures.append({
                    "ref": ref,
                    "sha256": tex_sha,
                    "url": f"/api/buildings/texture/{tex_sha}.png?max_px=1024&keep_alpha=true" if tex_sha else "",
                })
        finally:
            if conn2 is not None:
                conn2.close()

    parsed["sha256"] = sha_clean
    parsed["textures"] = textures
    return parsed


def analyze_building_cas_navmesh(
    cfg: FactoryConfig,
    sha256: str,
    *,
    include_symbol: bool = False,
    max_slope_deg: float = 45.0,
    min_clearance_m: float = 1.8,
    wall_ny_threshold: float = 0.25,
) -> dict[str, Any]:
    """Decode a static `.cas` building asset and run mathematical 3D NavMesh analysis."""
    cas_data = get_building_cas_mesh3d(cfg, sha256, include_symbol=include_symbol)
    nav = analyze_cas_navmesh(
        cas_data,
        max_slope_deg=max_slope_deg,
        min_clearance_m=min_clearance_m,
        wall_ny_threshold=wall_ny_threshold,
    )
    return {
        "sha256": cas_data["sha256"],
        "rel_path": cas_data.get("rel_path", ""),
        "vertex_count": cas_data.get("vertex_count", 0),
        "tri_count": cas_data.get("tri_count", 0),
        **nav,
    }


def check_settlement_city_placements(
    cfg: FactoryConfig,
    world_sha: str,
    *,
    culture: str = "",
    float_tolerance: float = 0.25,
    sink_tolerance: float = 0.5,
    footprint_tolerance: float = 0.05,
    overlap_tolerance: float = 0.05,
    max_tris_per_building: int = 5000,
    max_total_tris: int = 100000,
) -> dict[str, Any]:
    """Assemble a settlement city and validate slot bounds, ground Y, overlaps, and poly budgets."""
    assembled = assemble_settlement_city(cfg, world_sha, culture=culture, include_geometry=False)
    report = check_city_placements(
        assembled.get("placements") or [],
        float_tolerance=float_tolerance,
        sink_tolerance=sink_tolerance,
        footprint_tolerance=footprint_tolerance,
        overlap_tolerance=overlap_tolerance,
        max_tris_per_building=max_tris_per_building,
        max_total_tris=max_total_tris,
    )
    return {
        "settlement": assembled.get("settlement") or {},
        "slot_count": assembled.get("slot_count", 0),
        "unmatched_slots": assembled.get("unmatched_slots") or [],
        "assemble_errors": assembled.get("errors") or [],
        **report,
    }


def export_building_json(cfg: FactoryConfig, building_key: str, *, mod_id: str = "") -> dict[str, Any]:
    """Export a building definition as structured JSON + rendered EDB text."""
    detail = get_building_detail(cfg, building_key, mod_id=mod_id)
    return {
        "schema": "m2ex.building.v1",
        "record_sha256": detail["record_sha256"],
        "record_key": detail["record_key"],
        "mod_id": detail["mod_id"],
        "building_def": detail["building_def"],
        "m2ex": detail["m2ex"],
        "edb_text": detail["edb_text"],
    }


def _validate_levels_order(
    raw_doc: dict[str, Any],
    levels_raw: dict[str, Any],
    errors: list[str],
    warnings: list[str],
) -> list[str]:
    """Validate `levels_order` against `levels` keys and return normalized order."""
    order_raw = raw_doc.get("levels_order")
    if order_raw is None:
        levels_order = list(levels_raw.keys())
        if levels_order:
            warnings.append("'levels_order' omitted; derived from 'levels' keys.")
        return levels_order
    if not isinstance(order_raw, list):
        errors.append("'levels_order' must be a list of level names.")
        return list(levels_raw.keys())

    levels_order = [str(x).strip() for x in order_raw if str(x).strip()]
    for lname in levels_order:
        if lname not in levels_raw:
            errors.append(f"'levels_order' references missing level '{lname}'.")
    for lname in levels_raw:
        if lname not in levels_order:
            warnings.append(f"Level '{lname}' exists in 'levels' but is absent from 'levels_order'.")
    return levels_order


def _validate_recruit_pools(
    lname: str,
    raw_pools: list[Any],
    errors: list[str],
    referenced_units: set[str],
) -> list[dict[str, Any]]:
    """Validate and normalize `recruit_pools` entries for a single building level."""
    pools_out: list[dict[str, Any]] = []
    for idx, rp in enumerate(raw_pools):
        if not isinstance(rp, dict):
            errors.append(f"Level '{lname}' recruit_pools[{idx}] must be an object.")
            continue
        unit = str(rp.get("unit") or "").strip()
        if not unit:
            errors.append(f"Level '{lname}' recruit_pools[{idx}] missing 'unit'.")
            continue
        referenced_units.add(unit.lower())
        init_v = _safe_num(rp.get("initial", 1))
        rate_v = _safe_num(rp.get("rate", 0.25))
        max_v = _safe_num(rp.get("max", 2))
        exp_v = _safe_num(rp.get("exp", 0))
        if any(v is None or v < 0 for v in (init_v, rate_v, max_v, exp_v)):
            errors.append(f"Level '{lname}' recruit_pool '{unit}' has negative or non-numeric pool values.")
            continue
        pools_out.append({
            "unit": unit,
            "initial": float(init_v),
            "rate": float(rate_v),
            "max": float(max_v),
            "exp": int(exp_v),
            "requires": str(rp.get("requires") or ""),
        })
    return pools_out


def _normalize_building_levels(
    levels_raw: dict[str, Any],
    errors: list[str],
    warnings: list[str],
    referenced_buildings: set[str],
    referenced_units: set[str],
) -> dict[str, dict[str, Any]]:
    """Validate and normalize all level definitions in a building JSON."""
    norm_levels: dict[str, dict[str, Any]] = {}
    for lname, lvl in levels_raw.items():
        if not isinstance(lvl, dict):
            errors.append(f"Level '{lname}' must be an object.")
            continue
        settle_type = str(lvl.get("settlement_type") or "city").strip().lower()
        if settle_type not in _VALID_SETTLEMENT_TYPES:
            warnings.append(f"Level '{lname}' has non-standard settlement_type '{settle_type}'.")

        props = dict(lvl.get("props") or {})
        for num_key in ("cost", "construction", *_M2EX_COST_KEYS):
            val = lvl.get(num_key) if num_key in lvl else props.get(num_key)
            if val not in (None, ""):
                num = _safe_num(val)
                if num is None or num < 0:
                    errors.append(f"Level '{lname}' field '{num_key}' must be a non-negative number.")

        pools_out = _validate_recruit_pools(lname, lvl.get("recruit_pools") or [], errors, referenced_units)
        req_str = str(lvl.get("requires") or "")
        for rb in _BUILDING_REQ_RE.findall(req_str):
            referenced_buildings.add(rb.strip().lower())

        norm_lvl: dict[str, Any] = {
            "name": str(lvl.get("name") or lname),
            "settlement_type": settle_type,
            "requires": req_str,
            "recruit_pools": pools_out,
            "capabilities": [str(c) for c in (lvl.get("capabilities") or [])],
            "faction_capabilities": [str(c) for c in (lvl.get("faction_capabilities") or [])],
            "upgrades": [str(u) for u in (lvl.get("upgrades") or [])],
            "props": props,
        }
        for mk in _M2EX_COST_KEYS:
            if mk in lvl and lvl[mk] not in (None, ""):
                norm_lvl[mk] = lvl[mk]
        norm_levels[lname] = norm_lvl
    return norm_levels


def _cross_check_building_refs(
    cfg: FactoryConfig,
    bname: str,
    referenced_buildings: set[str],
    referenced_units: set[str],
    warnings: list[str],
) -> None:
    """Warn when referenced prerequisite buildings or recruited units are absent from `factory.db`."""
    conn = _open_db(cfg)
    if conn is None:
        return
    try:
        if referenced_buildings:
            known_b = {
                str(r[0]).lower()
                for r in conn.execute("SELECT DISTINCT record_key FROM config_records WHERE kind='edb'").fetchall()
            }
            for rb in sorted(referenced_buildings):
                if rb not in known_b and rb != bname.lower():
                    warnings.append(f"Prerequisite building '{rb}' not found in factory.db.")
        if referenced_units:
            known_u = {
                str(r[0]).lower()
                for r in conn.execute("SELECT DISTINCT record_key FROM config_records WHERE kind='edu'").fetchall()
            }
            for ru in sorted(referenced_units):
                if ru not in known_u:
                    warnings.append(f"Recruited unit '{ru}' not found in factory.db.")
    finally:
        conn.close()


def validate_building_json(payload: dict[str, Any], *, cfg: FactoryConfig | None = None) -> dict[str, Any]:
    """Validate and normalize a building JSON definition for import/editing."""
    errors: list[str] = []
    warnings: list[str] = []

    raw_doc = payload.get("building_def") if isinstance(payload, dict) and "building_def" in payload else payload
    if not isinstance(raw_doc, dict):
        return {
            "valid": False,
            "errors": ["Payload must be a JSON object or contain a 'building_def' object."],
            "warnings": [],
            "normalized": None,
            "m2ex": None,
            "edb_text": "",
        }

    bname = str(raw_doc.get("building") or "").strip()
    if not bname:
        errors.append("Missing required 'building' name.")
    elif not re.match(r"^[A-Za-z0-9_]+$", bname):
        errors.append(f"Invalid building name '{bname}': use letters, digits, and underscores only.")

    levels_raw = raw_doc.get("levels")
    if not isinstance(levels_raw, dict) or not levels_raw:
        errors.append("Missing or empty 'levels' object.")
        levels_raw = {}

    levels_order = _validate_levels_order(raw_doc, levels_raw, errors, warnings)
    for ck in _M2EX_COST_KEYS:
        if ck in raw_doc and raw_doc[ck] not in (None, ""):
            num = _safe_num(raw_doc[ck])
            if num is None or num < 0:
                errors.append(f"Building M2EX field '{ck}' must be a non-negative number.")

    referenced_buildings: set[str] = set()
    referenced_units: set[str] = set()
    norm_levels = _normalize_building_levels(
        levels_raw, errors, warnings, referenced_buildings, referenced_units
    )

    norm_doc: dict[str, Any] = {
        "building": bname,
        "convert_to": str(raw_doc.get("convert_to") or ""),
        "religion": str(raw_doc.get("religion") or ""),
        "levels_order": levels_order,
        "levels": norm_levels,
        "plugins": [str(p) for p in (raw_doc.get("plugins") or [])],
        "has_plugins": bool(raw_doc.get("has_plugins") or raw_doc.get("plugins")),
    }
    for mk in _M2EX_COST_KEYS:
        if mk in raw_doc and raw_doc[mk] not in (None, ""):
            norm_doc[mk] = raw_doc[mk]

    if cfg is not None:
        _cross_check_building_refs(cfg, bname, referenced_buildings, referenced_units, warnings)

    edb_text = serialize_edb_building(norm_doc) if not errors and norm_doc["building"] else ""
    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "normalized": norm_doc,
        "m2ex": _extract_m2ex_fields(norm_doc),
        "edb_text": edb_text,
    }


def import_building_json(payload: dict[str, Any], *, cfg: FactoryConfig | None = None) -> dict[str, Any]:
    """Validate and prepare a building JSON definition for import."""
    result = validate_building_json(payload, cfg=cfg)
    if not result["valid"]:
        raise ValueError("; ".join(result["errors"]))
    return {"imported": True, **result}
