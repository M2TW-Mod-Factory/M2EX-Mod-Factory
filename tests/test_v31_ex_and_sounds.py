"""Unit tests for v3.1 M2EX `*_ex` config parsers and M2TW Sounds/Voice parsers."""

from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_indexer.parsers.m2ex_configs import (
    parse_campaign_ai_db_ex_file,
    parse_campaign_ai_db_ex_text,
    parse_descr_strategy_lighting_ex_file,
    parse_descr_strategy_lighting_ex_text,
    parse_descr_water_effects_ex_file,
    parse_descr_water_effects_ex_text,
    parse_descr_water_ex_file,
    parse_descr_water_ex_text,
)
from m2tw_indexer.parsers.sounds import parse_sounds_file, parse_sounds_text

_FACTORY_DB = Path("D:/M2TW_Dev/m2ex-data-vault/db/factory.db")
_VAULT_OBJECTS = Path("D:/M2TW_Dev/m2ex-data-vault/objects")


def _load_vault_blob(mod_id: str, rel_path: str) -> bytes | None:
    if not _FACTORY_DB.is_file():
        return None
    conn = sqlite3.connect(f"file:{_FACTORY_DB}?mode=ro", uri=True)
    try:
        row = conn.execute(
            "SELECT sha256 FROM files WHERE mod_id = ? AND rel_path = ?",
            (mod_id, rel_path),
        ).fetchone()
        if not row:
            return None
        sha = row[0]
        blob_path = _VAULT_OBJECTS / sha[:2] / sha
        return blob_path.read_bytes() if blob_path.is_file() else None
    finally:
        conn.close()


