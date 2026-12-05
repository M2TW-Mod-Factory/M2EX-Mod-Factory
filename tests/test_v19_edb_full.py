"""Tests for full lossless EDB roundtrip, `export_buildings.txt` UTF-16LE parser, and 5-culture icon matching."""

from __future__ import annotations

import pathlib
import sqlite3
import unittest

from m2tw_core.i18n import encode_m2tw_utf16le
from m2tw_indexer.parsers.buildings_text import (
    BUILDING_CULTURES,
    match_building_icon_paths,
    parse_export_buildings_text,
    serialize_export_buildings_text,
)
from m2tw_indexer.parsers.edb import (
    merge_unit_recruits_into_edb,
    parse_edb_full,
    parse_edb_text,
    serialize_edb_building,
    serialize_edb_file,
)

_VAULT_DB = pathlib.Path(r"D:\M2TW_Dev\m2ex-data-vault\db\factory.db")
_VAULT_OBJECTS = pathlib.Path(r"D:\M2TW_Dev\m2ex-data-vault\objects")


def _read_vault_rel(rel_path: str) -> bytes | None:
    if not _VAULT_DB.exists():
        return None
    conn = sqlite3.connect(_VAULT_DB)
    try:
        row = conn.execute("SELECT sha256 FROM files WHERE rel_path = ?", (rel_path,)).fetchone()
    finally:
        conn.close()
    if not row:
        return None
    sha = row[0]
    for cand in (_VAULT_OBJECTS / sha[:2] / sha[2:4] / sha, _VAULT_OBJECTS / sha[:2] / sha, _VAULT_OBJECTS / sha):
        if cand.exists():
            return cand.read_bytes()
    return None


