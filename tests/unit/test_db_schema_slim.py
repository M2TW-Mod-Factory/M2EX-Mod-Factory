"""Tests for slimmed factory.db schema, assets.rig_family migration, and rig_family lookup."""

from __future__ import annotations

import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema, stats
from m2tw_studio.composer_service import list_composer_parts


class TestDbSchemaSlim(unittest.TestCase):
    def test_fresh_schema_has_rig_family_and_omits_dead_tables(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = FactoryConfig.default(dev_root=Path(tmp))
            conn = connect(config=cfg)
            try:
                init_schema(conn)
                tables = {
                    r[0]
                    for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
                }
                for dead in ("assemblies", "projects", "layers", "layer_overrides"):
                    self.assertNotIn(dead, tables)
                for active in (
                    "meta",
                    "mods",
                    "blobs",
                    "files",
                    "atoms",
                    "atom_edges",
                    "units",
                    "unit_sources",
                    "unit_atoms",
                    "unit_pairs",
                    "validations",
                    "config_records",
                    "mod_record_refs",
                    "assets",
                    "asset_mod_refs",
                    "asset_relations",
                ):
                    self.assertIn(active, tables)
                cols = {r[1] for r in conn.execute("PRAGMA table_info(assets)").fetchall()}
                self.assertIn("rig_family", cols)
            finally:
                conn.close()

    def test_existing_db_migrates_assets_rig_family_column(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_file = Path(tmp) / "legacy.db"
            raw = sqlite3.connect(db_file)
            raw.executescript(
                """
                CREATE TABLE mods(mod_id TEXT PRIMARY KEY, engine TEXT NOT NULL);
                CREATE TABLE blobs(sha256 TEXT PRIMARY KEY, vault TEXT NOT NULL, size INTEGER NOT NULL);
                CREATE TABLE assets(
                  sha256 TEXT PRIMARY KEY,
                  kind TEXT NOT NULL,
                  source_tier TEXT NOT NULL,
                  primary_mod_id TEXT NOT NULL,
                  role_tag TEXT NOT NULL,
                  vault TEXT NOT NULL,
                  size INTEGER NOT NULL,
                  copyright_status TEXT NOT NULL DEFAULT 'unverified',
                  meta_json TEXT);
                """
            )
            raw.commit()
            raw.close()

            conn = connect(path=db_file)
            try:
                cols = {r[1] for r in conn.execute("PRAGMA table_info(assets)").fetchall()}
                self.assertIn("rig_family", cols)
            finally:
                conn.close()

            # Re-opening must be idempotent.
            conn2 = connect(path=db_file)
            try:
                cols2 = {r[1] for r in conn2.execute("PRAGMA table_info(assets)").fetchall()}
                self.assertIn("rig_family", cols2)
            finally:
                conn2.close()

    def test_rig_family_lookup_prefers_assets_and_falls_back_to_atoms(self) -> None:
        sha_asset = "a" * 64
        sha_legacy = "b" * 64
        with tempfile.TemporaryDirectory() as tmp:
            cfg = FactoryConfig.default(dev_root=Path(tmp))
            conn = connect(config=cfg)
            try:
                init_schema(conn)
                conn.execute("INSERT INTO mods(mod_id, engine, name) VALUES('m1', 'm2ex', 'Mod 1')")
                conn.execute("INSERT INTO blobs(sha256, vault, size) VALUES(?, 'media', 100)", (sha_asset,))
                conn.execute("INSERT INTO blobs(sha256, vault, size) VALUES(?, 'media', 100)", (sha_legacy,))
                conn.execute(
                    "INSERT INTO files(mod_id, rel_path, sha256) VALUES('m1', 'data/unit_models/knight_lod0.mesh', ?)",
                    (sha_asset,),
                )
                conn.execute(
                    "INSERT INTO files(mod_id, rel_path, sha256) VALUES('m1', 'data/unit_models/horse_lod0.mesh', ?)",
                    (sha_legacy,),
                )
                # assets.rig_family takes precedence over atoms.meta_json for sha_asset;
                # sha_legacy has NULL rig_family on assets and falls back to atoms.meta_json.
                conn.execute(
                    """
                    INSERT INTO assets(sha256, kind, source_tier, primary_mod_id, role_tag, vault, size, rig_family)
                    VALUES(?, 'geometry', 'official_base', 'm1', 'core_asset', 'media', 100, 'humanoid_standard')
                    """,
                    (sha_asset,),
                )
                conn.execute(
                    """
                    INSERT INTO assets(sha256, kind, source_tier, primary_mod_id, role_tag, vault, size, rig_family)
                    VALUES(?, 'geometry', 'official_base', 'm1', 'core_asset', 'media', 100, NULL)
                    """,
                    (sha_legacy,),
                )
                conn.execute(
                    "INSERT INTO atoms(sha256, engine, kind, format_id, meta_json) VALUES(?, 'm2ex', 'geometry', 'm2tw.mesh', ?)",
                    (
                        sha_asset,
                        json.dumps({
                            "sample_rel_path": "data/unit_models/knight_lod0.mesh",
                            "rig_family": "stale_atom_rig",
                            "can_decompose": True,
                        }),
                    ),
                )
                conn.execute(
                    "INSERT INTO atoms(sha256, engine, kind, format_id, meta_json) VALUES(?, 'm2ex', 'geometry', 'm2tw.mesh', ?)",
                    (
                        sha_legacy,
                        json.dumps({
                            "sample_rel_path": "data/unit_models/horse_lod0.mesh",
                            "rig_family": "non_humanoid_mount",
                            "can_decompose": False,
                        }),
                    ),
                )
                conn.commit()

                st = stats(conn)
                self.assertEqual(
                    st["mesh_rig_families"],
                    {"humanoid_standard": 1, "non_humanoid_mount": 1},
                )
            finally:
                conn.close()

            body_res = list_composer_parts(cfg, category="body")
            self.assertEqual(body_res["total"], 1)
            self.assertEqual(body_res["items"][0]["mesh_sha"], sha_asset)
            self.assertEqual(body_res["items"][0]["rig_family"], "humanoid_standard")

            mount_res = list_composer_parts(cfg, category="mount")
            self.assertEqual(mount_res["total"], 1)
            self.assertEqual(mount_res["items"][0]["mesh_sha"], sha_legacy)
            self.assertEqual(mount_res["items"][0]["rig_family"], "non_humanoid_mount")
