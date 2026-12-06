"""Unit tests for M2TW export_descr_character_traits.txt and export_descr_ancillaries.txt parsers."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_indexer.parsers.ancillaries import (
    ancillaries_from_json,
    ancillaries_to_json,
    parse_ancillaries_file,
    parse_ancillaries_text,
    serialize_ancillaries_file,
    serialize_ancillaries_text,
)
from m2tw_indexer.parsers.character_traits import (
    character_traits_from_json,
    character_traits_to_json,
    parse_character_traits_file,
    parse_character_traits_text,
    serialize_character_traits_file,
    serialize_character_traits_text,
)

SAMPLE_CHARACTER_TRAITS = """\
;------------------------------------------
; Realistic M2TW Character Traits Sample
;------------------------------------------
Trait GoodCommander
    Characters family, general ; only generals
    AntiTraits BadCommander, Coward
    NoGoingBackLevel 2

    Level Good_Commander
        Description Good_Commander_desc
        EffectsDescription Good_Commander_effects_desc
        GainMessage Good_Commander_gain_desc
        LoseMessage Good_Commander_lose_desc
        Epithet Good_Commander_epithet_desc
        Threshold 1

        Effect Command 1
        Effect TroopMorale 1

    Level Great_Commander
        Description Great_Commander_desc
        EffectsDescription Great_Commander_effects_desc
        Epithet Great_Commander_epithet_desc
        Threshold 3

        Effect Command 2
        Effect Authority 1

Trait SecretInformer
    Characters spy, assassin
    Hidden

    Level Secret_Informer_1
        Description Secret_Informer_1_desc
        EffectsDescription Secret_Informer_1_effects_desc
        Threshold 1

        Effect Subterfuge 1
        Effect Chivalry -1

;------------------------------------------
Trigger good_commander_battle
    WhenToTest PostBattle

    Condition IsGeneral
              and WonBattle
              and BattleOdds > 1.5
              and not Trait BadCommander > 0

    Affects GoodCommander  1  Chance  50
    Affects SecretInformer -1 Chance 25
"""

SAMPLE_ANCILLARIES = """\
;------------------------------------------
; Realistic M2TW Ancillaries Sample
;------------------------------------------
Ancillary tactical_handbook
    Type military
    Transferable 1
    Unique
    Image data\\ui\\ancillaries\\tactical_handbook.tga
    ExcludeCultures mesoamerican, eastern_european
    Description tactical_handbook_desc
    EffectsDescription tactical_handbook_effects_desc
    Effect Command 1
    Effect TroopMorale 1

Ancillary court_jester
    Type personal
    Transferable 0
    Image court_jester.tga
    Description court_jester_desc
    EffectsDescription court_jester_effects_desc
    Effect Authority 1
    Effect Piety -1

;------------------------------------------
Trigger tactical_handbook_trigger
    WhenToTest PostBattle

    Condition IsGeneral
              and WonBattle
              and not Ancillary tactical_handbook

    AcquireAncillary tactical_handbook  chance  15
