import tempfile
import unittest
from pathlib import Path

from m2tw_studio.campaign_service import compile_snapshot_workspace

WS = {
    "factions": [{"faction_key": "england"}],
    "regions": [
        {
            "region_key": "London_Province",
            "settlement": "London",
            "owner": "england",
            "culture": "northern_european",
            "ethnicities": {"english": 80, "norman": 20},
            "religions": {"catholic": 90, "pagan": 10},
            "resources": ["iron"],
            "rgb": [190, 45, 45],
            "x": 22,
            "y": 32,
        }
    ],
    "delta_patches": [
        {"patch_id": "p1", "condition": {"type": "turn_gte", "turn": 5}, "scope": {}, "delta": {}}
    ],
}


class TestCampaignSnapshotBuild(unittest.TestCase):
    def test_compiled_files(self) -> None:
        out = compile_snapshot_workspace(WS)
        cf = out["compiled_files"]
        self.assertEqual(set(cf), {"descr_regions.txt", "descr_strat_patch.txt", "m2ex_delta_events.nut"})
        self.assertIn("London_Province", cf["descr_regions.txt"])
        self.assertIn("aor_english", cf["descr_regions.txt"])
        self.assertIn("ownership england London_Province", cf["descr_strat_patch.txt"])
        self.assertIn("resource\tiron,", cf["descr_strat_patch.txt"])
        self.assertIn("aor_norman", cf["descr_strat_patch.txt"])
        self.assertIn('m2ex_snapshot_deltas["p1"]', cf["m2ex_delta_events.nut"])
        self.assertEqual(out["written_files"], [])

    def test_write_out_dir(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = compile_snapshot_workspace(WS, out_dir=td)
            self.assertEqual(len(out["written_files"]), 3)
            for p in out["written_files"]:
                self.assertTrue(Path(p).is_file())
                self.assertTrue(Path(p).resolve().is_relative_to((Path(td) / "data").resolve()))
            nut = Path(td, "data", "script", "modules", "m2ex_delta_events.nut").read_bytes()
            self.assertFalse(nut.startswith(b"\xef\xbb\xbf"))


if __name__ == "__main__":
    unittest.main()
