"""Tests for export validation hard-gates (sq_check and EDU/ModelDB ref checks)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from orchestrator.mod_exporter import (
    compile_mod_from_spec_json,
    verify_edu_modeldb_refs,
    verify_squirrel_scripts,
)


class TestExportGates(unittest.TestCase):
    def test_verify_squirrel_scripts_passes_on_valid_m2ex_squirrel_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = FactoryConfig.default(dev_root=tmp_path / "_cfg")
            cfg.ensure_dirs()
            out_dir = tmp_path / "out"
            spec = {
                "schema_version": "m2ex.mod_spec.v1",
                "mod_id": "gate_test_mod",
                "export_mode": "m2ex_squirrel",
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
                    "base_cap": 200,
                    "ai_auto_refit": True,
                    "refit_chains": {"Peasant_Archers": ["Gate Guard"]},
                },
                "reincarnation_rules": [
                    {"faction": "saxons", "settlement": "London", "min_turn": 5, "units": [{"type": "Gate Guard", "exp": 1}]}
                ],
                "mongol_invasion": {
                    "faction": "mongols",
                    "waves": [{"turn": 20, "x": 180, "y": 90, "leader_unit": "Mongol_Bodyguard", "units": [{"type": "Gate Guard", "exp": 2}]}],
                },
            }
            rep = compile_mod_from_spec_json(cfg, spec, out_dir, check_lint=True)
            self.assertIn("squirrel_lint", rep)
            self.assertIn("ref_lint", rep)
            self.assertTrue(rep["squirrel_lint"]["ok"])
            self.assertFalse(rep["squirrel_lint"]["skipped"])
            self.assertGreater(len(rep["squirrel_lint"]["checked"]), 0)
            self.assertEqual(rep["squirrel_lint"]["errors"], [])
            self.assertTrue(rep["ref_lint"]["ok"])

    def test_verify_squirrel_scripts_catches_broken_nut_syntax(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            broken_nut = out_dir / "script" / "modules" / "broken.nut"
            broken_nut.parent.mkdir(parents=True, exist_ok=True)
            broken_nut.write_text("local fn = @(...) { return 1; };\n", encoding="utf-8")

            res = verify_squirrel_scripts(out_dir)
            self.assertFalse(res["ok"])
            self.assertFalse(res["skipped"])
            self.assertIn("script/modules/broken.nut", res["checked"])
            self.assertEqual(len(res["errors"]), 1)
            self.assertEqual(res["errors"][0]["file"], "script/modules/broken.nut")
            self.assertTrue(res["errors"][0]["message"])

    def test_verify_edu_modeldb_refs_catches_missing_and_passes_present(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            missing_spec = {
                "edu": {
                    "units": [
                        {
                            "type": "Custom_Knight",
                            "soldier_model": "missing_knight_model",
                            "can_dismount": True,
                            "dismount_model": "missing_dismount_model",
                        },
                        {
                            "type": "Vanilla_Record",
                            "soldier_model": "vanilla_ignored_model",
                            "raw_block": "type Vanilla_Record\n",
                        },
                    ]
                },
                "modeldb": {
                    "models": {
                        "feudal_knights": {"name": "feudal_knights"},
                    }
                },
            }
            bad_res = verify_edu_modeldb_refs(missing_spec, out_dir)
            self.assertFalse(bad_res["ok"])
            self.assertFalse(bad_res["skipped"])
            self.assertEqual(bad_res["checked"], 1)
            self.assertEqual(len(bad_res["errors"]), 2)
            fields = {e["field"] for e in bad_res["errors"]}
            self.assertEqual(fields, {"soldier_model", "dismount_model"})

            valid_spec = {
                "custom_units": [
                    {
                        "type": "Custom_Knight",
                        "soldier_model": "feudal_knights",
                        "can_dismount": True,
                        "dismount_model": "synthesized_foot_knight",
                    }
                ],
                "modeldb": {
                    "models": {
                        "feudal_knights": {"name": "feudal_knights"},
                    }
                },
                "mesh_syntheses": [
                    {"model_name": "synthesized_foot_knight"}
                ],
            }
            ok_res = verify_edu_modeldb_refs(valid_spec, out_dir)
            self.assertTrue(ok_res["ok"])
            self.assertFalse(ok_res["skipped"])
            self.assertEqual(ok_res["checked"], 1)
            self.assertEqual(ok_res["errors"], [])

    def test_generic_tag_switch_standard_and_faction_gate(self) -> None:
        from orchestrator.mod_exporter import verify_faction_and_tag_switch_outputs
        from orchestrator.squirrel_campaigns import render_reincarnation_module_nut

        nut = render_reincarnation_module_nut(
            [
                {
                    "faction": "kurland",
                    "source_faction": "teutonic_order",
                    "settlement": "Riga_Province",
                    "min_turn": 5,
                    "handover_player": True,
                    "leader_first_name": "Gotthard",
                    "leader_last_name": "von Kettler",
                }
            ]
        )
        self.assertNotIn("Friedrich", nut)
        self.assertNotIn("Prussian Cuirassiers", nut)
        self.assertIn("leadFirst", nut)
        self.assertIn("Gotthard", nut)
        self.assertIn('runConsoleCommand("control"', nut)
        self.assertIn("setLeader(", nut)

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            spec = {
                "reserve_factions": [{"faction": "kurland", "template": "hre"}],
                "reincarnation_rules": [{"faction": "kurland", "settlement": "Riga_Province", "handover_player": True}],
            }
            (out_dir / "data" / "world" / "maps" / "campaign" / "imperial_campaign").mkdir(parents=True, exist_ok=True)
            (out_dir / "data" / "world" / "maps" / "campaign" / "imperial_campaign" / "descr_win_conditions.txt").write_text(
                "england\n\tkill_faction scotland\n", encoding="utf-8"
            )
            (out_dir / "data" / "descr_event_images.txt").write_text("historic_event\n{\n}\n", encoding="utf-8")
            bad = verify_faction_and_tag_switch_outputs(spec, out_dir)
            self.assertFalse(bad["ok"])
            self.assertGreaterEqual(len(bad["errors"]), 3)

            (out_dir / "data" / "world" / "maps" / "campaign" / "imperial_campaign" / "descr_win_conditions.txt").write_text(
                "kurland\n\tkill_faction poland\n", encoding="utf-8"
            )
            (out_dir / "data" / "descr_event_images.txt").write_text(
                "historic_event\n{\n\taccept right\n\tdecline left\n}\n", encoding="utf-8"
            )
            (out_dir / "script" / "modules").mkdir(parents=True, exist_ok=True)
            (out_dir / "script" / "modules" / "m2ex_reincarnation.nut").write_text(nut, encoding="utf-8")
            good = verify_faction_and_tag_switch_outputs(spec, out_dir)
            self.assertTrue(good["ok"])

    def test_squirrel_phase_safety_gate_catches_playtest_regressions(self) -> None:
        """Regression for 2026-12-08 playtest: out-of-phase factionRecordCount and ::units.count w/o ()."""
        from orchestrator.mod_exporter import verify_squirrel_phase_safety

        bad_main = (
            '::events.on("unitDbParsed", function(...) {\n'
            "    local recCount = ::game.factionRecordCount()\n"
            "    local uCount = ::units.count\n"
            "})\n"
        )
        good_main = (
            '::events.on("unitDbParsed", function(...) {\n'
            "    local uCount = ::units.count()\n"
            "})\n"
            '::events.on("campaignMapLoaded", function(...) {\n'
            "    local n = ::game.factionRecordCount()\n"
            "})\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "script").mkdir()
            (out / "script" / "main.nut").write_text(bad_main, encoding="utf-8")
            bad = verify_squirrel_phase_safety(out)
            self.assertFalse(bad["ok"])
            rules = {e["rule"] for e in bad["errors"]}
            self.assertIn("units_count_not_called", rules)
            self.assertIn("phase_unitDbParsed", rules)

            (out / "script" / "main.nut").write_text(good_main, encoding="utf-8")
            self.assertTrue(verify_squirrel_phase_safety(out)["ok"])

    def test_generated_main_nut_passes_phase_safety_gate(self) -> None:
        from orchestrator.mod_exporter import verify_squirrel_phase_safety
        from orchestrator.squirrel_modules import render_squirrel_main_nut

        text = render_squirrel_main_nut(
            ["data/custom_units/01_X.txt"],
            clone_faction_ownerships=[{"faction": "a", "template": "b", "faction_id": 24, "template_id": 2}],
        )
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "script").mkdir()
            (out / "script" / "main.nut").write_text(text, encoding="utf-8")
            self.assertTrue(verify_squirrel_phase_safety(out)["ok"], text)
