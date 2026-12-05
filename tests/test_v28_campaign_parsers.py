"""Unit tests for v2.8 atomic campaign, map, region, resource, climate, trait, and ancillary parsers."""

from __future__ import annotations

import gzip
import sqlite3
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.cas import object_path
from m2tw_indexer.parsers.campaign_data import (
    parse_ancillaries_text,
    parse_character_traits_text,
    parse_descr_climates_text,
    parse_descr_regions_text,
    parse_descr_sm_resources_text,
    parse_descr_strat_text,
)

_FACTORY_DB = Path("D:/M2TW_Dev/m2ex-data-vault/db/factory.db")
_OBJECTS_DIR = Path("D:/M2TW_Dev/m2ex-data-vault/objects")


def _load_vanilla_blob(rel_path: str) -> str | None:
    if not _FACTORY_DB.exists():
        return None
    con = sqlite3.connect(f"file:{_FACTORY_DB}?mode=ro", uri=True)
    try:
        row = con.execute(
            "SELECT sha256 FROM files WHERE mod_id = ? AND rel_path = ?",
            ("vanilla@m2tw", rel_path),
        ).fetchone()
        if not row:
            return None
        obj = object_path(_OBJECTS_DIR, row[0])
        if not obj.exists():
            return None
        raw = obj.read_bytes()
        try:
            raw = gzip.decompress(raw)
        except Exception:
            pass
        return raw.decode("utf-8", errors="replace")
    finally:
        con.close()


