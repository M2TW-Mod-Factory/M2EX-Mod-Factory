"""Tests for modular M2EX official feature registry & selective module compilation."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from orchestrator.m2ex_modules import M2EX_OFFICIAL_MODULES, compile_m2ex_modules
from orchestrator.mod_exporter import compile_full_mod_spec


class M2EXModularExportTest(unittest.TestCase):
    def test_selective_and_full_m2ex_module_export(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            spec = {
                "m2ex_modules": {
                    "caps_ex": {"trade_fleet_source": "capability", "ai_dismount_field": True},
                    "toggles_ex": {"enable_modern_ui": True, "enable_volumetric_fog": True},
                    "descr_ex": {"unit_normal_strength": 1.25, "tone_mapping_mode": "aces"},
                    "water_effects_ex": {"volumetric_splash_scale": 1.4},
                    "campaign_ai_db_ex": {
                        "decisions": {"aggression_scale": 1.3, "ai_dismount_infantry_share": 0.35}
                    },
                }
            }

            # 1) Selective export of only caps_ex + toggles_ex
            sub_dir = root / "partial"
            res_sub = compile_m2ex_modules(spec, sub_dir, only_modules=["caps_ex", "toggles_ex"])
            self.assertEqual(res_sub["modules_written"], ["caps_ex", "toggles_ex"])
            self.assertTrue((sub_dir / "data" / "descr_caps_ex.txt").is_file())
            self.assertTrue((sub_dir / "data" / "descr_toggles_ex.txt").is_file())
            self.assertFalse((sub_dir / "data" / "descr_ex.txt").exists())

            # 2) Full export via compile_full_mod_spec
            cfg = FactoryConfig.default(dev_root=root / "dev")
            cfg.ensure_dirs()
            full_dir = root / "full"
            res_full = compile_full_mod_spec(cfg, spec, full_dir, short_hash_media=False)
            self.assertEqual(
                set(res_full["m2ex_modules_written"]),
                {"caps_ex", "toggles_ex", "descr_ex", "water_effects_ex", "campaign_ai_db_ex"},
            )
            self.assertIn("unit_normal_strength", (full_dir / "data" / "descr_ex.txt").read_text(encoding="utf-8"))
            self.assertIn(
                "aggression_scale",
                (full_dir / "data" / "descr_campaign_ai_db_ex.xml").read_text(encoding="utf-8"),
            )

    def test_rejects_unknown_m2ex_module_key(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                compile_m2ex_modules({"m2ex_modules": {"nonexistent_mod": {}}}, Path(td))
            self.assertIn("caps_ex", M2EX_OFFICIAL_MODULES)


if __name__ == "__main__":
    unittest.main()
