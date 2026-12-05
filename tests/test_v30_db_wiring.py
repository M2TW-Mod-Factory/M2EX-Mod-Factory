"""Unit tests for v3.0 DB wiring of settlement_world, campaign_data, units_text, and projectiles parsers."""

from __future__ import annotations

import json
import sqlite3
import struct
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_core.i18n import encode_m2tw_utf16le
from m2tw_indexer import db as fdb
from m2tw_indexer.ingest import ingest_mod

_BOOST_MAGIC = b"\x16\x00\x00\x00serialization::archive"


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


def _lp_str(s: str) -> bytes:
    b = s.encode("ascii")
    return struct.pack("<I", len(b)) + b


def _make_worldpkgdesc_bytes(name: str, category: str, world_path: str, culture: str) -> bytes:
    header = _BOOST_MAGIC + bytes([3]) + b"\x04\x08\x04\x08" + b"\x00" * 6
    body = (
        _lp_str(name)
        + _lp_str(category)
        + b"\x00\x00"
        + _lp_str(world_path)
        + b"\x00\x00"
        + struct.pack("<I", 2)
        + b"\x00\x00"
        + _lp_str("Culture")
        + _lp_str(culture)
        + _lp_str("Size")
        + _lp_str("city")
    )
    return header + body


def _make_world_bytes(cas_path: str, tex_path: str, anim_path: str) -> bytes:
    header = _BOOST_MAGIC + bytes([3])
    return header + b"\x00" + _lp_str(cas_path) + b"\x00" + _lp_str(tex_path) + b"\x00" + _lp_str(anim_path)


