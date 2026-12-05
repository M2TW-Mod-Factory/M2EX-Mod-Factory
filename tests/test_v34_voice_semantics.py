"""Unit tests for v3.4 M2TW Voice Event Semantic Lookup Database."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_indexer.parsers.sounds import parse_sounds_text
from m2tw_indexer.voice_semantics import (
    COMPANION_VOICE_REL_PATHS,
    DEFAULT_FACTORY_DB,
    DEFAULT_MANIFEST_PATH,
    DEFAULT_VAULT_OBJECTS,
    UNITS_VOICE_REL_PATH,
    VALID_CATEGORIES,
    VALID_TONES,
    VOICE_SEMANTIC_TABLE,
    build_voice_semantics_manifest,
    extract_voice_observations,
    load_vault_text_readonly,
    lookup_vocal_semantics,
    normalize_vocal_key,
)


class TestV34VoiceSemantics(unittest.TestCase):
    def test_table_and_lookup_helpers(self) -> None:
        self.assertEqual(len(VOICE_SEMANTIC_TABLE), 136)
        self.assertEqual(normalize_vocal_key("Unit_Move confirm"), "Unit_Move")
        self.assertEqual(normalize_vocal_key("  Group_Created  "), "Group_Created")

        direct = lookup_vocal_semantics("Unit_Move")
        with_flag = lookup_vocal_semantics("Unit_Move confirm")
        self.assertIsNotNone(direct)
        self.assertEqual(direct, with_flag)
        self.assertEqual(direct["vocal_key"], "Unit_Move")
        self.assertEqual(direct["category"], "unit_order")
        self.assertIsNone(lookup_vocal_semantics("Nonexistent_Vocal_Key"))

    def test_manifest_covers_all_136_vanilla_vocal_keys(self) -> None:
        if not DEFAULT_FACTORY_DB.is_file():
            self.skipTest("factory.db not available")

        units_text, _ = load_vault_text_readonly(
            UNITS_VOICE_REL_PATH,
            db_path=DEFAULT_FACTORY_DB,
            objects_dir=DEFAULT_VAULT_OBJECTS,
        )
        parsed = parse_sounds_text(units_text, source_name=UNITS_VOICE_REL_PATH)
        vanilla_keys = {
            normalize_vocal_key(ev["context"]["vocal"])
            for ev in parsed["events"]
            if ev.get("context", {}).get("vocal")
        }
        self.assertEqual(len(vanilla_keys), 136)

        self.assertTrue(
            DEFAULT_MANIFEST_PATH.is_file(),
            f"Manifest not found at {DEFAULT_MANIFEST_PATH}",
        )
        manifest = json.loads(DEFAULT_MANIFEST_PATH.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "m2tw-voice-semantics/v1")
        self.assertEqual(manifest["vocal_count"], 136)
        self.assertEqual(set(manifest["vocals"].keys()), vanilla_keys)

        for rel_path in COMPANION_VOICE_REL_PATHS:
            self.assertIn(rel_path, manifest["companion_sources"])
            self.assertGreater(manifest["companion_sources"][rel_path]["event_count"], 0)

        for key, entry in manifest["vocals"].items():
            self.assertEqual(entry["vocal_key"], key)
            self.assertIn(entry["category"], VALID_CATEGORIES)
            self.assertIn(entry["tone"], VALID_TONES)
            self.assertIsInstance(entry["semantic_intent"], str)
            self.assertTrue(entry["semantic_intent"].strip(), f"Empty semantic_intent for {key}")

            en_tpls = entry["en_templates"]
            zh_tpls = entry["zh_tw_templates"]
            self.assertIsInstance(en_tpls, list)
            self.assertIsInstance(zh_tpls, list)
            self.assertGreaterEqual(len(en_tpls), 2, f"Need >=2 en_templates for {key}")
            self.assertGreaterEqual(len(zh_tpls), 2, f"Need >=2 zh_tw_templates for {key}")
            self.assertEqual(len(set(en_tpls)), len(en_tpls), f"Duplicate en_templates for {key}")
            self.assertEqual(len(set(zh_tpls)), len(zh_tpls), f"Duplicate zh_tw_templates for {key}")
            for t in en_tpls + zh_tpls:
                self.assertIsInstance(t, str)
                self.assertTrue(t.strip())

            self.assertGreater(len(entry["observed_accents"]), 0)
            self.assertGreater(len(entry["observed_classes"]), 0)
            self.assertGreater(entry["vanilla_sample_count"], 0)

    def test_extract_and_build_match_manifest(self) -> None:
        if not DEFAULT_FACTORY_DB.is_file():
            self.skipTest("factory.db not available")

        units_text, _ = load_vault_text_readonly(UNITS_VOICE_REL_PATH)
        obs = extract_voice_observations(units_text)
        self.assertEqual(len(obs), 136)

        rebuilt = build_voice_semantics_manifest()
        on_disk = json.loads(Path(DEFAULT_MANIFEST_PATH).read_text(encoding="utf-8"))
        self.assertEqual(rebuilt, on_disk)


if __name__ == "__main__":
    unittest.main()
