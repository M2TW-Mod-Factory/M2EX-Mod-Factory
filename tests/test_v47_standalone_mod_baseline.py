"""Tests for standalone runnable M2TW/M2EX mod baseline validation."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from m2tw_linter.linter import lint_mod_dir, lint_standalone_mod_baseline
from orchestrator.mod_exporter import compile_mod_from_spec_json


class StandaloneModBaselineTest(unittest.TestCase):
    def test_rejects_incremental_single_unit_without_cfg_or_core_agents(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "data").mkdir(parents=True)
            (root / "data" / "export_descr_unit.txt").write_text(
                "type             Custom Knight\n"
                "dictionary       Custom_Knight\n"
                "category         cavalry\n"
                "class            heavy\n"
                "voice_type       Heavy\n"
                "soldier          peasant, 30, 0, 1\n",
                encoding="utf-8",
            )
            rep = lint_mod_dir(root, standalone=True)
            self.assertFalse(rep.is_valid)
            rids = {i.rule_id for i in rep.issues}
            self.assertIn("standalone.missing_launch_cfg", rids)
            self.assertIn("standalone.edu_missing_core_units", rids)

    def test_accepts_mod_with_cfg_and_minimal_non_overriding_edu(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "configuration.cfg").write_text(
                "[features]\nmod = mods/test_mod\n",
                encoding="utf-8",
            )
            (root / "data").mkdir(parents=True)
            issues = lint_standalone_mod_baseline(root)
            self.assertEqual(issues, [])

    def test_compiled_cavalry_edu_has_mount_and_passes_edu_linter(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig.default(dev_root=root / "dev")
            cfg.ensure_dirs()
            out_dir = root / "out"
            spec = {
                "edu": {
                    "units": [
                        {
                            "type": "Test Cavalry Archer",
                            "dictionary": "Test_Cavalry_Archer",
                            "category": "cavalry",
                            "class": "missile",
                            "soldier_model": "byzantine_cavalry",
                            "ownership": ["byzantium"],
                            "stats": {"soldier_count": 32, "pri_missile": "arrow", "pri_range": 120, "pri_ammo": 24},
                        }
                    ]
                }
            }
            compile_mod_from_spec_json(cfg, spec, out_dir)
            rep = lint_mod_dir(out_dir)
            self.assertTrue(rep.is_valid, rep.issues)

    def test_linter_catches_cavalry_missing_mount_and_incomplete_edu(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "data").mkdir(parents=True)
            (root / "data" / "export_descr_unit.txt").write_text(
                "type             Broken Cav\n"
                "dictionary       Broken_Cav\n"
                "category         cavalry\n"
                "class            heavy\n"
                "soldier          peasant, 30, 0, 1\n"
                "ownership        byzantium\n",
                encoding="utf-8",
            )
            rep = lint_mod_dir(root)
            self.assertFalse(rep.is_valid)
            rids = {i.rule_id for i in rep.issues}
            self.assertIn("edu.missing_mount_for_cavalry", rids)
            self.assertIn("edu.missing_required_fields", rids)

    def test_linter_catches_mount_skeleton_on_humanoid_modeldb(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "data" / "unit_models").mkdir(parents=True)
            (root / "data" / "unit_models" / "test_rider_lod0.mesh").write_bytes(b"stub")
            (root / "data" / "unit_models" / "test_rider.texture").write_bytes(b"stub")
            mpath = "unit_models/test_rider_lod0.mesh"
            tpath = "unit_models/test_rider.texture"
            mdb = (
                f"22 serialization::archive 3 0 0 0 0 1 0 0 "
                f"10 test_rider 1 1 {len(mpath)} {mpath} 121 "
                f"1 9 byzantium {len(tpath)} {tpath} 0 0 "
                f"0 1 4 None 14 fs_heavy_horse 0 1 14 fs_heavy_horse 0 "
                f"16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002\n"
            )
            (root / "data" / "unit_models" / "battle_models.modeldb").write_text(mdb, encoding="latin-1")
            rep = lint_mod_dir(root)
            self.assertFalse(rep.is_valid)
            rids = {i.rule_id for i in rep.issues}
            self.assertIn("modeldb.mount_skeleton_on_humanoid", rids)

    def test_generator_lint_gate_blocks_standalone_missing_baseline_and_bad_skeleton(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig.default(dev_root=root / "dev")
            cfg.ensure_dirs()

            # 1) standalone=True blocks single-unit spec missing configuration.cfg & core units
            with self.assertRaises(ValueError) as ctx1:
                compile_mod_from_spec_json(
                    cfg,
                    {"edu": {"units": [{"type": "Only One", "ownership": ["byzantium"]}]}},
                    root / "out1",
                    standalone=True,
                )
            self.assertIn("lint gate", str(ctx1.exception))

            # 2) Structural check blocks humanoid modeldb bound to mount-only skeleton
            mpath = "unit_models/bad_rider_lod0.mesh"
            tpath = "unit_models/bad_rider.texture"
            raw_blk = (
                f"9 bad_rider 1 1 {len(mpath)} {mpath} 121 "
                f"1 9 byzantium {len(tpath)} {tpath} 0 0 "
                f"0 1 4 None 14 fs_heavy_horse 0 1 14 fs_heavy_horse 0 "
                f"16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002"
            )
            with self.assertRaises(ValueError) as ctx2:
                compile_mod_from_spec_json(
                    cfg,
                    {"modeldb": {"models": {"bad_rider": {"raw_block": raw_blk}}}},
                    root / "out2",
                )
            self.assertIn("modeldb.mount_skeleton_on_humanoid", str(ctx2.exception))

    def test_m2ex_native_dismount_pair_serialization_and_lint(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig.default(dev_root=root / "dev")
            cfg.ensure_dirs()
            out_dir = root / "out_dismount"
            spec = {
                "edu": {
                    "units": [
                        {
                            "type": "Byzantine Cataphract Archer",
                            "dictionary": "Byzantine_Cataphract_Archer",
                            "category": "cavalry",
                            "class": "missile",
                            "soldier_model": "byzantine_cavalry",
                            "ownership": ["byzantium"],
                            "dismount": {
                                "can_dismount": True,
                                "dismount_as": "Dismounted Byzantine Cataphract",
                                "dismount_model": "dismounted_byzantine_cavalry",
                                "dismount_skeleton": "MTW2_Swordsman",
                            },
                            "stats": {"soldier_count": 32, "pri_missile": "arrow", "pri_range": 120, "pri_ammo": 24},
                        }
                    ]
                }
            }
            compile_mod_from_spec_json(cfg, spec, out_dir)
            edu_txt = (out_dir / "data" / "export_descr_unit.txt").read_text(encoding="utf-8")
            self.assertIn("can_dismount", edu_txt)
            self.assertIn("dismount_as=Dismounted Byzantine Cataphract", edu_txt)
            self.assertIn("dismount_model=dismounted_byzantine_cavalry", edu_txt)
            self.assertIn("dismount_skeleton=MTW2_Swordsman", edu_txt)

            # Linter should flag unknown dismount_model when modeldb omits it
            (out_dir / "data" / "unit_models").mkdir(parents=True)
            (out_dir / "data" / "unit_models" / "byz.mesh").write_bytes(b"stub")
            (out_dir / "data" / "unit_models" / "byz.texture").write_bytes(b"stub")
            mpath = "unit_models/byz.mesh"
            tpath = "unit_models/byz.texture"
            mdb = (
                f"22 serialization::archive 3 0 0 0 0 1 0 0 "
                f"17 byzantine_cavalry 1 1 {len(mpath)} {mpath} 121 "
                f"1 9 byzantium {len(tpath)} {tpath} 0 0 "
                f"0 1 5 Horse 11 MTW2_HR_Bow 0 1 11 MTW2_HR_Bow 0 "
                f"16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002\n"
            )
            (out_dir / "data" / "unit_models" / "battle_models.modeldb").write_text(mdb, encoding="latin-1")
            rep = lint_mod_dir(out_dir)
            self.assertFalse(rep.is_valid)
            self.assertIn("edu.unknown_dismount_model", {i.rule_id for i in rep.issues})


if __name__ == "__main__":
    unittest.main()
