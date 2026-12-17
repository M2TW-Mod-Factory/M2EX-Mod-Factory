"""Incremental DB enrichment for EDU officers/engines and descr_character battle_models."""
from __future__ import annotations

import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path

_OFFICER_RE = re.compile(r"^\s*officer\s+([^\s;]+)", re.IGNORECASE)
_ENGINE_RE = re.compile(r"^\s*engine\s+([^\s;]+)", re.IGNORECASE)
_TYPE_RE = re.compile(r"^\s*type\s+([^\r\n;]+)", re.IGNORECASE)
_FACTION_RE = re.compile(r"^\s*faction\s+([^\s;]+)", re.IGNORECASE)
_BATTLE_MODEL_RE = re.compile(r"^\s*battle_model\s+([^\s;]+)", re.IGNORECASE)


def _norm_mesh_rel(p: str) -> str:
    s = p.replace("\\", "/").strip().lower()
    if s.startswith("data/"):
        return s
    if s.startswith("unit_models/"):
        return "data/" + s
    idx = s.find("/data/")
    if idx != -1:
        return s[idx + 1 :]
    return s


def _build_modeldb_mesh_lookup(conn: sqlite3.Connection) -> dict[tuple[str, str], list[str]]:
    """Map (mod_id, model_name_lower) -> list of mesh sha256s."""
    cur = conn.cursor()

    cur.execute(
        "SELECT mod_id, rel_path, sha256 FROM asset_mod_refs WHERE rel_path LIKE '%.mesh'"
    )
    path_to_sha: dict[tuple[str, str], str] = {}
    for mod_id, rel_path, sha in cur.fetchall():
        path_to_sha[(mod_id, _norm_mesh_rel(rel_path))] = sha

    cur.execute(
        """
        SELECT r.mod_id, c.record_key, c.doc_json
        FROM mod_record_refs r
        JOIN config_records c ON r.record_sha256 = c.record_sha256
        WHERE r.kind = 'modeldb' AND c.kind = 'modeldb'
        """
    )
    lookup: dict[tuple[str, str], list[str]] = defaultdict(list)
    for mod_id, rec_key, doc_json in cur.fetchall():
        doc = json.loads(doc_json) if doc_json else {}
        model_name = (doc.get("name") or rec_key or "").strip().lower()
        if not model_name:
            continue
        shas: list[str] = []
        for mpath in doc.get("meshes") or []:
            sha = path_to_sha.get((mod_id, _norm_mesh_rel(mpath)))
            if sha and sha not in shas:
                shas.append(sha)
        if shas:
            lookup[(mod_id, model_name)] = shas
    return lookup


def parse_edu_officers_and_engine(raw_block: str) -> tuple[list[str], str]:
    """Extract officer model names and siege engine type from an EDU raw_block."""
    officers: list[str] = []
    engine = ""
    for line in raw_block.splitlines():
        if m := _OFFICER_RE.match(line):
            val = m.group(1).strip()
            if val and val not in officers:
                officers.append(val)
        elif m := _ENGINE_RE.match(line):
            engine = m.group(1).strip()
    return officers, engine


def parse_descr_character(text: str) -> list[tuple[str, str, str]]:
    """Parse (char_type, faction, battle_model) tuples from descr_character.txt."""
    results: list[tuple[str, str, str]] = []
    cur_type = ""
    cur_faction = ""
    for raw_line in text.splitlines():
        line = raw_line.split(";", 1)[0].strip()
        if not line:
            continue
        if m := _TYPE_RE.match(line):
            cur_type = m.group(1).strip().lower()
            cur_faction = ""
        elif m := _FACTION_RE.match(line):
            cur_faction = m.group(1).strip().lower()
        elif m := _BATTLE_MODEL_RE.match(line):
            bm = m.group(1).strip()
            if cur_faction and bm:
                results.append((cur_type or "character", cur_faction, bm))
    return results