class TestV31M2exConfigs(unittest.TestCase):
    def test_campaign_ai_db_ex_synthetic_and_missing(self) -> None:
        xml_text = """<?xml version="1.0"?>
<root>
    <trusted_ally_fs_threshold float="0.5"/>
    <trusted_ally_enemy_auto_war bool="false"/>
    <invade_priority_gs_modifier float="-200.0f"/>
    <invade_priority_min int="50"/>
    <faction_ai_label name="default">
        <defend_decisions>
            <decision_entry>
                <min_entry target_faction="slave" num_settlements="1"/>
                <max_entry target_faction="slave"/>
                <faction_attitude at_war="true" defense="defend_minimal"/>
            </decision_entry>
        </defend_decisions>
        <invasion_decisions>
            <decision_entry>
                <min_entry stance="AtWar" turn_number="5"/>
                <faction_attitude invade_priority="500"/>
            </decision_entry>
        </invasion_decisions>
    </faction_ai_label>
</root>
"""
        parsed = parse_campaign_ai_db_ex_text(xml_text)
        self.assertTrue(parsed["present"])
        self.assertEqual(parsed["globals"]["trusted_ally_fs_threshold"], 0.5)
        self.assertIs(parsed["globals"]["trusted_ally_enemy_auto_war"], False)
        self.assertEqual(parsed["globals"]["invade_priority_gs_modifier"], -200.0)
        self.assertEqual(parsed["globals"]["invade_priority_min"], 50)
        self.assertEqual(parsed["label_count"], 1)
        self.assertEqual(parsed["decision_count"], 2)

        default_lbl = parsed["faction_labels"]["default"]
        self.assertEqual(default_lbl["defend_decisions"][0]["min_entry"]["target_faction"], "slave")
        self.assertIs(default_lbl["defend_decisions"][0]["faction_attitude"]["at_war"], True)
        self.assertEqual(default_lbl["invasion_decisions"][0]["faction_attitude"]["invade_priority"], 500)

        with tempfile.TemporaryDirectory() as td:
            missing = parse_campaign_ai_db_ex_file(Path(td) / "missing.xml")
            self.assertFalse(missing["present"])

    def test_descr_water_ex_synthetic(self) -> None:
        text = """
; comment
default
{
    shallow_color 40, 120, 110
    foam_texture terrain\\water_ex\\foam.tga
    beaufort 2
    weather storm blizzard
    {
        beaufort 4.5
        tint_brightness 0.7
    }
    ambient
    {
        default
        {
            ambient_transparency 0.5
        }
        texture water_bump
        {
            roughness 0.1
        }
    }
}
climate desert
{
    shallow_color 60, 130, 115
}
"""
        parsed = parse_descr_water_ex_text(text)
        self.assertTrue(parsed["present"])
        self.assertEqual(parsed["default"]["settings"]["shallow_color"], [40, 120, 110])
        self.assertEqual(parsed["default"]["settings"]["foam_texture"], "terrain/water_ex/foam.tga")
        self.assertEqual(parsed["textures"], ["terrain/water_ex/foam.tga"])
        self.assertEqual(len(parsed["default"]["children"]), 2)
        self.assertEqual(parsed["default"]["children"][0]["targets"], ["storm", "blizzard"])
        self.assertEqual(parsed["default"]["children"][0]["settings"]["beaufort"], 4.5)
        self.assertIn("desert", parsed["climates"])

    def test_descr_water_effects_ex_synthetic(self) -> None:
        text = """
settings
{
    definition ripples
    {
        default
        {
            quality ultra
            displace_max 0.125
        }
        class wading modifies default
        {
            foam 0.6
        }
    }
}
effect elephant_water_ripple
{
    type ripple
    {
        class wading
        strength [ 0.15 0.5 ]
        size 1.8 4.0
    }
}
effect_set elephant_water_trail
{
    elephant_water_ripple
    elephant_water_foam
}
"""
        parsed = parse_descr_water_effects_ex_text(text)
        self.assertTrue(parsed["present"])
        self.assertEqual(parsed["settings"]["ripples"]["default"]["quality"], "ultra")
        self.assertEqual(parsed["settings"]["ripples"]["classes"]["wading"]["modifies"], "default")
        self.assertEqual(parsed["settings"]["ripples"]["classes"]["wading"]["params"]["foam"], 0.6)
        self.assertEqual(parsed["effect_count"], 1)
        self.assertEqual(parsed["effects"]["elephant_water_ripple"]["type"], "ripple")
        self.assertEqual(parsed["effects"]["elephant_water_ripple"]["params"]["strength"], [0.15, 0.5])
        self.assertEqual(parsed["effect_sets"]["elephant_water_trail"], ["elephant_water_ripple", "elephant_water_foam"])

    def test_descr_strategy_lighting_ex_synthetic(self) -> None:
        text = """
; linear space
ambient_colour 0.2176 0.2176 0.2373
diffuse_direction -1.0 -1.0 1.0
exposure 1.0
ao_strength 0.45
"""
        parsed = parse_descr_strategy_lighting_ex_text(text)
        self.assertTrue(parsed["present"])
        self.assertEqual(parsed["key_count"], 4)
        self.assertEqual(parsed["settings"]["ambient_colour"], [0.2176, 0.2176, 0.2373])
        self.assertEqual(parsed["settings"]["diffuse_direction"], [-1.0, -1.0, 1.0])
        self.assertEqual(parsed["settings"]["exposure"], 1.0)
        self.assertEqual(parsed["settings"]["ao_strength"], 0.45)

    def test_m2ex_vault_blobs_readonly(self) -> None:
        ai_blob = _load_vault_blob("m2ex@1.5.3.0", "data/descr_campaign_ai_db_ex.xml")
        water_blob = _load_vault_blob("m2ex@1.5.3.0", "data/descr_water_ex.txt")
        effects_blob = _load_vault_blob("m2ex@1.5.3.0", "data/descr_water_effects_ex.txt")
        light_blob = _load_vault_blob("m2ex@1.5.3.0", "data/descr_strategy_lighting_ex.txt")
        if not all((ai_blob, water_blob, effects_blob, light_blob)):
            self.skipTest("m2ex@1.5.3.0 vault blobs not available")

        ai = parse_campaign_ai_db_ex_text(ai_blob.decode("utf-8", errors="replace"))
        self.assertGreaterEqual(ai["label_count"], 4)
        self.assertIn("default", ai["faction_labels"])
        self.assertGreater(ai["decision_count"], 50)

        water = parse_descr_water_ex_text(water_blob.decode("utf-8", errors="replace"))
        self.assertIsNotNone(water["default"])
        self.assertGreater(water["block_count"], 10)

        effects = parse_descr_water_effects_ex_text(effects_blob.decode("utf-8", errors="replace"))
        self.assertIn("ripples", effects["settings"])
        self.assertGreater(effects["effect_count"], 5)
        self.assertGreater(effects["effect_set_count"], 5)

        light = parse_descr_strategy_lighting_ex_text(light_blob.decode("utf-8", errors="replace"))
        self.assertIn("ambient_colour", light["settings"])
        self.assertIn("ao_strength", light["settings"])


