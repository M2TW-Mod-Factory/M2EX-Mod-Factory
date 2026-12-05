"""Automated test suite for CAS ingestion, deduplication, purge safety, bit-for-bit reconstruction, and diff."""

from __future__ import annotations

import struct
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.cas import sha256_file
from m2tw_core.config import FactoryConfig
from m2tw_indexer.diff import diff_mod_indexes
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.reconstruct import reconstruct_mod


def _make_fake_dds(width: int, height: int) -> bytes:
    # Minimal 128-byte DDS header (magic + dwSize + flags + height + width)
    return b"DDS " + struct.pack("<III", 124, 0, height) + struct.pack("<I", width) + b"\x00" * 108


def _create_mini_mod(root: Path, variant: int = 1) -> None:
    (root / "data" / "unit_models" / "test_unit").mkdir(parents=True, exist_ok=True)
    (root / "data" / "sounds").mkdir(parents=True, exist_ok=True)
    (root / "saves").mkdir(parents=True, exist_ok=True)

    # Ignored junk files
    (root / "system.log.txt").write_text("ignored log", encoding="utf-8")
    (root / "saves" / "auto.sav").write_bytes(b"sav")

    # Config & skeleton
    (root / "configuration.cfg").write_text(f"[features]\nmod = mods/mini_v{variant}\n", encoding="utf-8")
    (root / "data" / "descr_skeleton.txt").write_text("type fs_musketeer\n", encoding="utf-8")

    # EDU
    (root / "data" / "export_descr_unit.txt").write_text(
        "type             Prussian Guard\n"
        "dictionary       Prussian_Guard\n"
        "category         infantry\n"
        "class            missile\n"
        "soldier          prussian_guard_m1, 60, 0, 1\n"
        "ownership        teutonic_order\n",
        encoding="utf-8",
    )

    # modeldb
    mesh_rel = "unit_models/test_unit/guard.mesh"
    diff_rel = "unit_models/test_unit/guard.texture"
    norm_rel = "unit_models/test_unit/guard_normal.texture"
    (root / "data" / "unit_models" / "battle_models.modeldb").write_text(
        "22 serialization::archive 3 0 0 0 0 1 0 0\n"
        "17 prussian_guard_m1\n"
        "1 1\n"
        f"{len(mesh_rel)} {mesh_rel} 100\n"
        "1\n"
        "14 teutonic_order\n"
        f"{len(diff_rel)} {diff_rel}\n"
        f"{len(norm_rel)} {norm_rel}\n"
        "12 fs_musketeer\n",
        encoding="utf-8",
    )

    # Media files (wrapped M2TW .texture with 48-byte prefix + DDS header)
    (root / "data" / "unit_models" / "test_unit" / "guard.mesh").write_bytes(b"MESH_DATA_STATIC")
    tex_prefix = b"\x01\x00\x00\x00" + b"\x00" * 44
    (root / "data" / "unit_models" / "test_unit" / "guard.texture").write_bytes(
        tex_prefix + _make_fake_dds(1024, 1024)
    )
    (root / "data" / "unit_models" / "test_unit" / "guard_normal.texture").write_bytes(
        tex_prefix + _make_fake_dds(1024, 1024)
    )
    (root / "data" / "sounds" / "shot.wav").write_bytes(b"RIFF_FAKE_WAV_" + bytes([variant]))


class TestFactoryCore(unittest.TestCase):
    def test_ingest_purge_reconstruct_and_diff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            cfg = FactoryConfig.default(dev_root=base)
            mod_v1 = base / "inbox" / "MiniMod_v1"
            _create_mini_mod(mod_v1, variant=1)

            # Capture expected file hashes before purge
            expected_hashes = {
                p.relative_to(mod_v1).as_posix(): sha256_file(p)
                for p in mod_v1.rglob("*")
                if p.is_file() and p.name not in {"system.log.txt", "auto.sav"}
            }

            # 1. Dry-run must not write index or delete source
            dry = ingest_mod(mod_v1, "MiniMod", "1.0", cfg, commit=False)
            self.assertEqual(dry.mode, "dry-run")
            self.assertEqual(dry.ignored_files, 2)
            self.assertEqual(dry.units_grade_a, 1)
            self.assertIsNone(dry.index_path)
            self.assertTrue(mod_v1.exists())

            # 2. Commit + purge must verify and remove inbox source
            res = ingest_mod(mod_v1, "MiniMod", "1.0", cfg, commit=True, purge=True)
            self.assertEqual(res.mode, "commit")
            self.assertTrue(res.purged_source)
            self.assertFalse(mod_v1.exists())
            self.assertEqual(res.data_files, 4)
            self.assertEqual(res.media_files, 4)
            self.assertEqual(res.units_grade_a, 1)

            # 3. Reconstruct bit-for-bit into fresh folder
            out_dir = base / "reconstructed"
            rec = reconstruct_mod("MiniMod@1.0", out_dir, cfg, verify=True)
            self.assertEqual(rec.missing_objects, [])
            self.assertEqual(rec.written_files, len(expected_hashes))
            for rel, digest in expected_hashes.items():
                restored = out_dir / Path(*rel.split("/"))
                self.assertTrue(restored.is_file(), f"Missing restored file {rel}")
                self.assertEqual(sha256_file(restored), digest)

            # 4. Incremental reconstruct skips unchanged files
            rec2 = reconstruct_mod("MiniMod@1.0", out_dir, cfg)
            self.assertEqual(rec2.written_files, 0)
            self.assertEqual(rec2.skipped_unchanged, len(expected_hashes))

            # 5. Ingest v2 -> deduplicates unchanged files & diff detects exact 2 changes
            mod_v2 = base / "inbox" / "MiniMod_v2"
            _create_mini_mod(mod_v2, variant=2)
            res2 = ingest_mod(mod_v2, "MiniMod", "2.0", cfg, commit=True)
            self.assertEqual(res2.new_objects, 2)  # configuration.cfg + shot.wav
            self.assertEqual(res2.dedup_objects, 6)

            d = diff_mod_indexes("MiniMod@1.0", "MiniMod@2.0", cfg)
            self.assertEqual(d.modified_data, ["configuration.cfg"])
            self.assertEqual(d.modified_media, ["data/sounds/shot.wav"])
            self.assertEqual(d.unchanged_count, 6)

    def test_factory_config_save_and_load(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            cfg = FactoryConfig(
                factory_root=base / "M2EX-Mod-Factory",
                data_vault=base / "custom-data-vault",
                media_vault=base / "custom-media-vault",
                inbox_dir=base / "custom-inbox",
                projects_dir=base / "custom-projects",
                game_root=base / "M2TW",
                m2ex_exe=base / "M2TW" / "M2EX.exe",
                workers=12,
            )
            cfg.factory_root.mkdir(parents=True, exist_ok=True)
            saved = cfg.save_local()
            loaded = FactoryConfig.from_file(saved)
            self.assertEqual(loaded.data_vault, cfg.data_vault.resolve())
            self.assertEqual(loaded.media_vault, cfg.media_vault.resolve())
            self.assertEqual(loaded.m2ex_exe, cfg.m2ex_exe.resolve())
            self.assertEqual(loaded.workers, 12)


if __name__ == "__main__":
    unittest.main()
