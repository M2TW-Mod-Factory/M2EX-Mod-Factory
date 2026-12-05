"""Unit tests for v2.2 culture, faction, belief, and building_battle parsers & relations."""

from __future__ import annotations

import gzip
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.parsers.building_battle import (
    parse_descr_building_battle_full,
    parse_descr_building_battle_text,
)
from m2tw_indexer.parsers.cultures import parse_descr_cultures_full, parse_descr_cultures_text
from m2tw_indexer.parsers.factions import parse_descr_beliefs_text, parse_descr_sm_factions_text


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


class TestV22CultureParsers(unittest.TestCase):
    def test_dynamic_cultures_more_than_seven(self) -> None:
        culture_names = [
            "southern_european",
            "northern_european",
            "eastern_european",
            "middle_eastern",
            "mesoamerican",
            "nordic_custom",
            "steppe_horde",
            "high_elven",
            "dwarven_hold",
        ]
        blocks = [
            "symbol data/models_strat/residences/symbol.CAS",
            "siege data/models_strat/residences/siege_icon.CAS",
        ]
        for idx, cname in enumerate(culture_names):
            blocks.append(
                f"""
culture {cname}
portrait_mapping {cname}_portraits
rebel_standard_index {idx}
{{
village
{{
    normal data/models_strat/residences/{cname}_village.CAS, settlement_{cname}_1
    card data/ui/{cname}/cities/{cname}_village.tga
}}
city
{{
    normal data/models_strat/residences/{cname}_city.CAS, settlement_{cname}_4
    card data/ui/{cname}/cities/{cname}_city.tga
}}
}}
fort data/models_strat/residences/{cname}_fort.CAS, fort_{cname}
fort_cost 500
watchtower data/models_strat/residences/{cname}_watchtower.CAS
port_land data/models_strat/residences/{cname}_port_land.CAS, port_{cname}
port_sea data/models_strat/residences/{cname}_port_sea.CAS
spy spy.tga spy_info.tga spy.tga 350 1 1
"""
            )
        full = parse_descr_cultures_full("\n".join(blocks))
        self.assertEqual(len(full["cultures"]), 9)
        self.assertEqual(full["cultures_order"], culture_names)
        self.assertEqual(full["globals"]["symbol"], "data/models_strat/residences/symbol.CAS")

        dwarven = full["cultures"]["dwarven_hold"]
        self.assertEqual(dwarven["portrait_mapping"], "dwarven_hold_portraits")
        self.assertEqual(dwarven["rebel_standard_index"], 8)
        self.assertEqual(
            dwarven["settlements"]["village"]["normal"],
            "data/models_strat/residences/dwarven_hold_village.CAS",
        )
        self.assertEqual(dwarven["structures"]["fort"]["model"], "data/models_strat/residences/dwarven_hold_fort.CAS")
        self.assertEqual(len(dwarven["ports"]), 2)
        self.assertEqual(dwarven["agents"]["spy"]["cost"], 350)
        self.assertEqual(len(dwarven["cas_paths"]), 6)

    def test_factions_and_beliefs_parsers(self) -> None:
        factions_txt = """
; Faction definitions
faction                     gondor_custom
culture                     high_elven
religion                    arcana
symbol                      models_strat/symbol_gondor.CAS
rebel_symbol                models_strat/symbol_rebels.CAS
primary_colour              red 220, green 220, blue 230
secondary_colour            red 20, green 40, blue 90
loading_logo                loading_screen/symbols/symbol128_gondor.tga
standard_index              19
custom_battle_availability  yes
can_sap                     no
has_family_tree             yes
"""
        factions = parse_descr_sm_factions_text(factions_txt)
        self.assertIn("gondor_custom", factions)
        g = factions["gondor_custom"]
        self.assertEqual(g["culture"], "high_elven")
        self.assertEqual(g["religion"], "arcana")
        self.assertEqual(g["primary_colour"], {"r": 220, "g": 220, "b": 230})
        self.assertEqual(g["secondary_colour"], {"r": 20, "g": 40, "b": 90})
        self.assertEqual(g["standard_index"], 19)
        self.assertTrue(g["custom_battle_availability"])
        self.assertFalse(g["can_sap"])

        beliefs_txt = """
; Beliefs
arcana
data/ui/pips/pip_arcana_pos.tga
data/ui/pips/pip_arcana_neg.tga
ARCANA_ORDER
ARCANA_UNREST

old_gods
data/ui/pips/pip_old_pos.tga
data/ui/pips/pip_old_neg.tga
OLD_ORDER
OLD_UNREST
"""
        beliefs = parse_descr_beliefs_text(beliefs_txt)
        self.assertEqual(set(beliefs.keys()), {"arcana", "old_gods"})
        self.assertEqual(beliefs["arcana"]["order_pip"], "data/ui/pips/pip_arcana_pos.tga")
        self.assertEqual(beliefs["arcana"]["unrest_tooltip"], "ARCANA_UNREST")

    def test_building_battle_parser(self) -> None:
        bb_txt = """
stat_cats
{
    medium_stone
    {
        full_health 1000
        battle_stats flammability_low impact_damage_medium
    }
}

abbey
{
    stat_cat medium_stone
    localised_name abbey
}

citadel_keep
{
    stat_cat medium_stone
    localised_name citadel_keep
    level
    {
        min_health 500
        item data/models_building/citadel_keep_lvl1.cas
    }
    culture high_elven
    {
        item data/models_building/elven_keep.cas
    }
}
"""
        full = parse_descr_building_battle_full(bb_txt)
        self.assertIn("medium_stone", full["stat_cats"])
        self.assertEqual(full["stat_cats"]["medium_stone"]["full_health"], 1000)

        buildings = parse_descr_building_battle_text(bb_txt)
        self.assertIn("abbey", buildings)
        self.assertEqual(buildings["abbey"]["stat_cat"], "medium_stone")
        self.assertIn("citadel_keep", buildings)
        self.assertIn("data/models_building/citadel_keep_lvl1.cas", buildings["citadel_keep"]["cas_paths"])
        self.assertIn("data/models_building/elven_keep.cas", buildings["citadel_keep"]["cas_paths"])
        self.assertIn("high_elven", buildings["citadel_keep"]["cultures"])

    def test_end_to_end_ingest_config_records_and_pure_sha256_relations(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = _cfg(root)
            v_data = root / "mod_src" / "data"
            (v_data / "models_strat" / "residences").mkdir(parents=True)
            (v_data / "models_building").mkdir(parents=True)
            (v_data / "ui" / "pips").mkdir(parents=True)

            # Create 8 dynamic cultures (>7) + matching cas/tga files
            cultures_lines = []
            for idx in range(8):
                cname = f"culture_{idx}"
                cas_rel = v_data / "models_strat" / "residences" / f"{cname}_village.CAS"
                cas_rel.write_bytes(f"CAS_{cname}".encode("utf-8"))
                cultures_lines.append(
                    f"culture {cname}\nportrait_mapping {cname}\n{{\nvillage\n{{\n"
                    f"normal data/models_strat/residences/{cname}_village.CAS, s_{idx}\n}}\n}}\n"
                )
            (v_data / "descr_cultures.txt").write_text("\n".join(cultures_lines), encoding="utf-8")

            (v_data / "models_strat" / "symbol_c7.CAS").write_bytes(b"SYM_C7")
            (v_data / "ui" / "pips" / "pip_pos.tga").write_bytes(b"PIP_POS")
            (v_data / "ui" / "pips" / "pip_neg.tga").write_bytes(b"PIP_NEG")
            (v_data / "models_building" / "keep_c7.cas").write_bytes(b"KEEP_C7")

            (v_data / "descr_beliefs.txt").write_text(
                "custom_faith\ndata/ui/pips/pip_pos.tga\ndata/ui/pips/pip_neg.tga\nCF_POS\nCF_NEG\n",
                encoding="utf-8",
            )
            (v_data / "descr_sm_factions.txt").write_text(
                "faction custom_realm\nculture culture_7\nreligion custom_faith\n"
                "symbol models_strat/symbol_c7.CAS\nprimary_colour red 10, green 20, blue 30\n",
                encoding="utf-8",
            )
            (v_data / "descr_building_battle.txt").write_text(
                "keep_hall\n{\nstat_cat medium_stone\nlocalised_name keep_hall\n"
                "culture culture_7\n{\nitem data/models_building/keep_c7.cas\n}\n}\n",
                encoding="utf-8",
            )
            (v_data / "export_descr_buildings.txt").write_text(
                "building keep_hall\n{\nlevels keep_lvl1\n{\nkeep_lvl1 city\n{\ncapability\n{\n}\n}\n}\n}\n",
                encoding="utf-8",
            )

            ingest_mod(
                root / "mod_src",
                "custom_8_cultures",
                "m2tw",
                cfg,
                official_base=False,
                commit=True,
            )
            fdb.rebuild_db(cfg, include_catalog_units=False)

            conn = fdb.connect(cfg, readonly=True)
            try:
                counts = {
                    r["kind"]: r["cnt"]
                    for r in conn.execute(
                        "SELECT kind, COUNT(*) AS cnt FROM config_records GROUP BY kind"
                    ).fetchall()
                }
                self.assertEqual(counts.get("culture"), 8)
                self.assertEqual(counts.get("faction"), 1)
                self.assertEqual(counts.get("belief"), 1)
                self.assertEqual(counts.get("building_battle"), 1)

                non_sha256 = conn.execute(
                    "SELECT COUNT(*) FROM asset_relations WHERE LENGTH(parent_sha256) != 64 OR LENGTH(child_sha256) != 64"
                ).fetchone()[0]
                self.assertEqual(non_sha256, 0)

                rel_types = {
                    r["relation_type"]
                    for r in conn.execute("SELECT DISTINCT relation_type FROM asset_relations").fetchall()
                }
                self.assertIn("uses_culture", rel_types)
                self.assertIn("uses_belief", rel_types)
                self.assertIn("has_building_model", rel_types)
                self.assertIn("has_faction_symbol", rel_types)
                self.assertIn("has_belief_pip", rel_types)

                # Verify faction doc_json preserved culture and RGB colours
                fdoc = json.loads(
                    conn.execute(
                        "SELECT doc_json FROM config_records WHERE kind='faction' AND record_key='custom_realm'"
                    ).fetchone()["doc_json"]
                )
                self.assertEqual(fdoc["culture"], "culture_7")
                self.assertEqual(fdoc["primary_colour"], {"r": 10, "g": 20, "b": 30})
            finally:
                conn.close()

    def test_vanilla_vault_spot_check(self) -> None:
        vault = Path(r"D:\M2TW_Dev\m2ex-data-vault")
        db_file = vault / "db" / "factory.db"
        if not db_file.is_file():
            self.skipTest("D:\\M2TW_Dev\\m2ex-data-vault\\db\\factory.db not present")

        conn = sqlite3.connect(f"file:{db_file}?mode=ro", uri=True)
        try:
            rows = conn.execute(
                "SELECT LOWER(rel_path) AS rp, sha256 FROM files "
                "WHERE mod_id='vanilla@m2tw' AND LOWER(rel_path) IN ("
                "'data/descr_cultures.txt','data/descr_sm_factions.txt',"
                "'data/descr_beliefs.txt','data/descr_building_battle.txt')"
            ).fetchall()
        finally:
            conn.close()

        by_rp = {rp: sha for rp, sha in rows}
        self.assertEqual(len(by_rp), 4)

        def _read_blob(sha: str) -> str:
            p = object_path(vault / "objects", sha)
            if not p.is_file():
                p = p.with_suffix(".gz")
            raw = p.read_bytes()
            return (gzip.decompress(raw) if p.suffix == ".gz" else raw).decode("utf-8", errors="replace")

        cultures = parse_descr_cultures_text(_read_blob(by_rp["data/descr_cultures.txt"]))
        self.assertGreaterEqual(len(cultures), 5)
        self.assertIn("southern_european", cultures)
        self.assertIn("northern_european", cultures)

        factions = parse_descr_sm_factions_text(_read_blob(by_rp["data/descr_sm_factions.txt"]))
        self.assertIn("england", factions)
        self.assertEqual(factions["england"]["culture"], "northern_european")

        beliefs = parse_descr_beliefs_text(_read_blob(by_rp["data/descr_beliefs.txt"]))
        self.assertIn("christianity", beliefs)

        bb = parse_descr_building_battle_text(_read_blob(by_rp["data/descr_building_battle.txt"]))
        self.assertIn("abbey", bb)


if __name__ == "__main__":
    unittest.main()