class TestV19EdbFull(unittest.TestCase):
    def test_synthetic_edb_full_roundtrip_all_constructs(self) -> None:
        sample = """hidden_resources sparta rome italy

building temple_catholic
{
    convert_to temple_catholic_castle
    religion catholic
    levels small_church church
    {
        small_church city requires factions { england, france, }
        {
            convert_to 0
            capability
            {
                recruit_pool "Town Militia"  1   0.2   2  0  requires factions { england, }
                happiness_bonus bonus 1
            }
            faction_capability
            {
                construction_cost_bonus_stone bonus 20
            }
            material wooden
            construction 2
            cost 800
            settlement_min town
            upgrades
            {
                church
            }
        }
        church city
        {
            capability
            {
                religion_level bonus 2
            }
            construction 3
            cost 1600
            settlement_min large_town
        }
    }
    plugins
    {
        sample_plugin 1
    }
}
"""
        doc1 = parse_edb_full(sample)
        self.assertEqual(doc1["hidden_resources"], ["sparta", "rome", "italy"])
        self.assertEqual(doc1["buildings_order"], ["temple_catholic"])
        b_doc = doc1["buildings"]["temple_catholic"]
        self.assertEqual(b_doc["convert_to"], "temple_catholic_castle")
        self.assertEqual(b_doc["religion"], "catholic")
        self.assertTrue(b_doc["has_plugins"])
        self.assertEqual(b_doc["plugins"], ["sample_plugin 1"])
        lvl = b_doc["levels"]["small_church"]
        self.assertEqual(lvl["props"]["convert_to"], 0)
        self.assertEqual(lvl["faction_capabilities"], ["construction_cost_bonus_stone bonus 20"])

        rendered = serialize_edb_file(doc1)
        doc2 = parse_edb_full(rendered)
        self.assertEqual(doc1, doc2)

    def test_backward_compatible_parse_merge_serialize(self) -> None:
        sample = """building barracks
{
    levels town_watch
    {
        town_watch city
        {
            capability
            {
                happiness_bonus bonus 1
            }
            construction 2
            cost 600
            settlement_min town
        }
    }
}
"""
        parsed = parse_edb_text(sample)
        merge_unit_recruits_into_edb(
            parsed,
            [{"building": "barracks", "level": "town_watch", "unit": "Spear Militia", "factions": ["england"]}],
        )
        rendered = serialize_edb_building(parsed["barracks"])
        reparsed = parse_edb_text(rendered)
        self.assertEqual(reparsed["barracks"]["levels"]["town_watch"]["recruit_pools"][0]["unit"], "Spear Militia")

    def test_export_buildings_text_utf16le_and_icon_matching(self) -> None:
        sample_txt = "¬ M2TW strings\n{abbey_northern_european}Abbey\n{abbey_northern_european_desc}Large church\\nSecond line\n"
        raw_utf16 = encode_m2tw_utf16le(sample_txt)
        parsed = parse_export_buildings_text(raw_utf16)
        self.assertEqual(parsed["abbey_northern_european"], "Abbey")
        self.assertEqual(parsed["abbey_northern_european_desc"], "Large church\\nSecond line")

        re_bytes = serialize_export_buildings_text(parsed)
        self.assertTrue(re_bytes.startswith(b"\xff\xfe"))
        self.assertEqual(parse_export_buildings_text(re_bytes), parsed)

        # Also verify BOM-less UTF-16LE
        self.assertEqual(parse_export_buildings_text(re_bytes[2:]), parsed)

        paths = [
            f"Data\\UI\\{c}\\buildings\\#{c}_abbey.tga" if c == "northern_european" else f"data/ui/{c}/buildings/#{c}_abbey.tga"
            for c in BUILDING_CULTURES
        ]
        paths.append("data/ui/northern_european/buildings/#northern_european_abbey_constructed.tga")
        matched = match_building_icon_paths(["abbey", "missing_lvl"], paths, include_constructed=True)
        self.assertIn("abbey", matched)
        self.assertNotIn("missing_lvl", matched)
        for c in BUILDING_CULTURES:
            self.assertIn(c, matched["abbey"])
        self.assertIn("northern_european_constructed", matched["abbey"])

    def test_vanilla_edb_and_buildings_text_roundtrip(self) -> None:
        edb_raw = _read_vault_rel("data/export_descr_buildings.txt")
        eb_raw = _read_vault_rel("data/text/english/export_buildings.txt")
        if edb_raw is None or eb_raw is None:
            self.skipTest("Vanilla vault not present")

        edb_txt = edb_raw.decode("utf-8", errors="replace")
        doc1 = parse_edb_full(edb_txt)
        self.assertEqual(len(doc1["buildings"]), 64)
        self.assertGreaterEqual(len(doc1["hidden_resources"]), 15)
        self.assertEqual(doc1["buildings"]["core_building"]["convert_to"], "core_castle_building")
        self.assertEqual(doc1["buildings"]["temple_catholic"]["religion"], "catholic")

        rendered = serialize_edb_file(doc1)
        doc2 = parse_edb_full(rendered)
        self.assertEqual(doc1, doc2)

        eb_entries = parse_export_buildings_text(eb_raw)
        self.assertGreater(len(eb_entries), 3900)
        self.assertEqual(eb_entries["abbey_northern_european"], "Abbey")
        eb_roundtrip = parse_export_buildings_text(serialize_export_buildings_text(eb_entries))
        self.assertEqual(eb_entries, eb_roundtrip)

        conn = sqlite3.connect(_VAULT_DB)
        try:
            tga_paths = [
                r[0]
                for r in conn.execute("SELECT rel_path FROM files WHERE rel_path LIKE 'data/ui/%/buildings/%.tga'").fetchall()
            ]
        finally:
            conn.close()
        all_levels = [lvl for b_doc in doc1["buildings"].values() for lvl in b_doc["levels"].keys()]
        matched = match_building_icon_paths(all_levels, tga_paths)
        self.assertEqual(len(matched), len(set(all_levels)))


if __name__ == "__main__":
    unittest.main()
