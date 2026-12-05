"""End-to-end tests for v0.2: zip/archive ingest, --patch-of lineage, factory init/build/validate."""

from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_indexer.diff import diff_mod_indexes
from m2tw_indexer.ingest import ingest_mod
from orchestrator.project import build_project, init_project
from m2tw_indexer.reconstruct import reconstruct_mod
from m2tw_linter.validate import validate_mod_dir
from tests.test_cas_ingest_reconstruct import _create_mini_mod


class TestFactoryV02Pipeline(unittest.TestCase):
    def test_archive_patch_lineage_init_build_validate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            cfg = FactoryConfig.default(dev_root=base)

            # 1. Package a base mod inside a nested wrapper folder inside a .zip archive
            raw_stage = base / "raw_stage" / "mods" / "TestBase"
            _create_mini_mod(raw_stage, variant=1)
            archive_file = Path(shutil.make_archive(str(base / "inbox" / "TestBase_1.0"), "zip", base / "raw_stage"))

            # Ingest directly from .zip (auto-detects nested mods/TestBase/ root!)
            r1 = ingest_mod(archive_file, "TestBase", "1.0", cfg, commit=True, purge=True)
            self.assertTrue(r1.purged_source)
            self.assertFalse(archive_file.exists())
            self.assertEqual(r1.units_grade_a, 1)

            # 2. Create a small patch folder (only 1 modified file + 1 new file) and ingest with --patch-of
            patch_dir = base / "inbox" / "TestBase_1.1_patch" / "mods" / "TestBase"
            (patch_dir / "data").mkdir(parents=True, exist_ok=True)
            (patch_dir / "configuration.cfg").write_text("[features]\nmod = mods/TestBase_patched\n", encoding="utf-8")
            (patch_dir / "data" / "patch_note.txt").write_text("patch 1.1 applied\n", encoding="utf-8")

            r2 = ingest_mod(
                base / "inbox" / "TestBase_1.1_patch",
                "TestBase",
                "1.1",
                cfg,
                commit=True,
                patch_of="TestBase@1.0",
                delete_paths=["data/sounds/shot.wav"],
            )
            self.assertEqual(r2.parent_mod_id, "TestBase@1.0")
            self.assertEqual(r2.patch_added, 1)
            self.assertEqual(r2.patch_overwritten, 1)
            self.assertEqual(r2.patch_deleted, 1)

            # Diff 1.0 -> 1.1 shows exact patch delta
            d = diff_mod_indexes("TestBase@1.0", "TestBase@1.1", cfg)
            self.assertEqual(d.added, ["data/patch_note.txt"])
            self.assertEqual(d.modified_data, ["configuration.cfg"])
            self.assertEqual(d.removed, ["data/sounds/shot.wav"])

            # 3. Scaffold a new project with `factory init` on top of TestBase@1.1
            proj_dir = base / "projects" / "my_custom_mod"
            init_res = init_project(proj_dir, "TestBase@1.1", cfg, profile_name="dev", git_init=False)
            self.assertEqual(init_res["base_index"], "TestBase@1.1")

            # Add a custom Squirrel module + UTF-16 text file into Layer 01_core_tuning
            layer_dir = proj_dir / "layers" / "01_core_tuning"
            (layer_dir / "script" / "modules").mkdir(parents=True, exist_ok=True)
            (layer_dir / "script" / "modules" / "prussia_test.nut").write_text(
                'function test_prussia() {\n    println("Prussia ready")\n}\n',
                encoding="utf-8",
            )
            (layer_dir / "data" / "text").mkdir(parents=True, exist_ok=True)
            (layer_dir / "data" / "text" / "custom.txt").write_bytes(
                "{PRUSSIA}\tDuchy of Prussia\r\n".encode("utf-16")
            )

            # 4. Build incrementally and validate
            out_mod = base / "out_mods" / "MY_DEV"
            b1 = build_project(proj_dir, "dev", cfg, output_override=out_mod)
            self.assertEqual(b1.layers_applied, ["01_core_tuning"])
            self.assertEqual(b1.layer_files_written, 2)
            self.assertTrue((out_mod / "data" / "patch_note.txt").is_file())
            self.assertFalse((out_mod / "data" / "sounds" / "shot.wav").exists())

            # Second build skips everything unchanged
            b2 = build_project(proj_dir, "dev", cfg, output_override=out_mod)
            self.assertEqual(b2.base_written, 0)
            self.assertEqual(b2.layer_files_written, 0)

            # 5. Validate passes with 0 errors
            val = validate_mod_dir(out_mod, cfg)
            self.assertTrue(val.ok, f"Unexpected validation errors: {val.errors}")


if __name__ == "__main__":
    unittest.main()
