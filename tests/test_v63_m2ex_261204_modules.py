import tempfile
import unittest
from pathlib import Path

from orchestrator.m2ex_modules import M2EX_OFFICIAL_MODULES, compile_m2ex_modules


class TestM2ex261204Modules(unittest.TestCase):
    def test_261204_modules_registered_and_compiled(self) -> None:
        self.assertIn("aerial_map_ex", M2EX_OFFICIAL_MODULES)
        self.assertIn("battle_map_lighting", M2EX_OFFICIAL_MODULES)
        self.assertIn("unit_campaign_voicelines", M2EX_OFFICIAL_MODULES)
        self.assertEqual(M2EX_OFFICIAL_MODULES["squirrel_scripts"], "script/modules/")

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            spec = {
                "m2ex_modules": {
                    "aerial_map_ex": {"raw_text": "roads\n{\n    climate default\n    {\n    }\n}\n"},
                    "unit_campaign_voicelines": {"raw_text": "; voice overrides\nPeasant Archers = example_archer_voice\n"},
                    "battle_map_lighting": {"raw_text": "; volumetric fog\n"},
                }
            }
            res = compile_m2ex_modules(spec, out)
            self.assertEqual(
                sorted(res["modules_written"]),
                ["aerial_map_ex", "battle_map_lighting", "unit_campaign_voicelines"],
            )
            self.assertTrue((out / "data" / "descr_aerial_map_ex.txt").is_file())
            self.assertTrue((out / "data" / "unit_campaign_voicelines.txt").is_file())
            self.assertTrue((out / "data" / "descr_battle_map_lighting_and_fog_control.txt").is_file())


if __name__ == "__main__":
    unittest.main()
