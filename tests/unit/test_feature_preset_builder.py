"""Tests for Smart Feature Preset Builder & Cross-Table Validator."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from orchestrator.feature_preset_builder import (
    seed_feature_defaults_from_base,
    validate_enabled_features,
)
from orchestrator.mod_exporter import compile_mod_from_spec_json


class TestFeaturePresetBuilder(unittest.TestCase):
    def test_seed_feature_defaults_from_base_with_overrides(self) -> None:
        factions_override = {
            "england": {"faction": "england", "culture": "northern_european"},
            "france": {"faction": "france", "culture": "southern_european"},
        }
        strat_override = {
            "factions": {
                "england": {"settlements": [{"region": "London"}, {"region": "York"}]},
                "france": {"settlements": [{"region": "Paris"}]},
            }
        }
        seeded = seed_feature_defaults_from_base(
            None,
            "vanilla@m2tw",
            {
                "aor_ethnicity": True,
                "hoi_logistics_refit": True,
                "vassal_tribute_rebellion": True,
                "reserve_tag_switch": True,
            },
            factions_override=factions_override,
            strat_override=strat_override,
        )

        self.assertEqual(
            seeded["features"],
            {
                "aor_ethnicity": True,
                "hoi_logistics_refit": True,
                "vassal_tribute_rebellion": True,
                "reserve_tag_switch": True,
            },
        )
        logi = seeded["logistics"]
        self.assertEqual(
            logi["faction_ethnicity"],
            {"england": "northern_european", "france": "southern_european"},
        )
        self.assertEqual(
            logi["settlement_ethnicity"],
            {
                "London": {"northern_european": 1.0},
                "York": {"northern_european": 1.0},
                "Paris": {"southern_european": 1.0},
            },
        )
        self.assertEqual(logi["aor_units"], {})
        self.assertEqual(logi["aor_to_standard_map"], {})
        self.assertEqual(logi["base_cap"], 250.0)
        self.assertEqual(logi["refit_chains"], {})
        self.assertEqual(logi["equip_gated_units"], {})
        self.assertTrue(logi["ai_auto_refit"])
        self.assertEqual(logi["vassal_tribute_ratio"], 0.25)
        self.assertEqual(logi["decline_region_threshold"], 4)
        self.assertEqual(seeded["reincarnation_rules"], [])

    def test_validate_enabled_features_catches_missing_and_invalid_deps(self) -> None:
        # 1. Missing dependencies across all four features
        empty_spec = {
            "features": {
                "aor_ethnicity": True,
                "hoi_logistics_refit": True,
                "reserve_tag_switch": True,
                "vassal_tribute_rebellion": True,
            },
            "logistics": {},
            "reincarnation_rules": [],
        }
        errs = validate_enabled_features(empty_spec)
        joined = "\n".join(errs)
        self.assertIn("faction_ethnicity", joined)
        self.assertIn("settlement_ethnicity", joined)
        self.assertIn("aor_units", joined)
        self.assertIn("refit_chains", joined)
        self.assertIn("reincarnation_rules", joined)
        self.assertIn("vassal_tribute_ratio", joined)
        self.assertIn("decline_region_threshold", joined)

        # 2. Bad ethnicity sum != 1.0, missing EDU target, self-loop refit, bad goods key
        bad_spec = {
            "features": {
                "aor_ethnicity": True,
                "hoi_logistics_refit": True,
                "reserve_tag_switch": True,
                "vassal_tribute_rebellion": True,
            },
            "edu": {
                "units": [
                    {"type": "English_Longbowmen"},
                ]
            },
            "logistics": {
                "faction_ethnicity": {"england": "english"},
                "settlement_ethnicity": {"London": {"english": 0.6, "norman": 0.2}},
                "aor_units": {"AOR_Longbow": "english"},
                "aor_to_standard_map": {"AOR_Longbow": "Missing_Standard_Unit"},
                "refit_chains": {"Peasants": ["Peasants", "English_Longbowmen"]},
                "equip_gated_units": {"English_Longbowmen": {"supply": 10, "plasma_rifles": 5}},
                "vassal_tribute_ratio": 1.5,
                "decline_region_threshold": 0,
            },
            "reincarnation_rules": [{"faction": "saxons"}],
        }
        bad_errs = validate_enabled_features(bad_spec)
        bad_joined = "\n".join(bad_errs)
        self.assertIn("London", bad_joined)
        self.assertIn("Missing_Standard_Unit", bad_joined)
        self.assertIn("self-loop", bad_joined)
        self.assertIn("plasma_rifles", bad_joined)
        self.assertIn("settlement", bad_joined)
        self.assertIn("vassal_tribute_ratio", bad_joined)
        self.assertIn("decline_region_threshold", bad_joined)

    def test_validate_enabled_features_passes_when_valid(self) -> None:
        valid_spec = {
            "features": {
                "aor_ethnicity": True,
                "hoi_logistics_refit": True,
                "reserve_tag_switch": True,
                "vassal_tribute_rebellion": True,
            },
            "edu": {
                "units": [
                    {"type": "Gate Guard"},
                ]
            },
            "logistics": {
                "faction_ethnicity": {"england": "english"},
                "settlement_ethnicity": {"London": {"english": 0.8, "norman": 0.2}},
                "aor_units": {"AOR_Guard": "english"},
                "aor_to_standard_map": {"AOR_Guard": "Gate Guard"},
                "refit_chains": {"Peasant_Archers": ["Gate Guard"]},
                "equip_gated_units": {"Gate Guard": {"supply": 20, "armor": 10}},
                "vassal_tribute_ratio": 0.25,
                "decline_region_threshold": 4,
            },
            "reincarnation_rules": [
                {"faction": "saxons", "settlement": "London", "min_turn": 5}
            ],
        }
        self.assertEqual(validate_enabled_features(valid_spec), [])

    def test_compile_mod_from_spec_json_raises_on_incomplete_features_and_passes_valid(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = FactoryConfig.default(dev_root=tmp_path / "_cfg")
            cfg.ensure_dirs()

            incomplete_spec = {
                "schema_version": "m2ex.mod_spec.v1",
                "mod_id": "incomplete_feat_mod",
                "export_mode": "m2ex_squirrel",
                "features": {"hoi_logistics_refit": True},
                "logistics": {"base_cap": 250.0, "refit_chains": {}},
            }
            with self.assertRaises(ValueError) as ctx:
                compile_mod_from_spec_json(cfg, incomplete_spec, tmp_path / "out_bad", check_lint=True)
            self.assertIn("refit_chains", str(ctx.exception))

            valid_spec = {
                "schema_version": "m2ex.mod_spec.v1",
                "mod_id": "valid_feat_mod",
                "export_mode": "m2ex_squirrel",
                "features": {"hoi_logistics_refit": True},
                "edu": {
                    "units": [
                        {
                            "type": "Gate Guard",
                            "dictionary": "Gate_Guard",
                            "category": "infantry",
                            "class": "heavy",
                            "soldier_model": "feudal_knights",
                            "ownership": ["england"],
                        }
                    ]
                },
                "logistics": {
                    "base_cap": 250.0,
                    "ai_auto_refit": True,
                    "refit_chains": {"Peasant_Archers": ["Gate Guard"]},
                    "equip_gated_units": {"Gate Guard": {"supply": 15, "melee": 5}},
                },
            }
            rep = compile_mod_from_spec_json(cfg, valid_spec, tmp_path / "out_ok", check_lint=True)
            self.assertIn("feature_lint", rep)
            self.assertTrue(rep["feature_lint"]["ok"])
            self.assertEqual(rep["feature_lint"]["errors"], [])


if __name__ == "__main__":
    unittest.main()