class TestV28CampaignParsersSynthetic(unittest.TestCase):
    def test_descr_regions_parser(self) -> None:
        txt = """
; Regions fixture
London_Province
    London
    england
    English_Rebels
    200 40 40
    grain, wool, explorers_guild
    5
    4
    religions { catholic 95 orthodox 0 islam 0 pagan 0 heretic 5 }

Desert_Outpost
    Oasis
    moors
    Berber_Rebels
    255 210 100
    none
    2
    1
    religions { catholic 5 islam 90 pagan 5 }
"""
        parsed = parse_descr_regions_text(txt)
        self.assertEqual(parsed["regions_order"], ["london_province", "desert_outpost"])
        lon = parsed["regions"]["london_province"]
        self.assertEqual(lon["region"], "London_Province")
        self.assertEqual(lon["settlement"], "London")
        self.assertEqual(lon["faction"], "england")
        self.assertEqual(lon["rebel_type"], "English_Rebels")
        self.assertEqual(lon["rgb"], {"r": 200, "g": 40, "b": 40})
        self.assertEqual(lon["resources"], ["grain", "wool", "explorers_guild"])
        self.assertEqual(lon["triumph_value"], 5)
        self.assertEqual(lon["farm_level"], 4)
        self.assertEqual(lon["religions"]["catholic"], 95)

        desert = parsed["regions"]["desert_outpost"]
        self.assertEqual(desert["resources"], [])

    def test_descr_sm_resources_parser_with_flags(self) -> None:
        txt = """
; Resources fixture
mine data\\models_strat\\resource_mine.CAS

type gold
trade_value 20
item data\\models_strat\\resource_gold.CAS
icon data\\ui\\resources\\resource_gold.tga
has_mine

type slaves
trade_value 4
item data/models_strat/resource_slaves.CAS
icon data/ui/resources/resource_slaves.tga
localised_name SLAVES_RES
is_slave
"""
        parsed = parse_descr_sm_resources_text(txt)
        self.assertEqual(parsed["mine_model"], "data/models_strat/resource_mine.CAS")
        self.assertEqual(parsed["resources_order"], ["gold", "slaves"])
        gold = parsed["resources"]["gold"]
        self.assertEqual(gold["trade_value"], 20)
        self.assertTrue(gold["has_mine"])
        self.assertFalse(gold["is_slave"])
        self.assertEqual(gold["item"], "data/models_strat/resource_gold.CAS")

        slaves = parsed["resources"]["slaves"]
        self.assertTrue(slaves["is_slave"])
        self.assertFalse(slaves["has_mine"])
        self.assertEqual(slaves["localised_name"], "SLAVES_RES")

    def test_descr_climates_parser(self) -> None:
        txt = """
climates
{
    mediterranean
    alpine
}

climate mediterranean
{
    colour 236 0 140
    heat 1
    strategy summer sparse_tree cypress_a.cas 11
    battle_vegetation
    dense_forest medi_dense_forest
    dense_scrub medi_dense_scrub
    battle_winter_vegetation
    dense_forest medi_winter_forest
    env_map data\\battlefield\\envmaps\\grass.dds
}
"""
        parsed = parse_descr_climates_text(txt)
        self.assertEqual(parsed["climates_order"], ["mediterranean", "alpine"])
        med = parsed["climates"]["mediterranean"]
        self.assertEqual(med["colour"], {"r": 236, "g": 0, "b": 140})
        self.assertEqual(med["heat"], 1)
        self.assertEqual(len(med["strategy"]), 1)
        self.assertEqual(med["strategy"][0]["model"], "cypress_a.cas")
        self.assertEqual(med["strategy"][0]["density"], 11)
        self.assertEqual(med["battle_vegetation"]["dense_forest"], "medi_dense_forest")
        self.assertEqual(med["battle_winter_vegetation"]["dense_forest"], "medi_winter_forest")
        self.assertEqual(med["env_map"], "data/battlefield/envmaps/grass.dds")

    def test_descr_strat_parser(self) -> None:
        txt = """
campaign imperial_campaign
playable
    england
    france
end
unlockable
    scotland
end
nonplayable
    slave
end

start_date 1080 summer
end_date 1530 winter
timescale 2.00
marian_reforms_disabled
brigand_spawn_value 20

resource coal, 69, 107

faction england, balanced smith random
ai_label catholic
denari 10000
denari_kings_purse 2500
settlement
{
    level large_town
    region London_Province
    year_founded 0
    population 3800
    plan_set default_set
    faction_creator england
    building
    {
        type core_building wooden_wall
    }
}
character William, named character, male, leader, age 50, x 109, y 147
traits Factionleader 1 , GoodCommander 2
ancillaries bard
army
unit NE Bodyguard exp 1 armour 0 weapon_lvl 0
unit Spear Militia exp 0 armour 0 weapon_lvl 0

faction_standings england, -0.2 france, scotland
faction_relationships england, at_war_with slave
core_attitudes england, -0.5 france
script campaign_script.txt
"""
        parsed = parse_descr_strat_text(txt)
        self.assertEqual(parsed["campaign"], "imperial_campaign")
        self.assertEqual(parsed["playable"], ["england", "france"])
        self.assertEqual(parsed["unlockable"], ["scotland"])
        self.assertEqual(parsed["nonplayable"], ["slave"])
        self.assertEqual(parsed["start_date"], "1080 summer")
        self.assertEqual(parsed["timescale"], 2.0)
        self.assertTrue(parsed["options"]["marian_reforms_disabled"])
        self.assertEqual(parsed["options"]["brigand_spawn_value"], 20)
        self.assertEqual(parsed["resources"], [{"type": "coal", "x": 69, "y": 107}])

        eng = parsed["factions"]["england"]
        self.assertEqual(eng["ai_personality"], "balanced smith random")
        self.assertEqual(eng["denari"], 10000)
        self.assertEqual(len(eng["settlements"]), 1)
        self.assertEqual(eng["settlements"][0]["region"], "London_Province")
        self.assertEqual(eng["settlements"][0]["buildings"], [{"type": "core_building", "level": "wooden_wall"}])
        self.assertEqual(len(eng["characters"]), 1)
        will = eng["characters"][0]
        self.assertEqual(will["name"], "William")
        self.assertTrue(will["is_leader"])
        self.assertEqual(will["age"], 50)
        self.assertEqual(will["x"], 109)
        self.assertEqual(will["y"], 147)
        self.assertEqual(will["traits"], [{"trait": "Factionleader", "level": 1}, {"trait": "GoodCommander", "level": 2}])
        self.assertEqual(will["ancillaries"], ["bard"])
        self.assertEqual(len(will["army"]), 2)
        self.assertEqual(will["army"][0]["unit"], "NE Bodyguard")
        self.assertEqual(will["army"][0]["exp"], 1)

        self.assertEqual(len(parsed["diplomacy"]["faction_standings"]), 1)
        self.assertEqual(parsed["diplomacy"]["faction_relationships"][0]["relationship"], "at_war_with")
        self.assertEqual(parsed["diplomacy"]["core_attitudes"][0]["attitude"], -0.5)
        self.assertEqual(parsed["scripts"], ["campaign_script.txt"])

    def test_character_traits_and_ancillaries_parsers(self) -> None:
        traits_txt = """
Trait GoodCommander
    Characters family
    AntiTraits BadCommander
    NoGoingBackLevel 2
    Level Promising_Commander
        Description Promising_Commander_desc
        EffectsDescription Promising_Commander_effects_desc
        GainMessage Promising_Commander_gain_desc
        LoseMessage Promising_Commander_lose_desc
        Threshold 1
        Effect Command 1

Trigger V0010_Crushing_Victory
    WhenToTest PostBattle
    Condition WasAttacker
          and WonBattle
    Affects GoodCommander 2 Chance 100
"""
        tp = parse_character_traits_text(traits_txt)
        self.assertIn("goodcommander", tp["traits"])
        gc = tp["traits"]["goodcommander"]
        self.assertEqual(gc["anti_traits"], ["BadCommander"])
        self.assertEqual(gc["no_going_back_level"], 2)
        self.assertEqual(len(gc["levels"]), 1)
        self.assertEqual(gc["levels"][0]["effects"], [{"attribute": "Command", "value": 1}])
        trig = tp["triggers"]["v0010_crushing_victory"]
        self.assertEqual(trig["when_to_test"], "PostBattle")
        self.assertEqual(len(trig["conditions"]), 2)
        self.assertEqual(trig["affects"], [{"trait": "GoodCommander", "points": 2, "chance": 100}])

        anc_txt = """
Ancillary accomplice
    Type Security
    Transferable 0
    Unique
    Image sex_yangman.tga
    ExcludeCultures mesoamerican, eastern_european
    Description accomplice_desc
    EffectsDescription accomplice_effects_desc
    Effect Subterfuge 1

Trigger sitting_around
    WhenToTest CharacterTurnEnd
    Condition IsGeneral
          and EndedInSettlement
    AcquireAncillary accomplice chance 15
"""
        ap = parse_ancillaries_text(anc_txt)
        self.assertIn("accomplice", ap["ancillaries"])
        acc = ap["ancillaries"]["accomplice"]
        self.assertFalse(acc["transferable"])
        self.assertTrue(acc["unique"])
        self.assertEqual(acc["exclude_cultures"], ["mesoamerican", "eastern_european"])
        self.assertEqual(acc["effects"], [{"attribute": "Subterfuge", "value": 1}])
        atrig = ap["triggers"]["sitting_around"]
        self.assertEqual(atrig["acquire"], [{"ancillary": "accomplice", "chance": 15}])