class TestV31SoundsParsers(unittest.TestCase):
    def test_sounds_synthetic_banks_events_and_refs(self) -> None:
        text = """
DEFAULT: 1d priority 250 volume -30 streamed
required_samples_cutoff 2
include descr_sounds_music.txt
source export_descr_sounds_units_voice.txt

event Rocket_Launcher_Fire mindist 15 priority 240
    folder data\\sounds\\SFX\\Siege
    RL_fire_01 volume -5
    RL_fire_02
end

BANK: unit_voice
    accent English
    class General
    vocal Group_Created
    event
        folder data/sounds/Voice/Human/Battle_Map
        English_General_Group_Created_1.wav
        English_General_Group_Created_2.wav
    end
"""
        parsed = parse_sounds_text(text, source_name="synthetic.txt")
        self.assertTrue(parsed["present"])
        self.assertEqual(parsed["globals"]["required_samples_cutoff"], 2)
        self.assertEqual(parsed["includes"], ["descr_sounds_music.txt"])
        self.assertEqual(parsed["sources"], ["export_descr_sounds_units_voice.txt"])
        self.assertEqual(parsed["bank_count"], 1)
        self.assertEqual(parsed["event_count"], 2)
        self.assertEqual(parsed["audio_ref_count"], 4)
        self.assertIn("data/sounds/SFX/Siege/RL_fire_01", parsed["audio_refs"])
        self.assertIn(
            "data/sounds/Voice/Human/Battle_Map/English_General_Group_Created_1.wav",
            parsed["audio_refs"],
        )

        top_ev = parsed["events"][0]
        self.assertEqual(top_ev["name"], "Rocket_Launcher_Fire")
        self.assertEqual(top_ev["modifiers"]["mindist"], 15)
        self.assertEqual(top_ev["samples"][0]["modifiers"]["volume"], -5)

        bank_ev = parsed["banks"]["unit_voice"]["events"][0]
        self.assertIsNone(bank_ev["name"])
        self.assertEqual(bank_ev["context"]["accent"], "English")
        self.assertEqual(bank_ev["context"]["class"], "General")
        self.assertEqual(bank_ev["context"]["vocal"], "Group_Created")

        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "descr_sounds_test.txt"
            p.write_text(text, encoding="utf-8")
            from_file = parse_sounds_file(p)
            self.assertEqual(from_file["event_count"], 2)
            missing = parse_sounds_file(Path(td) / "missing.txt")
            self.assertFalse(missing["present"])

    def test_sounds_accents_synthetic(self) -> None:
        text = """
accent English
    factions england, normans, saxons
accent Scottish
    factions scotland
"""
        parsed = parse_sounds_text(text)
        self.assertEqual(parsed["accents"]["English"], ["england", "normans", "saxons"])
        self.assertEqual(parsed["accents"]["Scottish"], ["scotland"])

    def test_vanilla_sounds_blobs_readonly(self) -> None:
        main_blob = _load_vault_blob("vanilla@m2tw", "data/descr_sounds.txt")
        accents_blob = _load_vault_blob("vanilla@m2tw", "data/descr_sounds_accents.txt")
        voice_blob = _load_vault_blob("vanilla@m2tw", "data/export_descr_sounds_units_voice.txt")
        weapons_blob = _load_vault_blob("vanilla@m2tw", "data/descr_sounds_weapons.txt")
        if not all((main_blob, accents_blob, voice_blob, weapons_blob)):
            self.skipTest("vanilla@m2tw sound vault blobs not available")

        main = parse_sounds_text(main_blob.decode("utf-8", errors="replace"), source_name="descr_sounds.txt")
        self.assertGreater(len(main["includes"]), 20)

        accents = parse_sounds_text(accents_blob.decode("utf-8", errors="replace"))
        self.assertIn("English", accents["accents"])

        voice = parse_sounds_text(voice_blob.decode("utf-8", errors="replace"))
        self.assertIn("unit_voice", voice["banks"])
        self.assertGreater(voice["event_count"], 1000)
        self.assertGreater(voice["audio_ref_count"], 1000)

        weapons = parse_sounds_text(weapons_blob.decode("utf-8", errors="replace"))
        self.assertIn("weapon_hit", weapons["banks"])
        self.assertGreater(weapons["event_count"], 100)


if __name__ == "__main__":
    unittest.main()
