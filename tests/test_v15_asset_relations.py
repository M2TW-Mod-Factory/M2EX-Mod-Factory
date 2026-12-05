"""Unit tests for v1.5 pure SHA-256 asset & relation tables (assets, asset_mod_refs, asset_relations)."""

from __future__ import annotations

import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb
from m2tw_indexer.ingest import ingest_mod


def _cfg(root: Path) -> FactoryConfig:
    cfg = FactoryConfig(
        factory_root=root / "factory",
        data_vault=root / "data_vault",
        media_vault=root / "media_vault",
        inbox_dir=root / "inbox",
        projects_dir=root / "projects",
    )
    cfg.ensure_dirs()
    return cfg


class TestV15AssetRelations(unittest.TestCase):
    def test_assets_role_tags_tier_priority_and_pure_sha256_relations(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = _cfg(root)

            # Build a minimal vanilla mod with EDU, descr_mount, battle_models.modeldb,
            # meshes, textures (diffuse/normal/att_diffuse/att_normal), unit card, and script template.
            v_data = root / "vanilla_src" / "data"
            (v_data / "unit_models" / "_Units" / "Knights" / "textures").mkdir(parents=True)
            (v_data / "unit_models" / "AttachmentSets").mkdir(parents=True)
            (v_data / "unit_models" / "Mounts" / "Warhorse" / "textures").mkdir(parents=True)
            (v_data / "ui" / "units" / "northern_european").mkdir(parents=True)
            (v_data / "scripts").mkdir(parents=True)

            (v_data / "unit_models" / "_Units" / "Knights" / "gothic_lod0.mesh").write_bytes(b"MESH_GOTHIC")
            (v_data / "unit_models" / "_Units" / "Knights" / "officer_lod0.mesh").write_bytes(b"MESH_OFFICER")
            (v_data / "unit_models" / "_Units" / "Knights" / "textures" / "gothic_hre.texture").write_bytes(b"DIFF_HRE")
            (v_data / "unit_models" / "_Units" / "Knights" / "textures" / "gothic_normal.texture").write_bytes(b"NORM_HRE")
            (v_data / "unit_models" / "AttachmentSets" / "heater_hre_diff.texture").write_bytes(b"ATT_DIFF")
            (v_data / "unit_models" / "AttachmentSets" / "heater_hre_norm.texture").write_bytes(b"ATT_NORM")

            (v_data / "unit_models" / "Mounts" / "Warhorse" / "warhorse_lod0.mesh").write_bytes(b"MESH_HORSE")
            (v_data / "unit_models" / "Mounts" / "Warhorse" / "textures" / "warhorse_hre.texture").write_bytes(b"HORSE_DIFF")
            (v_data / "unit_models" / "Mounts" / "Warhorse" / "textures" / "warhorse_normal.texture").write_bytes(b"HORSE_NORM")

            (v_data / "ui" / "units" / "northern_european").mkdir(parents=True, exist_ok=True)
            (v_data / "ui" / "unit_info" / "northern_european").mkdir(parents=True, exist_ok=True)
            (v_data / "ui" / "northern_european" / "buildings").mkdir(parents=True, exist_ok=True)
            (v_data / "ui" / "units" / "northern_european" / "#gothic_knights.tga").write_bytes(b"TGA_CARD")
            (v_data / "ui" / "unit_info" / "northern_european" / "gothic_knights_info.tga").write_bytes(b"TGA_INFO")
            (v_data / "ui" / "northern_european" / "buildings" / "#northern_european_market_stall.tga").write_bytes(b"TGA_BLDG")
            (v_data / "animations").mkdir(parents=True, exist_ok=True)
            (v_data / "animations" / "knight_idle.cas").write_bytes(b"CAS_IDLE")
            (v_data / "descr_skeleton.txt").write_text(
                "type\tMTW2_Knight\n\tanim\tdefault\tdata/animations/knight_idle.cas\n",
                encoding="utf-8",
            )
            (v_data / "scripts").mkdir(parents=True, exist_ok=True)
            (v_data / "scripts" / "campaign_script.nut").write_text("function init() { return {{gold}}; }", encoding="utf-8")

            (v_data / "descr_mount.txt").write_text(
                "type armoured horse\nclass horse\nmodel Mount_Warhorse\n",
                encoding="utf-8",
            )
            (v_data / "export_descr_unit.txt").write_text(
                "type Gothic Knights\ndictionary Gothic_Knights\nsoldier Gothic_Knights, 30, 0, 1\nofficer Knight_Officer\nmount armoured horse\nownership hre\n",
                encoding="utf-8",
            )
            (v_data / "export_descr_buildings.txt").write_text(
                """
building market
{
    levels market_stall
    {
        market_stall requires factions { hre, }
        {
            capability
            {
            }
        }
    }
}
building barracks
{
    levels army_barracks
    {
        army_barracks requires factions { hre, } and building_present_min_level market market_stall
        {
            capability
            {
                recruit_pool "Gothic Knights" 1 0.5 4 0 requires factions { hre, }
            }
        }
    }
}
""",
                encoding="utf-8",
            )

            def _s(val: str) -> str:
                return f"{len(val)} {val}"

            mdb_gothic = " ".join(
                [
                    _s("Gothic_Knights"),
                    "1.0",
                    "1",
                    _s("unit_models/_Units/Knights/gothic_lod0.mesh"),
                    "100",
                    "1",
                    _s("hre"),
                    _s("unit_models/_Units/Knights/textures/gothic_hre.texture"),
                    _s("unit_models/_Units/Knights/textures/gothic_normal.texture"),
                    _s(""),
                    "1",
                    _s("hre"),
                    _s("unit_models/AttachmentSets/heater_hre_diff.texture"),
                    _s("unit_models/AttachmentSets/heater_hre_norm.texture"),
                    "0",
                    "1",
                    _s("MTW2_Knight"),
                ]
            )
            mdb_officer = " ".join(
                [
                    _s("Knight_Officer"),
                    "1.0",
                    "1",
                    _s("unit_models/_Units/Knights/officer_lod0.mesh"),
                    "100",
                    "0",
                    "0",
                    "1",
                    _s("MTW2_Knight"),
                ]
            )
            mdb_horse = " ".join(
                [
                    _s("Mount_Warhorse"),
                    "1.0",
                    "1",
                    _s("unit_models/Mounts/Warhorse/warhorse_lod0.mesh"),
                    "100",
                    "1",
                    _s("hre"),
                    _s("unit_models/Mounts/Warhorse/textures/warhorse_hre.texture"),
                    _s("unit_models/Mounts/Warhorse/textures/warhorse_normal.texture"),
                    _s(""),
                    "0",
                    "1",
                    _s("MTW2_Horse"),
                ]
            )
            (v_data / "unit_models" / "battle_models.modeldb").write_text(
                f"22 serialization::archive 3 0 0 3\n{mdb_gothic}\n{mdb_officer}\n{mdb_horse}\n",
                encoding="utf-8",
            )

            ingest_mod(root / "vanilla_src", "vanilla", "m2tw", cfg, official_base=True, commit=True)

            # Ingest a third-party mod sharing the exact same mesh blob to verify tier priority
            m_data = root / "mod_src" / "data"
            (m_data / "unit_models" / "_Units" / "Knights").mkdir(parents=True)
            (m_data / "unit_models" / "_Units" / "Knights" / "gothic_lod0.mesh").write_bytes(b"MESH_GOTHIC")
            ingest_mod(root / "mod_src", "custom_mod", "1.0", cfg, official_base=False, commit=True)

            res = fdb.rebuild_db(cfg, include_catalog_units=False)
            self.assertGreater(res["assets"], 0)
            self.assertGreater(res["asset_mod_refs"], 0)
            self.assertGreater(res["asset_relations"], 0)

            conn = fdb.connect(cfg, readonly=True)
            try:
                # 1. Role tags separate derived_unit_card / script_template / core_asset
                roles = {r["role_tag"] for r in conn.execute("SELECT DISTINCT role_tag FROM assets")}
                self.assertEqual(roles, {"core_asset", "derived_unit_card", "script_template"})

                # 2. Provenance tier priority: shared mesh keeps vanilla@m2tw as primary_mod_id
                mesh_sha = conn.execute(
                    "SELECT sha256 FROM asset_mod_refs WHERE rel_path LIKE '%gothic_lod0.mesh' LIMIT 1"
                ).fetchone()[0]
                mesh_asset = conn.execute("SELECT * FROM assets WHERE sha256=?", (mesh_sha,)).fetchone()
                self.assertEqual(mesh_asset["source_tier"], "vanilla")
                self.assertEqual(mesh_asset["primary_mod_id"], "vanilla@m2tw")
                self.assertIn("uv_layout", json.loads(mesh_asset["meta_json"]))

                # Both mods recorded in asset_mod_refs
                mods_for_mesh = {
                    r[0] for r in conn.execute("SELECT mod_id FROM asset_mod_refs WHERE sha256=?", (mesh_sha,))
                }
                self.assertEqual(mods_for_mesh, {"vanilla@m2tw", "custom_mod@1.0"})

                # 3. Pure SHA256 <-> SHA256 edges exist for modeldb, edu, mount, edb, skeleton, officer, cards
                rel_types = {
                    r[0] for r in conn.execute("SELECT DISTINCT relation_type FROM asset_relations")
                }
                self.assertTrue(
                    {
                        "uses_diffuse",
                        "uses_normal",
                        "uses_att_diffuse",
                        "uses_att_normal",
                        "binds_normal",
                        "uses_soldier_mesh",
                        "uses_mount",
                        "uses_mount_mesh",
                        "uses_mount_diffuse",
                        "uses_mount_normal",
                        "uses_skeleton",
                        "uses_animation",
                        "has_unit_card",
                        "has_info_card",
                        "has_building_icon",
                        "has_officer",
                        "recruits_unit",
                        "requires_building",
                    }.issubset(rel_types),
                    rel_types,
                )

                # Zero filename strings in parent_sha256 / child_sha256
                bad = conn.execute(
                    """
                    SELECT COUNT(*) FROM asset_relations
                    WHERE length(parent_sha256) != 64 OR length(child_sha256) != 64
                       OR parent_sha256 LIKE '%.%' OR child_sha256 LIKE '%.%'
                       OR parent_sha256 LIKE '%/%' OR child_sha256 LIKE '%/%'
                    """
                ).fetchone()[0]
                self.assertEqual(bad, 0)
            finally:
                conn.close()

            # 4. CHECK constraint rejects filename strings
            rw = fdb.connect(cfg)
            try:
                with self.assertRaises(sqlite3.IntegrityError):
                    rw.execute(
                        "INSERT INTO asset_relations(parent_sha256,child_sha256,relation_type,faction,source_mod_id) VALUES(?,?,?,?,?)",
                        ("not_a_sha256.mesh", "a" * 64, "uses_diffuse", "hre", "vanilla@m2tw"),
                    )
            finally:
                rw.close()