def enrich_roles_incrementally(
    conn: sqlite3.Connection,
    objects_root: Path,
) -> dict[str, Any]:
    """Incrementally populate EDU officers/engines and descr_character battle_models."""
    model_lookup = _build_modeldb_mesh_lookup(conn)
    cur = conn.cursor()

    # 1. EDU officers & engines -> units.doc_json + unit_atoms(role='officer')
    existing_officer_atoms: set[tuple[str, str]] = set(
        cur.execute("SELECT unit_id, atom_sha256 FROM unit_atoms WHERE role = 'officer'").fetchall()
    )

    edu_rows = cur.execute(
        """
        SELECT us.unit_id, us.mod_id, u.doc_json, c.doc_json
        FROM unit_sources us
        JOIN units u ON us.unit_id = u.unit_id
        JOIN mod_record_refs r
          ON r.mod_id = us.mod_id AND r.kind = 'edu' AND r.record_key = lower(us.unit_key)
        JOIN config_records c
          ON c.record_sha256 = r.record_sha256 AND c.kind = 'edu'
        """
    ).fetchall()
    units_updated = 0
    officer_atoms_added = 0

    unit_updates: list[tuple[str, str]] = []
    atom_inserts: list[tuple[str, str, str]] = []

    for unit_id, mod_id, u_doc_json, c_doc_json in edu_rows:
        c_doc = json.loads(c_doc_json) if c_doc_json else {}
        raw_block = c_doc.get("raw_block") or ""
        if not raw_block:
            continue
        officers, engine = parse_edu_officers_and_engine(raw_block)
        if not officers and not engine:
            continue

        u_doc = json.loads(u_doc_json) if u_doc_json else {}
        changed = False
        if officers and u_doc.get("officers") != officers:
            u_doc["officers"] = officers
            changed = True
        if engine and u_doc.get("engine") != engine:
            u_doc["engine"] = engine
            changed = True
        if changed:
            unit_updates.append((json.dumps(u_doc, ensure_ascii=False), unit_id))

        for off_name in officers:
            for sha in model_lookup.get((mod_id, off_name.lower()), []):
                key = (unit_id, sha)
                if key not in existing_officer_atoms:
                    existing_officer_atoms.add(key)
                    atom_inserts.append((unit_id, sha, "officer"))

    if unit_updates:
        cur.executemany("UPDATE units SET doc_json = ? WHERE unit_id = ?", unit_updates)
        units_updated = len(unit_updates)
    if atom_inserts:
        cur.executemany(
            "INSERT OR IGNORE INTO unit_atoms (unit_id, atom_sha256, role) VALUES (?, ?, ?)",
            atom_inserts,
        )
        officer_atoms_added = len(atom_inserts)

    # 2. descr_character.txt -> asset_relations(relation_type='character_battle_model')
    existing_char_rels: set[tuple[str, str, str]] = set(
        cur.execute(
            """
            SELECT parent_sha256, COALESCE(faction, ''), COALESCE(source_mod_id, '')
            FROM asset_relations
            WHERE relation_type = 'character_battle_model'
            """
        ).fetchall()
    )

    cur.execute(
        "SELECT mod_id, sha256 FROM files WHERE rel_path LIKE '%descr_character.txt'"
    )
    char_files_parsed = 0
    char_rels_added = 0
    rel_inserts: list[tuple[str, str, str, str, str]] = []

    for mod_id, file_sha in cur.fetchall():
        obj = object_path(objects_root, file_sha)
        if not obj.is_file():
            continue
        char_files_parsed += 1
        txt = obj.read_text(encoding="utf-8", errors="replace")
        for _ctype, faction, bm in parse_descr_character(txt):
            for mesh_sha in model_lookup.get((mod_id, bm.lower()), []):
                key = (mesh_sha, faction, mod_id)
                if key not in existing_char_rels:
                    existing_char_rels.add(key)
                    rel_inserts.append(
                        (mesh_sha, mesh_sha, "character_battle_model", faction, mod_id)
                    )

    if rel_inserts:
        cur.executemany(
            """
            INSERT INTO asset_relations (parent_sha256, child_sha256, relation_type, faction, source_mod_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            rel_inserts,
        )
        char_rels_added = len(rel_inserts)

    conn.commit()
    return {
        "units_updated": units_updated,
        "officer_atoms_added": officer_atoms_added,
        "char_files_parsed": char_files_parsed,
        "char_rels_added": char_rels_added,
    }
