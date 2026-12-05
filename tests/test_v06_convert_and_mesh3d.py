"""Unit tests for v0.6: legacy-to-M2EX converter (`convert-m2ex`) and 3D `.mesh` WebGL geometry extraction."""

from __future__ import annotations

import struct
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from orchestrator.convert import convert_mod_to_m2ex
from m2tw_mesh.mesh import extract_mesh_geometry_bytes


def _make_synthetic_mesh_with_soa(tri_count: int = 4) -> bytes:
    """Build a valid Boost-binary .mesh with submeshes + SoA UV (2f) + Weights (2f) + Positions (3f)."""
    hdr = b"\x16\x00\x00\x00serialization::archive\x03\x04\x04\x04\x08" + (b"\x00" * 52)
    g = b"torso"
    s = b"torso_01"
    vcount = tri_count + 2
    idxs = []
    for t in range(tri_count):
        idxs.extend((t, t + 1, t + 2))
    sub = (
        struct.pack("<I", len(g)) + g
        + struct.pack("<I", len(s)) + s
        + b"\x00\x00"
        + struct.pack("<I", tri_count)
        + struct.pack(f"<{len(idxs)}H", *idxs)
        + b"\x00" * 24
    )
    # SoA buffers: UV (2f), weights (2f), positions (3f)
    uv_buf = struct.pack("<I", vcount) + b"".join(struct.pack("<2f", i / vcount, (i % 2) * 0.5) for i in range(vcount))
    wt_buf = struct.pack("<I", vcount) + b"".join(struct.pack("<2f", 1.0, 0.0) for _ in range(vcount))
    pos_buf = struct.pack("<I", vcount) + b"".join(struct.pack("<3f", i * 0.2, (i % 3) * 0.5, 0.1 * i) for i in range(vcount))
    return hdr + sub + uv_buf + wt_buf + pos_buf + b"\x00" * 16


