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
