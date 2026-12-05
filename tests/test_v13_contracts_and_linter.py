"""Unit tests for `factory.contracts` and standalone `factory.linter`."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.contracts import normalize_rel_path, resolve_case_insensitive
from m2tw_linter.linter import lint_mod_dir, lint_modeldb_char_counts, lint_unmatched_quotes


class TestV13ContractsAndLinter(unittest.TestCase):
    def test_resolve_case_insensitive_and_normalize(self) -> None:
        self.assertEqual(normalize_rel_path(r".\Data\Unit_Models\Test.mesh"), "Data/Unit_Models/Test.mesh")
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / "Data" / "Unit_Models" / "Hero_LOD0.mesh"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b"mesh")

            resolved = resolve_case_insensitive(root, r"data\unit_models\hero_lod0.mesh")
            self.assertIsNotNone(resolved)
            self.assertEqual(resolved.resolve(), target.resolve())
            self.assertIsNone(resolve_case_insensitive(root, "../outside.txt"))
            self.assertIsNone(resolve_case_insensitive(root, "data/missing.mesh"))

    def test_linter_catches_quotes_char_count_and_missing_assets(self) -> None:
        q_issues = lint_unmatched_quotes('type "Knight\n; ignored "comment\n', "data/export_descr_unit.txt")
        self.assertEqual(len(q_issues), 1)
        self.assertEqual(q_issues[0].rule_id, "syntax.unmatched_quote")
        self.assertEqual(q_issues[0].line_number, 1)

        mdb_bad = "999 unit_models/test/bad_lod0.mesh\n"
        c_issues = lint_modeldb_char_counts(mdb_bad)
        self.assertEqual(len(c_issues), 1)
        self.assertEqual(c_issues[0].rule_id, "modeldb.char_count_mismatch")

        # Valid path with spaces + trailing number, and dual-skeleton line must produce 0 issues
        sp_path = "unit_models/AttachmentSets/Final Kite.texture"
        dual_skel = "27 MTW2_Fast_Halberd_Secondary 16 MTW2_2HSwordsman"
        self.assertEqual(lint_modeldb_char_counts(f"{len(sp_path)} {sp_path} 0\n{dual_skel}\n"), [])

        with tempfile.TemporaryDirectory() as td:
            mod = Path(td)
            (mod / "data" / "unit_models").mkdir(parents=True, exist_ok=True)
            (mod / "data" / "unit_models" / "battle_models.modeldb").write_text(
                "11 good_knight\n1 4\n"
                "28 unit_models/missing_lod0.mesh 121\n"
                "0\n0\n0\n0\n"
                "999 unit_models/bad_len.mesh 121\n",
                encoding="utf-8",
            )
            rep = lint_mod_dir(mod)
            self.assertFalse(rep.is_valid)
            rule_ids = {i.rule_id for i in rep.issues}
            self.assertIn("modeldb.char_count_mismatch", rule_ids)
            self.assertIn("modeldb.missing_asset", rule_ids)

    def test_cli_lint_json_pass_without_sqlite(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            mod = Path(td)
            (mod / "data" / "unit_models" / "hero").mkdir(parents=True, exist_ok=True)
            (mod / "data" / "unit_models" / "hero" / "hero_lod0.mesh").write_bytes(b"ok")
            mesh_rel = "unit_models/hero/hero_lod0.mesh"
            (mod / "data" / "unit_models" / "battle_models.modeldb").write_text(
                f"4 hero\n1 4\n{len(mesh_rel)} {mesh_rel} 121\n0\n0\n0\n0\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, "-m", "shells.cli", "--json", "lint", str(mod)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            payload = json.loads(proc.stdout)
            self.assertTrue(payload["is_valid"])
            self.assertEqual(payload["issues"], [])