class TestV06ConvertAndMesh3D(unittest.TestCase):
    def test_extract_mesh_geometry_bytes_positions_uvs_normals(self) -> None:
        raw = _make_synthetic_mesh_with_soa(6)
        geom = extract_mesh_geometry_bytes(raw)
        self.assertTrue(geom["valid"])
        self.assertEqual(geom["vertex_count"], 8)
        self.assertTrue(geom["has_uvs"])
        self.assertEqual(len(geom["positions"]), 8 * 3)
        self.assertEqual(len(geom["uvs"]), 8 * 2)
        self.assertEqual(len(geom["normals"]), 8 * 3)
        self.assertIn("torso", geom["groups"])
        self.assertEqual(geom["groups"]["torso"][0]["tri_count"], 6)
        self.assertGreater(geom["bounds"]["radius"], 0.2)

    def test_convert_messy_legacy_mod_to_m2ex(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig(
                factory_root=root / "factory",
                data_vault=root / "data_vault",
                media_vault=root / "media_vault",
                inbox_dir=root / "inbox",
                projects_dir=root / "projects",
                game_root=root / "game",
            )
            cfg.ensure_dirs()

            # Create a messy nested legacy mod with EOP 32-bit DLLs, bad cfg, UTF-8 text, map.rwm, and missing sound cache
            messy = root / "messy_download" / "wrapper" / "MyOldMod"
            (messy / "data" / "text").mkdir(parents=True)
            (messy / "data" / "sounds").mkdir(parents=True)
            (messy / "youneuoy_Data" / "plugins" / "lua").mkdir(parents=True)

            (messy / "data" / "map.rwm").write_bytes(b"JUNK_RWM")
            (messy / "d3d9.dll").write_bytes(b"32BIT_DLL")
            (messy / "youneuoy_Data" / "plugins" / "lua" / "eop_campaign.lua").write_text("-- eop lua\n", encoding="utf-8")
            (messy / "data" / "sounds" / "sword.wav").write_bytes(b"RIFF")
            # UTF-8 text (missing UTF-16LE BOM!)
            (messy / "data" / "text" / "export_units.txt").write_text("{knights}Old Knights\n", encoding="utf-8")
            # Legacy bad config
            (messy / "oldmod.cfg").write_text(
                "[features]\nmod = mods/WrongName\ndisable_file_cache = 1\n[log]\nlevel = * info\n",
                encoding="utf-8",
            )

            out_dir = root / "game" / "mods" / "MyOldMod_M2EX"
            rep = convert_mod_to_m2ex(root / "messy_download", "MyOldMod_M2EX", cfg, output_dir=out_dir)

            self.assertGreaterEqual(rep.junk_skipped, 1)  # map.rwm skipped
            self.assertIn("d3d9.dll", rep.quarantined_32bit)
            self.assertIn("youneuoy_Data/", rep.quarantined_32bit)
            self.assertEqual(len(rep.eop_lua_scripts), 1)
            self.assertFalse((out_dir / "d3d9.dll").exists())
            self.assertTrue((out_dir / "_legacy_backup" / "d3d9.dll").is_file())
            self.assertIn("data/text/export_units.txt", rep.text_files_fixed)
            self.assertTrue((out_dir / "data" / "text" / "export_units.txt").read_bytes().startswith(b"\xff\xfe"))
            self.assertTrue(rep.needs_sound_cache)
            self.assertTrue((out_dir / "Launch_M2EX.bat").is_file())
            self.assertTrue((out_dir / "Build_Sound_Cache.bat").is_file())
            self.assertTrue((out_dir / "M2EX_MIGRATION_REPORT.md").is_file())

            cfg_out = (out_dir / "configuration.cfg").read_text(encoding="utf-8")
            self.assertIn("mod = mods/MyOldMod_M2EX", cfg_out)
            self.assertIn("level = * warning", cfg_out)
            self.assertIn("; disable_file_cache", cfg_out)
            self.assertTrue(rep.validation["ok"])

            # Verify unified `reconstruct_mod(..., mode="raw" vs mode="m2ex")` on an ingested CAS index
            from m2tw_indexer.ingest import ingest_mod
            from m2tw_indexer.reconstruct import reconstruct_mod

            ingest_mod(root / "messy_download", "OldMod", "1.0", cfg, commit=True)
            raw_out = root / "reconstruct_raw"
            r_raw = reconstruct_mod("OldMod@1.0", raw_out, cfg, mode="raw")
            self.assertEqual(r_raw.mode, "raw")
            self.assertIsNone(r_raw.m2ex_report)
            self.assertTrue((raw_out / "d3d9.dll").is_file())

            m2ex_out = root / "reconstruct_m2ex"
            r_m2ex = reconstruct_mod("OldMod@1.0", m2ex_out, cfg, mode="m2ex")
            self.assertEqual(r_m2ex.mode, "m2ex")
            self.assertIsNotNone(r_m2ex.m2ex_report)
            self.assertFalse((m2ex_out / "d3d9.dll").exists())
            self.assertTrue((m2ex_out / "_legacy_backup" / "d3d9.dll").is_file())
            self.assertTrue((m2ex_out / "Launch_M2EX.bat").is_file())
            self.assertTrue((m2ex_out / "data" / "text" / "export_units.txt").read_bytes().startswith(b"\xff\xfe"))

    def test_remove_mod_index_project_guard_and_gc(self) -> None:
        import os
        import stat
        from m2tw_indexer.gc import gc_orphaned_objects, remove_mod_index
        from m2tw_indexer.ingest import ingest_mod
        from orchestrator.project import init_project

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig(
                factory_root=root / "factory",
                data_vault=root / "data_vault",
                media_vault=root / "media_vault",
                inbox_dir=root / "inbox",
                projects_dir=root / "projects",
            )
            cfg.ensure_dirs()

            # Create ModA and ModB sharing 1 file + each having 1 unique file (ModB's unique file marked read-only!)
            mod_a = root / "mod_a"
            (mod_a / "data").mkdir(parents=True)
            (mod_a / "data" / "shared.bin").write_bytes(b"SHARED_BYTES_12345")
            (mod_a / "data" / "only_a.bin").write_bytes(b"ONLY_A_BYTES_12345")

            mod_b = root / "mod_b"
            (mod_b / "data").mkdir(parents=True)
            (mod_b / "data" / "shared.bin").write_bytes(b"SHARED_BYTES_12345")
            only_b = mod_b / "data" / "only_b.bin"
            only_b.write_bytes(b"ONLY_B_BYTES_1234567890")
            os.chmod(only_b, stat.S_IREAD)

            ingest_mod(mod_a, "ModA", "1.0", cfg, commit=True)
            ingest_mod(mod_b, "ModB", "1.0", cfg, commit=True)

            # Project referencing ModB must block non-forced removal
            init_project(cfg.projects_dir / "proj_b", "ModB@1.0", cfg, git_init=False)
            with self.assertRaises(ValueError):
                remove_mod_index("ModB@1.0", cfg, dry_run=False, force=False)

            # Dry-run with force reports 1 orphan media object without deleting
            dry = remove_mod_index("ModB@1.0", cfg, dry_run=True, force=True, run_gc=True)
            self.assertEqual(dry.gc_report["orphan_media_objects"], 1)
            self.assertTrue((cfg.indexes_dir / "ModB@1.0.json").is_file())

            # Commit removal + GC deletes ModB's read-only orphan while keeping ModA's shared + unique objects intact
            res = remove_mod_index("ModB@1.0", cfg, dry_run=False, force=True, run_gc=True)
            self.assertTrue(res.index_removed)
            self.assertEqual(res.gc_report["orphan_media_objects"], 1)
            self.assertEqual(res.gc_report["live_media_objects"], 2)

            # Second GC pass finds 0 orphans
            gc2 = gc_orphaned_objects(cfg, dry_run=True)
            self.assertEqual(gc2.orphan_media_objects, 0)
            self.assertEqual(gc2.live_media_objects, 2)


if __name__ == "__main__":
    unittest.main()
