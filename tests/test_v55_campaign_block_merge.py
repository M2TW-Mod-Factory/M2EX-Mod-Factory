import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from m2tw_studio.campaign_service import (
    apply_campaign_block_merge,
    diff_campaign_block,
    export_campaign_block,
    seed_campaign_workspace,
)


class TestCampaignBlockMerge(unittest.TestCase):
    def test_export_diff_and_per_conflict_merge(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(Path(td))
            ws_a = seed_campaign_workspace(cfg)
            ws_b = seed_campaign_workspace(cfg)

            # Modify one existing region & add a brand new faction + region in block B
            ws_b["regions"][0]["resources"] = ["iron", "timber", "gold"]
            ws_b["factions"].append(
                {"faction_key": "prussia", "culture": "northern_european", "religion": "protestant", "primary_colour": [30, 30, 35]}
            )
            ws_b["regions"].append(
                {"region_key": "Berlin_Province", "owner": "prussia", "culture": "northern_european", "ethnicities": {"german": 100}, "religions": {"protestant": 100}, "resources": ["iron"]}
            )
            block_b = export_campaign_block(ws_b, block_id="prussia_pack")
            self.assertEqual(block_b["schema_version"], "m2ex.campaign_block.v1")
            self.assertEqual(len(block_b["block_sha256"]), 64)

            diff = diff_campaign_block(ws_a, block_b)
            self.assertEqual(diff["added_count"], 2)  # prussia faction + Berlin_Province
            self.assertEqual(diff["conflict_count"], 1)  # London_Province resources changed
            cid = diff["conflicts"][0]["conflict_id"]
            self.assertEqual(cid, "regions:London_Province")
            self.assertIn("resources", diff["conflicts"][0]["changed_fields"])

            # Merge choosing 'incoming' for the conflict
            merged_in = apply_campaign_block_merge(ws_a, block_b, {cid: "incoming"})
            self.assertEqual(merged_in["applied_added"], 2)
            self.assertEqual(merged_in["resolved_conflicts"], 1)
            london = next(r for r in merged_in["merged_workspace"]["regions"] if r["region_key"] == "London_Province")
            self.assertIn("gold", london["resources"])
            self.assertIn("merchants_guild", london["derived"]["recommended_buildings"])

            # Merge choosing 'current' keeps original resources
            merged_cur = apply_campaign_block_merge(ws_a, block_b, {cid: "current"})
            london_cur = next(r for r in merged_cur["merged_workspace"]["regions"] if r["region_key"] == "London_Province")
            self.assertNotIn("gold", london_cur["resources"])


if __name__ == "__main__":
    unittest.main()