class TestV30DbWiring(unittest.TestCase):
    def test_synthetic_end_to_end_wiring_and_pure_sha256_relations(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = _cfg(root)
            d = root / "mod_src" / "data"
            (d / "settlements" / "test_culture").mkdir(parents=True)
            (d / "world" / "maps" / "base").mkdir(parents=True)
            (d / "world" / "maps" / "campaign" / "test_camp").mkdir(parents=True)
            (d / "text" / "english").mkdir(parents=True)
            (d / "models_strat" / "resources").mkdir(parents=True)
            (d / "models_siege").mkdir(parents=True)
            (d / "models_effects").mkdir(parents=True)
            (d / "textures").mkdir(parents=True)
            (d / "ui" / "resources").mkdir(parents=True)
            (d / "ui" / "ancillaries").mkdir(parents=True)
            (d / "animations").mkdir(parents=True)
            (d / "skeletons").mkdir(parents=True)

            # Dummy referenced binary/text assets
            for rel in (
                "settlements/test_culture/city.cas",
                "settlements/test_culture/wall.texture",
                "settlements/test_culture/gate.anim",
                "models_strat/resources/gold.cas",
                "models_strat/climate_tree.cas",
                "models_siege/catapult.cas",
                "models_siege/catapult_bones.txt",
                "models_siege/catapult_col.txt",
                "models_siege/catapult_pf.txt",
                "models_effects/bolt.cas",
                "textures/flame_trail.tga",
                "textures/climate_env.dds",
                "ui/resources/resource_gold.tga",
                "ui/ancillaries/squire.tga",
                "animations/catapult_idle.cas",
                "world/maps/campaign/test_camp/campaign_script.txt",
            ):
                (d / rel).write_bytes(f"DUMMY:{rel}".encode("utf-8"))

            # .world and .worldpkgdesc
            w_rel = "data/settlements/test_culture/test_city.world"
            (d / "settlements" / "test_culture" / "test_city.world").write_bytes(
                _make_world_bytes(
                    "data/settlements/test_culture/city.cas",
                    "data/settlements/test_culture/wall.texture",
                    "data/settlements/test_culture/gate.anim",
                )
            )
            (d / "settlements" / "test_culture" / "test_city.worldpkgdesc").write_bytes(
                _make_worldpkgdesc_bytes("test_city", "settlement", w_rel, "northern_european")
            )

            # Core prerequisite configs (faction, edb, edu, skeleton)
            (d / "descr_sm_factions.txt").write_text(
                "faction england\nculture northern_european\nreligion catholic\n",
                encoding="utf-8",
            )
            (d / "export_descr_buildings.txt").write_text(
                "building barracks\n{\nlevels town_watch\n{\ntown_watch city\n{\ncapability\n{\n}\n}\n}\n}\n",
                encoding="utf-8",
            )
            (d / "export_descr_unit.txt").write_text(
                "type             Test Spearmen\n"
                "dictionary       Test_Spearmen\n"
                "category         infantry\n"
                "class            spearmen\n"
                "soldier          test_spearmen, 40, 0, 1\n",
                encoding="utf-8",
            )
            (d / "descr_skeleton.txt").write_text(
                "type catapult_skel\n"
                "default_cas data/animations/catapult_idle.cas\n",
                encoding="utf-8",
            )

            # Campaign data (6 files)
            (d / "descr_sm_resources.txt").write_text(
                "type gold\ntrade_value 10\nitem data/models_strat/resources/gold.cas\n"
                "icon data/ui/resources/resource_gold.tga\nhas_mine\n",
                encoding="utf-8",
            )
            (d / "descr_climates.txt").write_text(
                "climates\n{\ntemperate\n}\n"
                "climate temperate\n{\ncolour 10 20 30\nheat 1\n"
                "strategy summer tree data/models_strat/climate_tree.cas 5\n"
                "env_map data/textures/climate_env.dds\n}\n",
                encoding="utf-8",
            )
            (d / "world" / "maps" / "base" / "descr_regions.txt").write_text(
                "London_Province\nLondon\nengland\nenglish_rebels\n10 20 30\ngold\n5\n3\n",
                encoding="utf-8",
            )
            (d / "export_descr_character_traits.txt").write_text(
                "Trait Brave\nCharacters family\nAntiTraits Coward\nLevel Brave_1\nDescription Brave_1_desc\nThreshold 1\n"
                "Trait Coward\nCharacters family\nLevel Coward_1\nDescription Coward_1_desc\nThreshold 1\n",
                encoding="utf-8",
            )
            (d / "export_descr_ancillaries.txt").write_text(
                "Ancillary loyal_squire\nType general\nImage data/ui/ancillaries/squire.tga\n"
                "Description loyal_squire_desc\nEffectsDescription loyal_squire_eff\n",
                encoding="utf-8",
            )
            (d / "world" / "maps" / "campaign" / "test_camp" / "descr_strat.txt").write_text(
                "campaign test_camp\n"
                "playable\nengland\nend\n"
                "faction england, balanced smith\n"
                "settlement\n{\nlevel large_town\nregion London_Province\nyear_founded 0\npopulation 5000\n"
                "building\n{\ntype barracks town_watch\n}\n}\n"
                "character Rufus, general, male, leader, age 30, x 10, y 20\n"
                "traits Brave 1\n"
                "ancillaries loyal_squire\n"
                "army\nunit Test Spearmen exp 1 armour 0 weapon_lvl 0\n"
                "script data/world/maps/campaign/test_camp/campaign_script.txt\n",
                encoding="utf-8",
            )

            # Localization text (UTF-16LE) + decoy descr_names.txt
            (d / "descr_names.txt").write_text("faction: england\ncharacters\nRufus\n", encoding="utf-8")
            (d / "text" / "english" / "export_units.txt").write_bytes(
                encode_m2tw_utf16le(
                    "{Test_Spearmen}Test Spearmen\n"
                    "{Test_Spearmen_descr}Sturdy spearmen.\n"
                    "{Test_Spearmen_descr_short}Spearmen.\n"
                )
            )
            (d / "text" / "english" / "names.txt").write_bytes(encode_m2tw_utf16le("{Rufus}Rufus\n"))
            (d / "text" / "english" / "export_vnvs.txt").write_bytes(
                encode_m2tw_utf16le(
                    "{Brave_1_desc}Brave in battle.\n"
                    "{loyal_squire_desc}A loyal squire.\n"
                    "{loyal_squire_eff}+1 Command\n"
                )
            )

            # Projectiles & engines
            (d / "descr_projectile.txt").write_text(
                "projectile bolt\ndamage 10\nmodel data/models_effects/bolt.cas, 100\n"
                "triangle\ntexture data/textures/flame_trail.tga\nend\n"
                "projectile flaming_bolt\nflaming bolt\ndamage 12\n",
                encoding="utf-8",
            )
            (d / "descr_engines.txt").write_text(
                "type catapult\nculture all\nclass catapult\n"
                "engine_model_group normal\n"
                "engine_skeleton catapult_skel\n"
                "engine_bone_map data/models_siege/catapult_bones.txt\n"
                "engine_collision data/models_siege/catapult_col.txt\n"
                "engine_mesh data/models_siege/catapult.cas, 200\n"
                "pathfinding_data data/models_siege/catapult_pf.txt\n",
                encoding="utf-8",
            )
            (d / "descr_mounted_engines.txt").write_text(
                "type mounted_ballista\nculture all\nclass ballista\n"
                "engine_model_group normal\n"
                "engine_mesh data/models_siege/catapult.cas, 150\n",
                encoding="utf-8",
            )

            ingest_mod(root / "mod_src", "v30_test_mod", "m2tw", cfg, official_base=False, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)

            conn = fdb.connect(cfg, readonly=True)
            try:
                counts = {
                    r["kind"]: r["cnt"]
                    for r in conn.execute(
                        "SELECT kind, COUNT(*) AS cnt FROM config_records GROUP BY kind"
                    ).fetchall()
                }
                for expected_kind in (
                    "worldpkgdesc",
                    "world",
                    "descr_strat",
                    "region",
                    "resource",
                    "climate",
                    "trait",
                    "ancillary",
                    "unit_text",
                    "name_text",
                    "vnv_text",
                    "projectile",
                    "engine",
                    "mounted_engine",
                ):
                    self.assertGreater(counts.get(expected_kind, 0), 0, f"Missing kind {expected_kind}")

                self.assertEqual(counts["name_text"], 1)  # descr_names.txt must not be ingested as name_text
                self.assertEqual(counts["unit_text"], 1)

                ut_doc = json.loads(
                    conn.execute(
                        "SELECT doc_json FROM config_records WHERE kind='unit_text' AND record_key='test_spearmen'"
                    ).fetchone()["doc_json"]
                )
                self.assertEqual(ut_doc["name"], "Test Spearmen")

                non_sha256 = conn.execute(
                    "SELECT COUNT(*) FROM asset_relations WHERE LENGTH(parent_sha256) != 64 OR LENGTH(child_sha256) != 64"
                ).fetchone()[0]
                self.assertEqual(non_sha256, 0)

                rel_types = {
                    r["relation_type"]
                    for r in conn.execute("SELECT DISTINCT relation_type FROM asset_relations").fetchall()
                }
                for expected_rel in (
                    "has_world",
                    "has_world_record",
                    "uses_settlement_cas",
                    "uses_settlement_texture",
                    "uses_settlement_anim",
                    "belongs_to_faction",
                    "has_resource",
                    "has_resource_model",
                    "has_resource_icon",
                    "has_climate_env_map",
                    "has_climate_model",
                    "anti_trait",
                    "has_vnv_text",
                    "has_ancillary_image",
                    "uses_campaign_script",
                    "includes_faction",
                    "includes_region",
                    "places_building",
                    "assigns_trait",
                    "assigns_ancillary",
                    "spawns_unit",
                    "has_unit_text",
                    "uses_projectile_model",
                    "uses_projectile_texture",
                    "flaming_variant",
                    "uses_engine_mesh",
                    "uses_engine_bone_map",
                    "uses_engine_collision",
                    "uses_engine_data",
                ):
                    self.assertIn(expected_rel, rel_types, f"Missing relation_type {expected_rel}")
            finally:
                conn.close()

    def test_vanilla_factory_db_records_and_zero_non_sha256_edges(self) -> None:
        db_file = Path(r"D:\M2TW_Dev\m2ex-data-vault\db\factory.db")
        if not db_file.is_file():
            self.skipTest("D:\\M2TW_Dev\\m2ex-data-vault\\db\\factory.db not present")

        conn = sqlite3.connect(f"file:{db_file}?mode=ro", uri=True)
        try:
            counts = {
                r[0]: r[1]
                for r in conn.execute("SELECT kind, COUNT(*) FROM config_records GROUP BY kind").fetchall()
            }
            for k in (
                "worldpkgdesc",
                "world",
                "descr_strat",
                "region",
                "resource",
                "climate",
                "trait",
                "ancillary",
                "unit_text",
                "name_text",
                "vnv_text",
                "projectile",
                "engine",
                "mounted_engine",
            ):
                self.assertGreater(counts.get(k, 0), 0, f"factory.db missing config_records kind={k}")

            non_sha256 = conn.execute(
                "SELECT COUNT(*) FROM asset_relations WHERE LENGTH(parent_sha256) != 64 OR LENGTH(child_sha256) != 64"
            ).fetchone()[0]
            self.assertEqual(non_sha256, 0)
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
