"""Unit tests for m2tw_indexer.enrich_roles."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from m2tw_core.cas import sha256_file, store_object
from m2tw_indexer.enrich_roles import (
    enrich_roles_incrementally,
    parse_descr_character,
    parse_edu_officers_and_engine,
)


def test_parsers() -> None:
    raw_edu = """
type             Abtal Cavalry
soldier          Abtal_Cavalry, 32, 0, 1
officer          Mamluks
officer          eastern_captain_early_flag
engine           cannon
"""
    officers, engine = parse_edu_officers_and_engine(raw_edu)
    assert officers == ["Mamluks", "eastern_captain_early_flag"]
    assert engine == "cannon"

    char_txt = """
type\t\tnamed character
faction\t\tvenice
strat_model\tnorthern_leader
battle_model\tNorthern_General
"""
    parsed = parse_descr_character(char_txt)
    assert parsed == [("named character", "venice", "Northern_General")]


def test_enrich_roles_incrementally(tmp_path: Path) -> None:
    objects_dir = tmp_path / "objects"
    char_txt = "type named character\nfaction venice\nbattle_model Northern_General\n"
    char_file = tmp_path / "descr_character.txt"
    char_file.write_text(char_txt, encoding="utf-8")
    char_sha = sha256_file(char_file)
    store_object(char_file, objects_dir, char_sha)

    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE assets (sha256 TEXT PRIMARY KEY, kind TEXT, primary_mod_id TEXT, rig_family TEXT, size INTEGER);
        CREATE TABLE asset_mod_refs (sha256 TEXT, mod_id TEXT, rel_path TEXT);
        CREATE TABLE files (mod_id TEXT, rel_path TEXT, sha256 TEXT);
        CREATE TABLE unit_atoms (unit_id TEXT, atom_sha256 TEXT, role TEXT, PRIMARY KEY (unit_id, atom_sha256, role));
        CREATE TABLE unit_sources (mod_id TEXT, unit_key TEXT, unit_id TEXT);
        CREATE TABLE units (unit_id TEXT PRIMARY KEY, engine TEXT, doc_json TEXT);
        CREATE TABLE config_records (record_sha256 TEXT PRIMARY KEY, engine TEXT, kind TEXT, record_key TEXT, doc_json TEXT);
        CREATE TABLE mod_record_refs (mod_id TEXT, rel_path TEXT, kind TEXT, record_key TEXT, record_sha256 TEXT);
        CREATE TABLE asset_relations (parent_sha256 TEXT, child_sha256 TEXT, relation_type TEXT, faction TEXT, source_mod_id TEXT);
        """
    )

    off_sha = "1" * 64
    gen_sha = "2" * 64
    cur.execute("INSERT INTO asset_mod_refs VALUES (?, 'm1', 'data/unit_models/officers/off_lod0.mesh')", (off_sha,))
    cur.execute("INSERT INTO asset_mod_refs VALUES (?, 'm1', 'data/unit_models/_generals_and_captains/northern_general_lod0.mesh')", (gen_sha,))
    cur.execute("INSERT INTO files VALUES ('m1', 'data/descr_character.txt', ?)", (char_sha,))

    cur.execute("INSERT INTO config_records VALUES ('mdb1', 'm2ex', 'modeldb', 'Mamluks', ?)", (json.dumps({"name": "Mamluks", "meshes": ["unit_models/officers/off_lod0.mesh"]}),))
    cur.execute("INSERT INTO config_records VALUES ('mdb2', 'm2ex', 'modeldb', 'Northern_General', ?)", (json.dumps({"name": "Northern_General", "meshes": ["unit_models/_generals_and_captains/northern_general_lod0.mesh"]}),))
    cur.execute("INSERT INTO mod_record_refs VALUES ('m1', 'data/unit_models/battle_models.modeldb', 'modeldb', 'Mamluks', 'mdb1')")
    cur.execute("INSERT INTO mod_record_refs VALUES ('m1', 'data/unit_models/battle_models.modeldb', 'modeldb', 'Northern_General', 'mdb2')")

    cur.execute("INSERT INTO units VALUES ('u1', 'm2ex', ?)", (json.dumps({"category": "cavalry"}),))
    cur.execute("INSERT INTO unit_sources VALUES ('m1', 'Abtal Cavalry', 'u1')")
    cur.execute("INSERT INTO config_records VALUES ('edu1', 'm2ex', 'edu', 'Abtal Cavalry', ?)", (json.dumps({"raw_block": "type Abtal Cavalry\nofficer Mamluks\nengine cannon\n"}),))
    cur.execute("INSERT INTO mod_record_refs VALUES ('m1', 'data/export_descr_unit.txt', 'edu', 'abtal cavalry', 'edu1')")
    conn.commit()

    rep = enrich_roles_incrementally(conn, objects_dir)
    assert rep == {
        "units_updated": 1,
        "officer_atoms_added": 1,
        "char_files_parsed": 1,
        "char_rels_added": 1,
    }
    # Idempotent second run
    rep2 = enrich_roles_incrementally(conn, objects_dir)
    assert rep2 == {
        "units_updated": 0,
        "officer_atoms_added": 0,
        "char_files_parsed": 1,
        "char_rels_added": 0,
    }
