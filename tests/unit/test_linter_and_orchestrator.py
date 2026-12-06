"""Tests for m2tw-linter and orchestrator (sims, recipes, unit cards)."""

from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_linter.linter import lint_mod_dir
from orchestrator.logistics_sim import ProvinceState, apply_king_death_penalty
from orchestrator.mongol_ai_sim import AiArmySummary, FortNode, plan_ai_actions
from orchestrator.unit_compiler import _install_unit_cards


class TestLinterAndOrchestrator(unittest.TestCase):
    def test_linter_detects_bad_utf16_and_passes_clean_mod(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            mod_dir = Path(tmp) / "test_mod"
            (mod_dir / "data" / "text").mkdir(parents=True, exist_ok=True)
            (mod_dir / "data" / "export_descr_unit.txt").write_text("type Test Unit\n", encoding="utf-8")
            (mod_dir / "data" / "text" / "export_units.txt").write_bytes(b"\xff\xfe" + "test\r\n".encode("utf-16-le"))
            report = lint_mod_dir(mod_dir)
            self.assertTrue(report.is_valid)

    def test_install_unit_cards_checks_unit_cards_and_media_objects(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = FactoryConfig.default(dev_root=root)
            card_bytes = b"TGA_CARD_BYTES"
            info_bytes = b"TGA_INFO_BYTES"
            card_sha = hashlib.sha256(card_bytes).hexdigest()
            info_sha = hashlib.sha256(info_bytes).hexdigest()

            card_p = object_path(cfg.unit_cards_dir, card_sha)
            card_p.parent.mkdir(parents=True, exist_ok=True)
            card_p.write_bytes(card_bytes)

            info_p = object_path(cfg.media_objects_dir, info_sha)
            info_p.parent.mkdir(parents=True, exist_ok=True)
            info_p.write_bytes(info_bytes)

            out_dir = root / "out_mod"
            _install_unit_cards(out_dir, cfg, ["england"], "sample_unit", card_sha, info_sha)
            self.assertEqual((out_dir / "data" / "ui" / "units" / "england" / "#sample_unit.tga").read_bytes(), card_bytes)
            self.assertEqual((out_dir / "data" / "ui" / "unit_info" / "england" / "sample_unit_info.tga").read_bytes(), info_bytes)

    def test_logistics_and_mongol_simulators(self) -> None:
        prov = ProvinceState(province_id="London", owner="england", cap=100.0, stock={"iron": 40.0})
        lost = apply_king_death_penalty(prov, "victory")
        self.assertGreater(lost, 0.0)
        self.assertLess(prov.stock["iron"], 40.0)

        plan = plan_ai_actions(
            armies=[AiArmySummary(army_id="a1", province_id="p1", unit_count=10, in_settlement=True, has_refit_candidate=True)],
            fort_nodes=[FortNode(region="London", x=10, y=20, priority=5)],
            occupied_fort_regions=set(),
            owned_regions={"London"},
        )
        self.assertEqual(plan["refits"], ["a1"])
        self.assertEqual(len(plan["fort_targets"]), 1)

    def test_linter_detects_strings_bin_shadowing_and_missing_unit_keys(self) -> None:
        from m2tw_core.i18n import encode_m2tw_utf16le
        from m2tw_linter.linter import lint_mod_dir

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "data" / "text").mkdir(parents=True)
            (root / "data" / "unit_models").mkdir(parents=True)
            (root / "data" / "descr_mount.txt").write_text("", encoding="latin-1")
            (root / "data" / "unit_models" / "battle_models.modeldb").write_text("", encoding="latin-1")
            (root / "data" / "export_descr_unit.txt").write_text(
                "type             Test Knight\ndictionary       Test_Knight\n",
                encoding="latin-1",
            )
            # Only provide title, missing _descr and _descr_short, plus stale .strings.bin
            (root / "data" / "text" / "export_units.txt").write_bytes(
                encode_m2tw_utf16le("¬ M2TW strings\n{Test_Knight}Test Knight")
            )
            (root / "data" / "text" / "export_units.txt.strings.bin").write_bytes(b"stale")
            rep = lint_mod_dir(root)
            rule_ids = {i.rule_id for i in rep.issues}
            self.assertIn("text.strings_bin_shadowing", rule_ids)
            self.assertIn("text.missing_unit_strings", rule_ids)
            self.assertFalse(rep.is_valid)


if __name__ == "__main__":
    unittest.main()
