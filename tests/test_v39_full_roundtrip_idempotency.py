"""Unit tests for v3.9 full campaign/text JSON <-> .txt roundtrip idempotency, short-hash sourcemap, and optimistic-locking metadata."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_core.i18n import encode_m2tw_utf16le
from m2tw_indexer import db as fdb
from m2tw_indexer.ingest import ingest_mod
from m2tw_modeldb.modeldb import parse_modeldb_text
from orchestrator.mod_exporter import compile_full_mod_spec, export_full_mod_spec


def _s(val: str) -> str:
    return f"{len(val)} {val}" if val else "0"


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


def _build_full_sample_mod(src: Path) -> None:
    data = src / "data"
    (data / "unit_models" / "_Units" / "Knights").mkdir(parents=True)
    (data / "unit_models" / "_Units" / "Knights" / "gothic_lod0.mesh").write_bytes(b"MESH_GOTHIC_V39")
    (data / "unit_models" / "_Units" / "Knights" / "gothic_hre.texture").write_bytes(b"TEX_HRE_V39")
    (data / "unit_models" / "_Units" / "Knights" / "gothic_norm.texture").write_bytes(b"TEX_NORM_V39")

    (data / "unit_models" / "battle_models.modeldb").write_text(
        "22 serialization::archive 3 0 0 1\n"
        + "\n".join(
            [
                _s("gothic_knights"),
                "1",
                "1",
                f"{_s('unit_models/_Units/Knights/gothic_lod0.mesh')} 121",
                "1",
                _s("hre"),
                _s("unit_models/_Units/Knights/gothic_hre.texture"),
                _s("unit_models/_Units/Knights/gothic_norm.texture"),
                _s(""),
                "0",
                "1",
                _s("None"),
                _s("fs_swordsman"),
                "0",
                "1",
                _s("fs_swordsman"),
                "0",
                "16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    (data / "export_descr_unit.txt").write_text(
        "type             Gothic Knights\n"
        "dictionary       Gothic_Knights\n"
        "category         cavalry\n"
        "class            heavy\n"
        "soldier          gothic_knights, 30, 0, 1\n"
        "mount            barded horse\n"
        "ownership        hre\n"
        "stat_pri         14, 8, no, 0, 0, melee, melee_blade, slashing, sword, 25, 1\n"
        "stat_pri_armour  9, 5, 4, metal\n"
        "stat_mental      11, impetuous, highly_trained\n"
        "stat_cost        2, 950, 250, 100, 75, 950\n"
        "stat_health      1, 0\n",
        encoding="utf-8",
    )

    (data / "export_descr_buildings.txt").write_text(
        "building stables\n"
        "{\n"
        "    levels knights_stables\n"
        "    {\n"
        "        knights_stables castle\n"
        "        {\n"
        "            capability\n"
        "            {\n"
        '                recruit_pool "Gothic Knights"  1   0.25   2  0  requires factions { hre, }\n'
        "            }\n"
        "            construction  4\n"
        "            cost  2400\n"
        "        }\n"
        "    }\n"
        "}\n",
        encoding="utf-8",
    )

    (data / "descr_mount.txt").write_text(
        "type            barded horse\n"
        "class           horse\n"
        "model           mount_barded_horse\n"
        "radius          1.8\n",
        encoding="utf-8",
    )

    camp_dir = data / "world" / "maps" / "campaign" / "imperial_campaign"
    camp_dir.mkdir(parents=True)

    (camp_dir / "descr_regions.txt").write_text(
        "Saxony_Province\n"
        "\tFrankfurt\n"
        "\thre\n"
        "\tGerman_Rebels\n"
        "\t120 80 40\n"
        "\tiron, coal\n"
        "\t5\n"
        "\t4\n"
        "\treligions { catholic 85 heretic 15 }\n",
        encoding="utf-8",
    )

    (data / "descr_sm_resources.txt").write_text(
        "mine\t\t\tdata/models_strat/mine.cas\n\n"
        "type\t\t\tiron\n"
        "trade_value\t\t25\n"
        "item\t\t\tdata/models_strat/resource_iron.cas\n"
        "icon\t\t\tdata/ui/resources/resource_iron.tga\n"
        "localised_name\tIron\n"
        "has_mine\n",
        encoding="utf-8",
    )

    (data / "descr_climates.txt").write_text(
        "climates\n"
        "{\n"
        "    temperate\n"
        "}\n\n"
        "climate temperate\n"
        "{\n"
        "    colour 100 180 90\n"
        "    heat 2\n"
        "    strategy summer dense data/models_strat/tree.cas 10\n"
        "    battle_vegetation\n"
        "    {\n"
        "        dense_forest 0.5\n"
        "    }\n"
        "    env_map data/env/temperate.dds\n"
        "}\n",
        encoding="utf-8",
    )

    (data / "descr_cultures.txt").write_text(
        "spy_icon\t\tdata/ui/agents/spy.tga\n\n"
        "culture\t\tnorthern_european\n"
        "portrait_mapping\tnorthern_european\n"
        "rebel_standard_index\t0\n"
        "{\n"
        "    town\n"
        "    {\n"
        "        normal\tdata/models_strat/town.cas, town_battle\n"
        "        card\tdata/ui/settlements/town.tga\n"
        "    }\n"
        "}\n"
        "fort\t\tdata/models_strat/fort.cas\n"
        "port_land\tdata/models_strat/port.cas\n"
        "spy\t\tdata/ui/spy_card.tga data/ui/spy_info.tga data/ui/spy_icon.tga 400\n",
        encoding="utf-8",
    )

    (data / "descr_sm_factions.txt").write_text(
        "faction\t\t\t\t\t\thre\n"
        "culture\t\t\t\t\t\tnorthern_european\n"
        "religion\t\t\t\t\tcatholic\n"
        "symbol\t\t\t\t\t\tdata/ui/flags/hre.tga\n"
        "primary_colour\t\t\t\tred 210, green 180, blue 30\n"
        "secondary_colour\t\t\tred 20, green 20, blue 20\n"
        "loading_logo\t\t\t\tdata/ui/loading/hre.tga\n"
        "standard_index\t\t\t\t3\n"
        "custom_battle_availability\tyes\n"
        "can_sap\t\t\t\t\t\tyes\n",
        encoding="utf-8",
    )

    (camp_dir / "descr_strat.txt").write_text(
        "campaign\t\timperial_campaign\n"
        "playable\n"
        "\thre\n"
        "end\n"
        "start_date\t1080 summer\n"
        "end_date\t1530 winter\n"
        "timescale\t2.0\n"
        "marian_reforms_disabled\n"
        "resource\tiron,\t110,\t145\n\n"
        "faction\thre, balanced smith\n"
        "ai_label\t\tcatholic\n"
        "denari\t\t10000\n"
        "denari_kings_purse\t2500\n"
        "settlement castle\n"
        "{\n"
        "\tlevel large_town\n"
        "\tregion Saxony_Province\n"
        "\tyear_founded 0\n"
        "\tpopulation 4500\n"
        "\tplan_set default_set\n"
        "\tfaction_creator hre\n"
        "\tbuilding\n"
        "\t{\n"
        "\t\ttype stables knights_stables\n"
        "\t}\n"
        "}\n"
        "character\tHeinrich, named character, male, leader, age 32, x 112, y 146\n"
        "traits GoodCommander 2, Chivalry 1\n"
        "ancillaries warhorse\n"
        "army\n"
        "unit\t\tGothic Knights\t\texp 1 armour 0 weapon_lvl 0\n\n"
        "core_attitudes\thre, 100 hre\n"
        "script\tdata/world/maps/campaign/imperial_campaign/campaign_script.txt\n",
        encoding="utf-8",
    )

    (data / "export_descr_character_traits.txt").write_text(
        "Trait GoodCommander\n"
        "    Characters family\n"
        "    AntiTraits BadCommander\n"
        "    NoGoingBackLevel 2\n"
        "    Level GoodCommander_1\n"
        "        Description GoodCommander_1_desc\n"
        "        EffectsDescription GoodCommander_1_eff\n"
        "        GainMessage GoodCommander_1_gain\n"
        "        Epithet GoodCommander_1_ep\n"
        "        Threshold 1\n"
        "        Effect Command 1\n\n"
        "Trigger GoodCommander_Win\n"
        "    WhenToTest PostBattle\n"
        "    Condition WonBattle\n"
        "              and IsGeneral\n"
        "    Affects GoodCommander 1 Chance 100\n",
        encoding="utf-8",
    )

    (data / "export_descr_ancillaries.txt").write_text(
        "Ancillary warhorse\n"
        "    Type mount\n"
        "    Transferable 1\n"
        "    Unique\n"
        "    Image warhorse.tga\n"
        "    ExcludeCultures eastern_european\n"
        "    Description warhorse_desc\n"
        "    EffectsDescription warhorse_eff\n"
        "    Effect Command 1\n\n"
        "Trigger warhorse_trig\n"
        "    WhenToTest PostBattle\n"
        "    Condition WonBattle\n"
        "    AcquireAncillary warhorse chance 25\n",
        encoding="utf-8",
    )

    text_dir = data / "text"
    text_dir.mkdir(parents=True)
    (text_dir / "export_units.txt").write_bytes(
        encode_m2tw_utf16le(
            "¬ M2TW strings\n"
            "{Gothic_Knights}Gothic Knights\n"
            "{Gothic_Knights_descr}Heavy imperial cavalry.\n"
            "{Gothic_Knights_descr_short}Heavy cavalry.\n"
        )
    )

    script_rel = data / "scripts" / "show_me" / "test_show_me.txt"
    script_rel.parent.mkdir(parents=True)
    script_rel.write_bytes(
        b"script\r\n"
        b"\tdeclare_counter abandon\r\n"
        b"\tmonitor_conditions I_CompareCounter abandon = 1\r\n"
        b"\t\twait 3\r\n"
        b"\t\tterminate_script\r\n"
        b"\tend_monitor\r\n"
        b"end_script\r\n"
    )


def _without_mod_id(spec: dict) -> dict:
    out = json.loads(json.dumps(spec))
    out.pop("mod_id", None)
    return out


class TestV39FullRoundtripIdempotency(unittest.TestCase):
    def test_double_roundtrip_idempotency_and_short_hash_sourcemap(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = _cfg(root)
            src = root / "vanilla_src"
            _build_full_sample_mod(src)

            ingest_mod(src, "vanilla", "m2tw", cfg, official_base=True, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)

            spec1 = json.loads(json.dumps(export_full_mod_spec(cfg, mod_id="vanilla@m2tw")))
            self.assertEqual(spec1["schema_version"], "m2ex.mod_spec.v2")
            self.assertEqual(spec1["revision"], 1)
            self.assertEqual(len(spec1["etag"]), 64)

            # 1) Compile without short-hash rewriting -> re-ingest -> re-export -> zero JSON diff
            out1 = root / "compiled_round1"
            rep1 = compile_full_mod_spec(cfg, spec1, out1, short_hash_media=False)
            self.assertEqual(rep1["schema_version"], "m2ex.mod_spec.v2")
            self.assertEqual(rep1["revision"], 1)

            # Verify UTF-16LE BOM + CRLF on export_units.txt
            raw_units_txt = (out1 / "data" / "text" / "export_units.txt").read_bytes()
            self.assertTrue(raw_units_txt.startswith(b"\xff\xfe"))
            self.assertIn(b"\r\x00\n\x00", raw_units_txt)

            ingest_mod(out1, "compiled1", "m2tw", cfg, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)
            spec2 = json.loads(json.dumps(export_full_mod_spec(cfg, mod_id="compiled1@m2tw")))

            self.assertEqual(_without_mod_id(spec1), _without_mod_id(spec2))
            self.assertEqual(spec1["etag"], spec2["etag"])

            # 2) Double roundtrip: compile spec2 -> re-ingest -> spec3 -> zero JSON diff
            out2 = root / "compiled_round2"
            compile_full_mod_spec(cfg, spec2, out2, short_hash_media=False)
            ingest_mod(out2, "compiled2", "m2tw", cfg, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)
            spec3 = json.loads(json.dumps(export_full_mod_spec(cfg, mod_id="compiled2@m2tw")))
            self.assertEqual(_without_mod_id(spec2), _without_mod_id(spec3))

            # 3) Short-hash media asset rewriting + build_sourcemap.json
            out_short = root / "compiled_short_hash"
            rep_short = compile_full_mod_spec(cfg, spec1, out_short, short_hash_media=True)
            self.assertGreaterEqual(rep_short["short_hashes_count"], 3)

            sourcemap_path = out_short / "build_sourcemap.json"
            self.assertTrue(sourcemap_path.is_file())
            sourcemap = json.loads(sourcemap_path.read_text(encoding="utf-8"))
            short_hashes = sourcemap["short_hashes"]

            mesh_keys = [k for k in short_hashes if k.startswith("m_") and k.endswith(".mesh")]
            tex_keys = [k for k in short_hashes if k.startswith("t_") and k.endswith(".texture")]
            self.assertEqual(len(mesh_keys), 1)
            self.assertEqual(len(tex_keys), 2)

            for skey, info in short_hashes.items():
                self.assertEqual(len(info["short_hash"]), 12)
                self.assertEqual(len(info["sha256"]), 64)
                self.assertTrue((out_short / info["compiled_path"]).is_file())
                self.assertIn("unit_models/_Units/Knights/", info["original_path"])

            # Verify battle_models.modeldb parses cleanly with recalculated Boost length prefixes
            re_mdb = parse_modeldb_text(
                (out_short / "data" / "unit_models" / "battle_models.modeldb").read_text(encoding="latin-1")
            )
            self.assertIn("gothic_knights", re_mdb)
            self.assertEqual(re_mdb["gothic_knights"]["meshes"], [f"unit_models/{mesh_keys[0]}"])

            # Verify logical keys remain human-readable
            edu_txt = (out_short / "data" / "export_descr_unit.txt").read_text(encoding="utf-8")
            self.assertIn("dictionary       Gothic_Knights", edu_txt)
            edb_txt = (out_short / "data" / "export_descr_buildings.txt").read_text(encoding="utf-8")
            self.assertIn("building stables", edb_txt)
            fac_txt = (out_short / "data" / "descr_sm_factions.txt").read_text(encoding="utf-8")
            self.assertIn("hre", fac_txt)

            # Verify double round-trip idempotency even with short_hash_media=True
            ingest_mod(out_short, "short1", "m2tw", cfg, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)
            spec_s1 = json.loads(json.dumps(export_full_mod_spec(cfg, mod_id="short1@m2tw")))

            out_short2 = root / "compiled_short_hash_2"
            compile_full_mod_spec(cfg, spec_s1, out_short2, short_hash_media=True)
            ingest_mod(out_short2, "short2", "m2tw", cfg, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)
            spec_s2 = json.loads(json.dumps(export_full_mod_spec(cfg, mod_id="short2@m2tw")))
            self.assertEqual(_without_mod_id(spec_s1), _without_mod_id(spec_s2))


if __name__ == "__main__":
    unittest.main()
