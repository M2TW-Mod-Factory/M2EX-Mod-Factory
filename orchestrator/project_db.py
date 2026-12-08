"""Per-project SQLite database for M2EX-Mod-Factory.

Each project has its own ``project.db`` pre-seeded from a base mod (e.g.
``vanilla@m2tw``), updated incrementally via partial JSON fragments or UI
edits, audited for missing SHA256 vault assets, and exported to a complete
``m2ex.mod_spec.v1`` JSON for fast compilation.
"""

from __future__ import annotations

import copy
import hashlib
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb

SECTION_KEYS = (
    "factions",
    "custom_units",
    "edb",
    "campaign",
    "art",
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def connect_project_db(db_path: Path | str) -> sqlite3.Connection:
    p = Path(db_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(p))
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS project_meta (
            key TEXT PRIMARY KEY,
            value_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS project_sections (
            section TEXT PRIMARY KEY,
            payload_json TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS asset_refs (
            sha256 TEXT PRIMARY KEY,
            ref_path TEXT NOT NULL,
            source_mod TEXT NOT NULL,
            section TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS merge_changelog (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            merged_at TEXT NOT NULL,
            source_name TEXT NOT NULL,
            sections_json TEXT NOT NULL,
            added_count INTEGER NOT NULL DEFAULT 0,
            updated_count INTEGER NOT NULL DEFAULT 0,
            summary_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS bom_items (
            logical_key TEXT PRIMARY KEY,
            pn TEXT NOT NULL,
            section TEXT NOT NULL,
            payload_json TEXT NOT NULL,
            source_name TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        """
    )
    return conn


def compute_bom_pn(obj: Any) -> str:
    """Compute deterministic 256-bit SHA256 Part Number (PN) for any BOM item or fragment."""
    canonical = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _item_identity(item: Any) -> str | None:
    if isinstance(item, dict):
        if item.get("pn"):
            return f"pn:{item['pn']}"
        for k in ("type", "dictionary", "faction", "id", "model_name", "rel_path", "building", "unit"):
            if item.get(k):
                return f"{k}:{item[k]}"
    return None


def _deep_merge(dst: dict[str, Any], src: dict[str, Any]) -> dict[str, Any]:
    out = copy.deepcopy(dst)
    for k, v in src.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        elif isinstance(v, list) and isinstance(out.get(k), list):
            # Identity-aware BOM merge: update matching logical_key/PN in-place instead of duplicating
            existing = list(out[k])
            id_to_idx: dict[str, int] = {}
            for idx, ex in enumerate(existing):
                ident = _item_identity(ex)
                if ident:
                    id_to_idx[ident] = idx
            for item in v:
                ident = _item_identity(item)
                if ident and ident in id_to_idx:
                    existing[id_to_idx[ident]] = copy.deepcopy(item)
                elif item not in existing:
                    if ident:
                        id_to_idx[ident] = len(existing)
                    existing.append(copy.deepcopy(item))
            out[k] = existing
        else:
            out[k] = copy.deepcopy(v)
    return out


def _collect_sha256_refs(obj: Any, *, prefix: str = "", source_mod: str = "", section: str = "") -> list[dict[str, str]]:
    refs: list[dict[str, str]] = []
    if isinstance(obj, dict):
        cur_mod = str(obj.get("source_mod") or obj.get("base_mod_id") or source_mod)
        for k, v in obj.items():
            path = f"{prefix}.{k}" if prefix else str(k)
            if isinstance(v, str) and ("sha256" in k.lower()) and len(v.strip()) == 64:
                refs.append({
                    "sha256": v.strip().lower(),
                    "ref_path": str(obj.get("rel_path") or obj.get("path") or path),
                    "source_mod": cur_mod,
                    "section": section,
                })
            elif isinstance(v, (dict, list)):
                refs.extend(_collect_sha256_refs(v, prefix=path, source_mod=cur_mod, section=section))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            refs.extend(_collect_sha256_refs(item, prefix=f"{prefix}[{idx}]", source_mod=source_mod, section=section))
    return refs


def init_project_db(
    cfg: FactoryConfig,
    db_path: Path | str,
    *,
    mod_id: str,
    base_mod_id: str = "vanilla@m2tw",
    export_mode: str = "m2ex_squirrel",
) -> dict[str, Any]:
    """Create a project DB and pre-seed baseline fields from ``base_mod_id``."""
    conn = connect_project_db(db_path)
    now = _utc_now()
    try:
        meta_defaults = {
            "schema_version": "m2ex.mod_spec.v1",
            "mod_id": mod_id,
            "base_mod_id": base_mod_id,
            "export_mode": export_mode,
            "features": {},
            "descr_ex": {"max_factions": 31},
            "m2ex_modules": {},
            "created_at": now,
            "updated_at": now,
        }
        for k, v in meta_defaults.items():
            conn.execute(
                "INSERT OR REPLACE INTO project_meta(key, value_json) VALUES (?, ?)",
                (k, json.dumps(v, ensure_ascii=False)),
            )

        # Pre-seed baseline sections from factory.db when available
        base_buildings: dict[str, Any] = {}
        base_factions: list[str] = []
        try:
            f_db_path = fdb.db_path(cfg)
            if f_db_path.is_file():
                f_conn = fdb.connect(cfg, readonly=True)
                try:
                    for (b_str,) in f_conn.execute(
                        "SELECT cr.doc_json FROM config_records cr "
                        "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                        "WHERE mr.mod_id = ? AND cr.kind = 'edb' ORDER BY mr.rowid",
                        (base_mod_id,),
                    ).fetchall():
                        b_doc = json.loads(b_str)
                        b_name = str(b_doc.get("building") or b_doc.get("name") or "").strip()
                        if b_name:
                            base_buildings[b_name] = b_doc
                    for (f_key,) in f_conn.execute(
                        "SELECT mr.record_key FROM mod_record_refs mr "
                        "JOIN config_records cr ON mr.record_sha256 = cr.record_sha256 "
                        "WHERE mr.mod_id = ? AND cr.kind = 'faction' ORDER BY mr.rowid",
                        (base_mod_id,),
                    ).fetchall():
                        if f_key:
                            base_factions.append(str(f_key))
                finally:
                    f_conn.close()
        except Exception:
            pass

        sections: dict[str, dict[str, Any]] = {
            "factions": {"base_factions": base_factions, "new_factions": [], "reserve_factions": []},
            "custom_units": {"custom_units": [], "recruitment_links": []},
            "edb": {"buildings": base_buildings},
            "campaign": {"reincarnation_rules": [], "hoi_events": []},
            "art": {"extra_vanilla_assets": [], "mesh_syntheses": [], "ui_art": {}},
        }
        for sec, payload in sections.items():
            conn.execute(
                "INSERT OR REPLACE INTO project_sections(section, payload_json, updated_at) VALUES (?, ?, ?)",
                (sec, json.dumps(payload, ensure_ascii=False), now),
            )
        conn.execute(
            "INSERT OR REPLACE INTO project_meta(key, value_json) VALUES ('baseline_keys', ?)",
            (json.dumps({"buildings": sorted(base_buildings.keys()), "factions": base_factions}, ensure_ascii=False),),
        )
        conn.commit()
    finally:
        conn.close()

    return {
        "ok": True,
        "db_path": str(db_path),
        "mod_id": mod_id,
        "base_mod_id": base_mod_id,
        "seeded_buildings": len(base_buildings),
        "seeded_factions": len(base_factions),
    }


def _classify_fragment(fragment: dict[str, Any]) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    meta_patch: dict[str, Any] = {}
    sec_patches: dict[str, dict[str, Any]] = {}

    for mk in ("schema_version", "mod_id", "base_mod_id", "export_mode", "features", "descr_ex", "m2ex_modules", "default_faction"):
        if mk in fragment:
            meta_patch[mk] = fragment[mk]

    for fk in ("new_factions", "reserve_factions", "base_factions"):
        if fk in fragment:
            sec_patches.setdefault("factions", {})[fk] = fragment[fk]

    for uk in ("custom_units", "recruitment_links"):
        if uk in fragment:
            sec_patches.setdefault("custom_units", {})[uk] = fragment[uk]
    if isinstance(fragment.get("edu"), dict) and "units" in fragment["edu"]:
        sec_patches.setdefault("custom_units", {})["custom_units"] = fragment["edu"]["units"]

    if isinstance(fragment.get("edb"), dict):
        sec_patches.setdefault("edb", {}).update(fragment["edb"])

    for ck in ("reincarnation_rules", "hoi_events", "mongol_invasion", "squirrel_bootstrap", "campaign", "logistics", "refit_chains", "rearm_chains", "upgrade_chains"):
        if ck in fragment:
            sec_patches.setdefault("campaign", {})[ck] = fragment[ck]

    for ak in ("extra_vanilla_assets", "mesh_syntheses", "ui_art", "art_pack", "assets"):
        if ak in fragment:
            sec_patches.setdefault("art", {})[ak] = fragment[ak]

    return meta_patch, sec_patches


def diff_fragment_against_db(db_path: Path | str, fragment: dict[str, Any]) -> dict[str, Any]:
    """Compare an incoming JSON fragment against ``project.db``, ignoring untouched pre-seeded baseline defaults."""
    conn = connect_project_db(db_path)
    try:
        _, sec_patches = _classify_fragment(fragment)
        bl_row = conn.execute("SELECT value_json FROM project_meta WHERE key = 'baseline_keys'").fetchone()
        baseline_keys = json.loads(bl_row["value_json"]) if bl_row else {}
        base_blds = set(baseline_keys.get("buildings") or [])

        added: list[dict[str, Any]] = []
        modified: list[dict[str, Any]] = []
        unchanged_count = 0
        ignored_baseline_count = 0

        for sec, patch in sec_patches.items():
            row = conn.execute("SELECT payload_json FROM project_sections WHERE section = ?", (sec,)).fetchone()
            cur_payload = json.loads(row["payload_json"]) if row else {}
            for k, v in patch.items():
                cur_v = cur_payload.get(k)
                if isinstance(v, dict) and isinstance(cur_v, dict):
                    for sub_k, sub_v in v.items():
                        if sec == "edb" and k == "buildings" and sub_k in base_blds and cur_v.get(sub_k) == sub_v:
                            ignored_baseline_count += 1
                            continue
                        if sub_k not in cur_v:
                            added.append({"section": sec, "key": f"{k}.{sub_k}"})
                        elif cur_v[sub_k] != sub_v:
                            modified.append({"section": sec, "key": f"{k}.{sub_k}"})
                        else:
                            unchanged_count += 1
                elif isinstance(v, list):
                    cur_list = cur_v if isinstance(cur_v, list) else []
                    cur_by_id = {_item_identity(x): x for x in cur_list if _item_identity(x)}
                    for item in v:
                        ident = _item_identity(item)
                        if ident and ident in cur_by_id:
                            if cur_by_id[ident] != item:
                                modified.append({"section": sec, "key": f"{k}[{ident}]"})
                            else:
                                unchanged_count += 1
                        elif item in cur_list:
                            unchanged_count += 1
                        else:
                            added.append({"section": sec, "key": f"{k}[{ident or 'item'}]"})
                else:
                    if k not in cur_payload:
                        added.append({"section": sec, "key": k})
                    elif cur_v != v:
                        modified.append({"section": sec, "key": k})
                    else:
                        unchanged_count += 1

        return {
            "ok": True,
            "added": added,
            "modified": modified,
            "added_count": len(added),
            "modified_count": len(modified),
            "unchanged_count": unchanged_count,
            "ignored_baseline_count": ignored_baseline_count,
        }
    finally:
        conn.close()


def merge_fragment_into_db(
    db_path: Path | str,
    fragment: dict[str, Any],
    *,
    source_name: str = "manual_import.json",
) -> dict[str, Any]:
    """Merge a partial or full JSON spec fragment into ``project.db`` and record a changelog entry."""
    diff_rep = diff_fragment_against_db(db_path, fragment)
    conn = connect_project_db(db_path)
    now = _utc_now()
    merged_sections: list[str] = []
    added_refs = 0
    try:
        meta_patch, sec_patches = _classify_fragment(fragment)
        for mk, mv in meta_patch.items():
            row = conn.execute("SELECT value_json FROM project_meta WHERE key = ?", (mk,)).fetchone()
            if row and isinstance(mv, dict):
                cur = json.loads(row["value_json"])
                if isinstance(cur, dict):
                    mv = _deep_merge(cur, mv)
            conn.execute(
                "INSERT OR REPLACE INTO project_meta(key, value_json) VALUES (?, ?)",
                (mk, json.dumps(mv, ensure_ascii=False)),
            )
        conn.execute(
            "INSERT OR REPLACE INTO project_meta(key, value_json) VALUES ('updated_at', ?)",
            (json.dumps(now),),
        )

        base_row = conn.execute("SELECT value_json FROM project_meta WHERE key = 'base_mod_id'").fetchone()
        base_mod = json.loads(base_row["value_json"]) if base_row else "vanilla@m2tw"

        for sec, patch in sec_patches.items():
            row = conn.execute("SELECT payload_json FROM project_sections WHERE section = ?", (sec,)).fetchone()
            cur_payload = json.loads(row["payload_json"]) if row else {}
            merged = _deep_merge(cur_payload, patch)
            conn.execute(
                "INSERT OR REPLACE INTO project_sections(section, payload_json, updated_at) VALUES (?, ?, ?)",
                (sec, json.dumps(merged, ensure_ascii=False), now),
            )
            merged_sections.append(sec)

            for ref in _collect_sha256_refs(patch, source_mod=str(base_mod), section=sec):
                conn.execute(
                    "INSERT OR REPLACE INTO asset_refs(sha256, ref_path, source_mod, section) VALUES (?, ?, ?, ?)",
                    (ref["sha256"], ref["ref_path"], ref["source_mod"], ref["section"]),
                )
                added_refs += 1

            # Record BOM Part Numbers (PN = sha256) for items in this section
            for k, v in patch.items():
                if isinstance(v, list):
                    for item in v:
                        ident = _item_identity(item) or compute_bom_pn(item)[:16]
                        lkey = f"{sec}:{k}:{ident}"
                        pn = compute_bom_pn(item)
                        conn.execute(
                            "INSERT OR REPLACE INTO bom_items(logical_key, pn, section, payload_json, source_name, updated_at) "
                            "VALUES (?, ?, ?, ?, ?, ?)",
                            (lkey, pn, sec, json.dumps(item, ensure_ascii=False), source_name, now),
                        )
                elif isinstance(v, dict) and k == "buildings":
                    for bname, bdoc in v.items():
                        lkey = f"{sec}:building:{bname}"
                        pn = compute_bom_pn(bdoc)
                        conn.execute(
                            "INSERT OR REPLACE INTO bom_items(logical_key, pn, section, payload_json, source_name, updated_at) "
                            "VALUES (?, ?, ?, ?, ?, ?)",
                            (lkey, pn, sec, json.dumps(bdoc, ensure_ascii=False), source_name, now),
                        )

        conn.execute(
            "INSERT INTO merge_changelog(merged_at, source_name, sections_json, added_count, updated_count, summary_json) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (
                now,
                source_name,
                json.dumps(merged_sections),
                int(diff_rep["added_count"]),
                int(diff_rep["modified_count"]),
                json.dumps({"added": diff_rep["added"][:30], "modified": diff_rep["modified"][:30]}, ensure_ascii=False),
            ),
        )
        conn.commit()
    finally:
        conn.close()

    return {
        "ok": True,
        "source_name": source_name,
        "merged_sections": merged_sections,
        "indexed_sha256_refs": added_refs,
        "added_count": diff_rep["added_count"],
        "modified_count": diff_rep["modified_count"],
    }


def get_project_changelog(db_path: Path | str, *, limit: int = 50) -> list[dict[str, Any]]:
    """Return recent merge changelog entries for ``project.db``."""
    conn = connect_project_db(db_path)
    try:
        rows = conn.execute(
            "SELECT id, merged_at, source_name, sections_json, added_count, updated_count, summary_json "
            "FROM merge_changelog ORDER BY id DESC LIMIT ?",
            (int(limit),),
        ).fetchall()
        return [
            {
                "id": r["id"],
                "merged_at": r["merged_at"],
                "source_name": r["source_name"],
                "sections": json.loads(r["sections_json"]),
                "added_count": r["added_count"],
                "updated_count": r["updated_count"],
                "summary": json.loads(r["summary_json"]),
            }
            for r in rows
        ]
    finally:
        conn.close()


def export_section_json(db_path: Path | str, section: str) -> dict[str, Any]:
    """Export a single section fragment JSON from ``project.db``."""
    conn = connect_project_db(db_path)
    try:
        row = conn.execute("SELECT payload_json FROM project_sections WHERE section = ?", (section,)).fetchone()
        if not row:
            return {}
        return json.loads(row["payload_json"])
    finally:
        conn.close()


def export_full_spec_json(db_path: Path | str) -> dict[str, Any]:
    """Assemble and export a complete ``m2ex.mod_spec.v1`` JSON from ``project.db``."""
    conn = connect_project_db(db_path)
    try:
        spec: dict[str, Any] = {}
        for row in conn.execute("SELECT key, value_json FROM project_meta").fetchall():
            if row["key"] in ("created_at", "updated_at"):
                continue
            spec[row["key"]] = json.loads(row["value_json"])

        for row in conn.execute("SELECT section, payload_json FROM project_sections").fetchall():
            sec = row["section"]
            if sec == "tree_state":
                continue
            payload = json.loads(row["payload_json"])
            if sec == "edb":
                if payload.get("buildings"):
                    spec["edb"] = {"buildings": payload["buildings"]}
            elif sec == "factions":
                for k in ("new_factions", "reserve_factions"):
                    if payload.get(k):
                        spec[k] = payload[k]
            else:
                for k, v in payload.items():
                    if v:
                        spec[k] = v
        spec.setdefault("schema_version", "m2ex.mod_spec.v1")
        spec.setdefault("export_mode", "m2ex_squirrel")
        return spec
    finally:
        conn.close()


def audit_missing_sha256(cfg: FactoryConfig, spec_or_db: dict[str, Any] | Path | str) -> dict[str, Any]:
    """Compare all 256-bit SHA256 asset references against local vaults and report missing packs."""
    if isinstance(spec_or_db, (str, Path)):
        spec = export_full_spec_json(spec_or_db)
    else:
        spec = spec_or_db

    base_mod = str(spec.get("base_mod_id") or "vanilla@m2tw")
    refs = _collect_sha256_refs(spec, source_mod=base_mod, section="spec")
    unique_refs: dict[str, dict[str, str]] = {}
    for r in refs:
        unique_refs.setdefault(r["sha256"], r)

    # Also check embedded `assets` list if recipe-style JSON is passed
    for a in spec.get("assets") or []:
        if isinstance(a, dict) and isinstance(a.get("sha256"), str) and len(a["sha256"]) == 64:
            s = a["sha256"].lower()
            unique_refs.setdefault(
                s,
                {
                    "sha256": s,
                    "ref_path": str(a.get("rel_path") or s),
                    "source_mod": str(a.get("source_mod") or base_mod),
                    "section": "assets",
                },
            )

    missing: list[dict[str, str]] = []
    recommended_packs: set[str] = set()
    for sha, info in unique_refs.items():
        found = False
        for root_dir in (cfg.data_objects_dir, cfg.media_objects_dir, cfg.unit_cards_dir):
            if object_path(root_dir, sha).is_file():
                found = True
                break
        if not found:
            missing.append(info)
            if info["source_mod"]:
                recommended_packs.add(info["source_mod"])

    return {
        "ok": len(missing) == 0,
        "total_refs": len(unique_refs),
        "missing_count": len(missing),
        "missing": missing,
        "recommended_packs": sorted(recommended_packs),
    }


def get_bom_manifest(db_path: Path | str) -> list[dict[str, Any]]:
    """List all BOM items with their deterministic SHA256 Part Numbers (PN)."""
    conn = connect_project_db(db_path)
    try:
        rows = conn.execute(
            "SELECT logical_key, pn, section, source_name, updated_at FROM bom_items ORDER BY section, logical_key"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def save_tree_state(
    db_path: Path | str,
    tree_state: dict[str, Any],
    *,
    source_name: str = "tree_blueprint_ui",
) -> dict[str, Any]:
    """Persist Mind-Map graph state (`trees`, `links`) into `project.db`."""
    conn = connect_project_db(db_path)
    now = _utc_now()
    try:
        pn = compute_bom_pn(tree_state)
        conn.execute(
            "INSERT OR REPLACE INTO project_sections(section, payload_json, updated_at) VALUES ('tree_state', ?, ?)",
            (json.dumps(tree_state, ensure_ascii=False), now),
        )
        conn.execute(
            "INSERT OR REPLACE INTO bom_items(logical_key, pn, section, payload_json, source_name, updated_at) "
            "VALUES ('tree_state:graph', ?, 'tree_state', ?, ?, ?)",
            (pn, json.dumps(tree_state, ensure_ascii=False), source_name, now),
        )
        conn.commit()
        return {"ok": True, "pn": pn, "updated_at": now}
    finally:
        conn.close()


def load_tree_state(db_path: Path | str) -> dict[str, Any]:
    """Load persisted Mind-Map graph from `project.db`, or hydrate one from existing DB sections."""
    conn = connect_project_db(db_path)
    try:
        row = conn.execute("SELECT payload_json FROM project_sections WHERE section = 'tree_state'").fetchone()
        if row:
            return {"ok": True, "hydrated_from_db": False, "tree_state": json.loads(row["payload_json"])}

        # Hydrate mind-map nodes & swimlane links from existing project sections
        sec_units = json.loads(
            (conn.execute("SELECT payload_json FROM project_sections WHERE section = 'custom_units'").fetchone() or {"payload_json": "{}"})["payload_json"]
        )
        sec_camp = json.loads(
            (conn.execute("SELECT payload_json FROM project_sections WHERE section = 'campaign'").fetchone() or {"payload_json": "{}"})["payload_json"]
        )

        units_nodes = []
        for idx, u in enumerate(sec_units.get("custom_units") or []):
            uname = str(u.get("type") or u.get("dictionary") or f"unit_{idx + 1}")
            units_nodes.append({
                "id": f"u_{idx + 1}",
                "label": uname,
                "status": "done",
                "x": 40 + (idx % 3) * 290,
                "y": 60 + (idx // 3) * 140,
                "data": {
                    "type": uname,
                    "dictionary": str(u.get("dictionary") or uname.replace(" ", "_")),
                    "template_unit": str(u.get("soldier_model") or u.get("template_unit") or "Spear Militia"),
                    "category": str(u.get("category") or "infantry"),
                    "class": str(u.get("class") or "light"),
                    "ownership": ", ".join(u.get("ownership") or []) if isinstance(u.get("ownership"), list) else str(u.get("ownership") or ""),
                    "edge_type": "rearm",
                },
                "children": [],
            })

        bldg_nodes = []
        seen_b: dict[str, str] = {}
        links = []
        for idx, lk in enumerate(sec_units.get("recruitment_links") or []):
            bkey = f"{lk.get('building', 'barracks')}:{lk.get('level', 'town_watch')}"
            if bkey not in seen_b:
                bid = f"b_{len(bldg_nodes) + 1}"
                seen_b[bkey] = bid
                bldg_nodes.append({
                    "id": bid,
                    "label": f"{lk.get('building', 'barracks')} ({lk.get('level', 'town_watch')})",
                    "status": "done",
                    "x": 40,
                    "y": 60 + len(bldg_nodes) * 130,
                    "data": {"building": lk.get("building", "barracks"), "level": lk.get("level", "town_watch"), "cost": 800, "turns": 2},
                    "children": [],
                })
            u_match = next((un for un in units_nodes if un["data"]["type"] == lk.get("unit")), None)
            if u_match:
                links.append({
                    "kind": "recruit",
                    "from_id": seen_b[bkey],
                    "to_id": u_match["id"],
                    "initial": lk.get("initial", 1),
                    "max": lk.get("max", 3),
                    "replenish": lk.get("replenish", 0.4),
                    "factions": ", ".join(lk.get("factions") or []) if isinstance(lk.get("factions"), list) else str(lk.get("factions") or ""),
                    "requires_religion": str(lk.get("requires_religion") or ""),
                })

        ev_nodes = []
        for idx, r in enumerate(sec_camp.get("reincarnation_rules") or []):
            ev_nodes.append({
                "id": f"e_{idx + 1}",
                "label": f"{r.get('source_faction', '')} → {r.get('faction', '')} (Turn {r.get('min_turn', 1)})",
                "status": "done",
                "x": 40,
                "y": 60 + idx * 140,
                "data": dict(r),
                "children": [],
            })

        return {
            "ok": True,
            "hydrated_from_db": True,
            "tree_state": {
                "trees": {
                    "units": units_nodes,
                    "buildings": bldg_nodes,
                    "culture_religion": [],
                    "events": ev_nodes,
                },
                "links": links,
            },
        }
    finally:
        conn.close()
