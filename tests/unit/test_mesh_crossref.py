"""Unit tests for m2tw_indexer.mesh_crossref."""
from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path

from m2tw_indexer.mesh_crossref import (
    export_mesh_crossref,
    get_mesh_crossref_detail,
    query_mesh_crossrefs,
)


def _seed_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE assets (sha256 TEXT PRIMARY KEY, kind TEXT, primary_mod_id TEXT, rig_family TEXT, size INTEGER);
        CREATE TABLE asset_mod_refs (sha256 TEXT, mod_id TEXT, rel_path TEXT);
        CREATE TABLE unit_atoms (unit_id TEXT, atom_sha256 TEXT, role TEXT);
        CREATE TABLE unit_sources (mod_id TEXT, unit_key TEXT, unit_id TEXT);
        CREATE TABLE units (unit_id TEXT PRIMARY KEY, engine TEXT, doc_json TEXT);
        """
    )
    sha1 = "a" * 64
    sha2 = "b" * 64
    cur.execute("INSERT INTO assets VALUES (?, 'geometry', 'dlv_ext@6.2', 'humanoid_std', 1024)", (sha1,))
    cur.execute("INSERT INTO assets VALUES (?, 'geometry', 'rocss_m2ex@1.00', 'humanoid_std', 2048)", (sha2,))
    sha1_lod1 = "c" * 64
    cur.execute("INSERT INTO assets VALUES (?, 'geometry', 'dlv_ext@6.2', 'humanoid_std', 512)", (sha1_lod1,))
    cur.execute("INSERT INTO asset_mod_refs VALUES (?, 'dlv_ext@6.2', 'data/unit_models/_units/mongol_khorchi_lod0.mesh')", (sha1,))
    cur.execute("INSERT INTO asset_mod_refs VALUES (?, 'dlv_ext@6.2', 'data/unit_models/_units/mongol_khorchi_lod1.mesh')", (sha1_lod1,))
    cur.execute("INSERT INTO asset_mod_refs VALUES (?, 'sship@0.99b3', 'data/unit_models/_units/khorchi_lod0.mesh')", (sha1,))
    cur.execute("INSERT INTO asset_mod_refs VALUES (?, 'rocss_m2ex@1.00', 'data/unit_models/_units/teuton_knight_lod0.mesh')", (sha2,))

    cur.execute("INSERT INTO units VALUES ('u1', 'm2ex', ?)", (json.dumps({"category": "cavalry", "unit_class": "missile", "ownership": ["mongols"]}),))
    cur.execute("INSERT INTO units VALUES ('u2', 'm2ex', ?)", (json.dumps({"category": "cavalry", "unit_class": "missile", "ownership": ["mongols", "timurids"]}),))
    cur.execute("INSERT INTO units VALUES ('u3', 'm2ex', ?)", (json.dumps({"category": "cavalry", "unit_class": "heavy", "ownership": ["teutonic_order"]}),))

    cur.execute("INSERT INTO unit_sources VALUES ('dlv_ext@6.2', 'Mongol Heavy Archers', 'u1')")
    cur.execute("INSERT INTO unit_sources VALUES ('sship@0.99b3', 'Khorchi Horse Archers', 'u2')")
    cur.execute("INSERT INTO unit_sources VALUES ('rocss_m2ex@1.00', 'Teutonic Knights', 'u3')")

    cur.execute("INSERT INTO unit_atoms VALUES ('u1', ?, 'geometry')", (sha1,))
    cur.execute("INSERT INTO unit_atoms VALUES ('u2', ?, 'geometry')", (sha1,))
    cur.execute("INSERT INTO unit_atoms VALUES ('u3', ?, 'geometry')", (sha2,))
    conn.commit()
    return conn


def test_query_and_detail_mesh_crossrefs() -> None:
    conn = _seed_db()
    res = query_mesh_crossrefs(conn, q="khorchi", min_mods=2, only_with_units=True)
    assert res["total"] == 1
    item = res["items"][0]
    assert item["unit_mod_count"] == 2
    assert item["unit_count"] == 2
    assert item["lod_count"] == 2
    assert "lod0" in item["lods"]
    assert "lod1" in item["lods"]
    assert "dlv_ext@6.2" in item["usages_by_mod"]
    assert "sship@0.99b3" in item["usages_by_mod"]
    assert "mongols" in item["inferred"]["top_factions"]

    detail = get_mesh_crossref_detail(conn, "a" * 64)
    assert detail is not None
    assert detail["mod_count"] == 2


def test_export_mesh_crossref(tmp_path: Path) -> None:
    conn = _seed_db()
    jp = tmp_path / "mesh.json"
    cp = tmp_path / "mesh.csv"
    rep = export_mesh_crossref(conn, json_path=jp, csv_path=cp, unit_models_only=True)
    assert rep["total_meshes"] == 2
    assert rep["with_unit_links"] == 2
    data = json.loads(jp.read_text(encoding="utf-8"))
    assert data["total_meshes"] == 2
    with cp.open("r", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    assert len(rows) == 3  # header + 2 meshes