"""


class TestTraitsAndAncillariesParsers(unittest.TestCase):
    def test_character_traits_parse_json_and_roundtrip(self) -> None:
        parsed = parse_character_traits_text(SAMPLE_CHARACTER_TRAITS)

        self.assertEqual(parsed["traits_order"], ["goodcommander", "secretinformer"])
        self.assertEqual(parsed["triggers_order"], ["good_commander_battle"])

        gc = parsed["traits"]["goodcommander"]
        self.assertEqual(gc["trait"], "GoodCommander")
        self.assertEqual(gc["characters"], ["family", "general"])
        self.assertEqual(gc["anti_traits"], ["BadCommander", "Coward"])
        self.assertEqual(gc["no_going_back_level"], 2)
        self.assertFalse(gc["hidden"])
        self.assertEqual(len(gc["levels"]), 2)
        self.assertEqual(gc["levels"][0]["level"], "Good_Commander")
        self.assertEqual(gc["levels"][0]["gain_message"], "Good_Commander_gain_desc")
        self.assertEqual(gc["levels"][0]["lose_message"], "Good_Commander_lose_desc")
        self.assertEqual(gc["levels"][0]["threshold"], 1)
        self.assertEqual(
            gc["levels"][0]["effects"],
            [{"attribute": "Command", "value": 1}, {"attribute": "TroopMorale", "value": 1}],
        )

        si = parsed["traits"]["secretinformer"]
        self.assertTrue(si["hidden"])
        self.assertIsNone(si["no_going_back_level"])
        self.assertEqual(si["levels"][0]["effects"][1], {"attribute": "Chivalry", "value": -1})

        trig = parsed["triggers"]["good_commander_battle"]
        self.assertEqual(trig["when_to_test"], "PostBattle")
        self.assertEqual(
            trig["conditions"],
            [
                "IsGeneral",
                "and WonBattle",
                "and BattleOdds > 1.5",
                "and not Trait BadCommander > 0",
            ],
        )
        self.assertEqual(
            trig["affects"],
            [
                {"trait": "GoodCommander", "points": 1, "chance": 50},
                {"trait": "SecretInformer", "points": -1, "chance": 25},
            ],
        )

        # Deterministic JSON roundtrip
        json_a = character_traits_to_json(parsed)
        json_b = character_traits_to_json(character_traits_from_json(json_a))
        self.assertEqual(json_a, json_b)

        # Text serialization roundtrip & idempotency
        serialized = serialize_character_traits_text(character_traits_from_json(json_a))
        reparsed = parse_character_traits_text(serialized)
        self.assertEqual(reparsed, parsed)
        self.assertEqual(serialize_character_traits_text(reparsed), serialized)

    def test_character_traits_file_roundtrip(self) -> None:
        parsed = parse_character_traits_text(SAMPLE_CHARACTER_TRAITS)
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "export_descr_character_traits.txt"
            serialize_character_traits_file(parsed, out_path)
            reloaded = parse_character_traits_file(out_path)
            self.assertEqual(reloaded, parsed)

    def test_ancillaries_parse_json_and_roundtrip(self) -> None:
        parsed = parse_ancillaries_text(SAMPLE_ANCILLARIES)

        self.assertEqual(parsed["ancillaries_order"], ["tactical_handbook", "court_jester"])
        self.assertEqual(parsed["triggers_order"], ["tactical_handbook_trigger"])

        th = parsed["ancillaries"]["tactical_handbook"]
        self.assertEqual(th["ancillary"], "tactical_handbook")
        self.assertEqual(th["type"], "military")
        self.assertTrue(th["transferable"])
        self.assertTrue(th["unique"])
        self.assertEqual(th["image"], "data/ui/ancillaries/tactical_handbook.tga")
        self.assertEqual(th["exclude_cultures"], ["mesoamerican", "eastern_european"])
        self.assertEqual(th["description"], "tactical_handbook_desc")
        self.assertEqual(th["effects_description"], "tactical_handbook_effects_desc")
        self.assertEqual(
            th["effects"],
            [{"attribute": "Command", "value": 1}, {"attribute": "TroopMorale", "value": 1}],
        )

        cj = parsed["ancillaries"]["court_jester"]
        self.assertFalse(cj["transferable"])
        self.assertFalse(cj["unique"])
        self.assertEqual(cj["effects"][1], {"attribute": "Piety", "value": -1})

        trig = parsed["triggers"]["tactical_handbook_trigger"]
        self.assertEqual(trig["when_to_test"], "PostBattle")
        self.assertEqual(
            trig["conditions"],
            ["IsGeneral", "and WonBattle", "and not Ancillary tactical_handbook"],
        )
        self.assertEqual(
            trig["acquire"],
            [{"ancillary": "tactical_handbook", "chance": 15}],
        )

        # Deterministic JSON roundtrip
        json_a = ancillaries_to_json(parsed)
        json_b = ancillaries_to_json(ancillaries_from_json(json_a))
        self.assertEqual(json_a, json_b)

        # Text serialization roundtrip & idempotency
        serialized = serialize_ancillaries_text(ancillaries_from_json(json_a))
        reparsed = parse_ancillaries_text(serialized)
        self.assertEqual(reparsed, parsed)
        self.assertEqual(serialize_ancillaries_text(reparsed), serialized)

    def test_ancillaries_file_roundtrip_and_edge_cases(self) -> None:
        parsed = parse_ancillaries_text(SAMPLE_ANCILLARIES)
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "export_descr_ancillaries.txt"
            serialize_ancillaries_file(parsed, out_path)
            reloaded = parse_ancillaries_file(out_path)
            self.assertEqual(reloaded, parsed)

        empty_traits = parse_character_traits_text("; only comments\n\n")
        self.assertEqual(serialize_character_traits_text(empty_traits), "")

        empty_anc = parse_ancillaries_text("; only comments\n\n")
        self.assertEqual(serialize_ancillaries_text(empty_anc), "")

        with self.assertRaises(ValueError):
            character_traits_from_json("[]")
        with self.assertRaises(ValueError):
            ancillaries_from_json("[]")


if __name__ == "__main__":
    unittest.main()