class TestV28CampaignParsersVanillaDB(unittest.TestCase):
    def test_vanilla_regions(self) -> None:
        text = _load_vanilla_blob("data/world/maps/base/descr_regions.txt")
        if text is None:
            self.skipTest("vanilla@m2tw descr_regions.txt not available in factory.db")
        parsed = parse_descr_regions_text(text)
        self.assertGreaterEqual(len(parsed["regions"]), 100)
        self.assertIn("inverness_province", parsed["regions"])
        inv = parsed["regions"]["inverness_province"]
        self.assertEqual(inv["faction"], "scotland")
        self.assertEqual(inv["rebel_type"], "English_Rebels")
        self.assertEqual(inv["rgb"], {"r": 20, "g": 25, "b": 225})

    def test_vanilla_resources(self) -> None:
        text = _load_vanilla_blob("data/descr_sm_resources.txt")
        if text is None:
            self.skipTest("vanilla@m2tw descr_sm_resources.txt not available in factory.db")
        parsed = parse_descr_sm_resources_text(text)
        self.assertGreaterEqual(len(parsed["resources"]), 15)
        self.assertTrue(parsed["resources"]["gold"]["has_mine"])
        self.assertTrue(parsed["resources"]["slaves"]["is_slave"])

    def test_vanilla_climates(self) -> None:
        text = _load_vanilla_blob("data/descr_climates.txt")
        if text is None:
            self.skipTest("vanilla@m2tw descr_climates.txt not available in factory.db")
        parsed = parse_descr_climates_text(text)
        self.assertGreaterEqual(len(parsed["climates"]), 10)
        self.assertIn("mediterranean", parsed["climates"])
        self.assertEqual(parsed["climates"]["mediterranean"]["heat"], 1)

    def test_vanilla_descr_strat(self) -> None:
        text = _load_vanilla_blob("data/world/maps/campaign/imperial_campaign/descr_strat.txt")
        if text is None:
            self.skipTest("vanilla@m2tw imperial_campaign/descr_strat.txt not available in factory.db")
        parsed = parse_descr_strat_text(text)
        self.assertEqual(parsed["campaign"], "imperial_campaign")
        self.assertIn("england", parsed["playable"])
        self.assertIn("england", parsed["factions"])
        self.assertGreater(len(parsed["factions"]["england"]["settlements"]), 0)
        self.assertGreater(len(parsed["factions"]["england"]["characters"]), 0)
        self.assertGreater(len(parsed["diplomacy"]["faction_standings"]), 0)
        self.assertGreater(len(parsed["diplomacy"]["faction_relationships"]), 0)

    def test_vanilla_traits_and_ancillaries(self) -> None:
        traits_txt = _load_vanilla_blob("data/export_descr_character_traits.txt")
        if traits_txt is None:
            self.skipTest("vanilla@m2tw export_descr_character_traits.txt not available in factory.db")
        tp = parse_character_traits_text(traits_txt)
        self.assertGreaterEqual(len(tp["traits"]), 100)
        self.assertGreaterEqual(len(tp["triggers"]), 100)
        self.assertIn("goodcommander", tp["traits"])

        anc_txt = _load_vanilla_blob("data/export_descr_ancillaries.txt")
        if anc_txt is None:
            self.skipTest("vanilla@m2tw export_descr_ancillaries.txt not available in factory.db")
        ap = parse_ancillaries_text(anc_txt)
        self.assertGreaterEqual(len(ap["ancillaries"]), 100)
        self.assertGreaterEqual(len(ap["triggers"]), 100)
        self.assertIn("accomplice", ap["ancillaries"])


if __name__ == "__main__":
    unittest.main()
