import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from m2tw_core.config import FactoryConfig
from m2tw_studio.campaign_service import (
    compile_snapshot_workspace,
    derive_region_effects,
    seed_campaign_workspace,
)
from shells.web.api import create_app


class TestCampaignSnapshotPrototype(unittest.TestCase):
    def test_derive_region_effects_aor_and_buildings(self) -> None:
        out = derive_region_effects(
            {
                "region_key": "London_Province",
                "culture": "northern_european",
                "ethnicities": {"english": 80, "norman": 20},
                "religions": {"catholic": 90, "pagan": 10},
                "resources": ["iron", "timber"],
            }
        )
        self.assertIn("aor_english", out["hidden_resources"])
        self.assertIn("aor_norman", out["hidden_resources"])
        self.assertIn("blacksmith", out["recommended_buildings"])
        self.assertIn("church", out["recommended_buildings"])
        self.assertIn("English Test Longbowmen", out["recommended_units"])

    def test_seed_and_compile_scoped_delta_nut_via_api(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(Path(td))
            ws = seed_campaign_workspace(cfg)
            self.assertGreaterEqual(len(ws["factions"]), 3)
            self.assertGreaterEqual(len(ws["regions"]), 3)
            self.assertGreaterEqual(len(ws["delta_patches"]), 1)

            compiled = compile_snapshot_workspace(ws)
            self.assertEqual(compiled["scoped_deltas_count"], len(ws["delta_patches"]))
            self.assertIn("m2ex_snapshot_deltas", compiled["nut_script_text"])
            self.assertIn("teutonic_to_prussia", compiled["nut_script_text"])
            self.assertFalse(compiled["nut_script_text"].startswith("\ufeff"))

            from shells.web.campaign_api import router as campaign_router

            with mock.patch.dict(os.environ, {"M2EX_SHOWCASE_READONLY": "1"}):
                create_app()
                r_derive = next(r for r in campaign_router.routes if getattr(r, "path", "") == "/api/campaign/workspace/derive-region")
                r_compile = next(r for r in campaign_router.routes if getattr(r, "path", "") == "/api/campaign/workspace/compile")
                d_out = r_derive.endpoint({"region_key": "Test", "culture": "northern_european", "resources": ["iron"]})
                self.assertIn("blacksmith", d_out["recommended_buildings"])
                c_out = r_compile.endpoint(ws)
                self.assertIn("step_campaign_snapshot_deltas", c_out["nut_script_text"])


if __name__ == "__main__":
    unittest.main()
