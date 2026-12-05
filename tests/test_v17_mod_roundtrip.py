"""Unit tests for v1.7 declarative JSON mod spec export & roundtrip compilation."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.parsers.edb import parse_edb_text
from m2tw_indexer.parsers.edu import parse_edu_text
from m2tw_modeldb.modeldb import parse_modeldb_text
from orchestrator.mod_exporter import compile_mod_from_spec_json, export_vanilla_spec_json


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


class TestV17ModRoundtrip(unittest.TestCase):
    def test_export_and_compile_roundtrip_from_vault(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = _cfg(root)

            src = root / "vanilla_src"
            data = src / "data"
            (data / "unit_models" / "_Units" / "Knights").mkdir(parents=True)
            (data / "unit_models" / "_Units" / "Knights" / "gothic_lod0.mesh").write_bytes(b"MESH_GOTHIC")
            (data / "unit_models" / "_Units" / "Knights" / "gothic_hre.texture").write_bytes(b"TEX_HRE")
            (data / "unit_models" / "_Units" / "Knights" / "gothic_norm.texture").write_bytes(b"TEX_NORM")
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

            script_rel = data / "scripts" / "show_me" / "test_show_me.txt"
            script_rel.parent.mkdir(parents=True)
            orig_script = (
                "script\r\n"
                "\tdeclare_counter abandon\r\n"
                "\tmonitor_conditions I_CompareCounter abandon = 1\r\n"
                "\t\twait 3\r\n"
                "\t\tterminate_script\r\n"
                "\tend_monitor\r\n"
                "end_script\r\n"
            )
            script_rel.write_bytes(orig_script.encode("utf-8"))

            ingest_mod(src, "vanilla", "m2tw", cfg, official_base=True, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)

            spec = export_vanilla_spec_json(cfg, mod_id="vanilla@m2tw")
            # Must be cleanly JSON-roundtrippable
            spec = json.loads(json.dumps(spec))

            self.assertEqual(spec["schema_version"], "m2ex.mod_spec.v1")
            self.assertEqual(len(spec["edu"]["units"]), 1)
            self.assertIn("stables", spec["edb"]["buildings"])
            self.assertEqual(len(spec["edb"]["recruitment_links"]), 1)
            self.assertIn("gothic_knights", spec["modeldb"]["models"])
            self.assertIn("barded horse", spec["mount"]["mounts"])
            self.assertEqual(len(spec["scripts"]), 1)
            self.assertIn("{{wait_1}}", spec["scripts"][0]["template"])

            # Compile unmodified spec and verify roundtrip
            out_dir = root / "compiled_mod"
            rep = compile_mod_from_spec_json(cfg, spec, out_dir)
            self.assertEqual(rep["edu_units"], 1)
            self.assertEqual(rep["edb_buildings"], 1)
            self.assertEqual(rep["modeldb_models"], 1)
            self.assertEqual(rep["scripts_compiled"], 1)

            re_edu = parse_edu_text((out_dir / "data" / "export_descr_unit.txt").read_text(encoding="utf-8"))
            self.assertEqual(len(re_edu), 1)
            self.assertEqual(re_edu[0]["type"], "Gothic Knights")
            self.assertEqual(re_edu[0]["mount"], "barded horse")

            re_edb = parse_edb_text((out_dir / "data" / "export_descr_buildings.txt").read_text(encoding="utf-8"))
            self.assertIn("stables", re_edb)
            pools = re_edb["stables"]["levels"]["knights_stables"]["recruit_pools"]
            self.assertEqual(len(pools), 1)
            self.assertEqual(pools[0]["unit"], "Gothic Knights")

            re_mdb = parse_modeldb_text(
                (out_dir / "data" / "unit_models" / "battle_models.modeldb").read_text(encoding="latin-1")
            )
            self.assertIn("gothic_knights", re_mdb)
            self.assertEqual(
                re_mdb["gothic_knights"]["meshes"],
                ["unit_models/_Units/Knights/gothic_lod0.mesh"],
            )

            compiled_script = (out_dir / "data" / "scripts" / "show_me" / "test_show_me.txt").read_bytes().decode("utf-8")
            self.assertEqual(compiled_script, orig_script)

            # Override a script parameter in spec and verify compiled output reflects it
            spec["scripts"][0]["params"]["wait_1"] = "10"
            out_dir2 = root / "compiled_mod_override"
            compile_mod_from_spec_json(cfg, spec, out_dir2)
            overridden = (out_dir2 / "data" / "scripts" / "show_me" / "test_show_me.txt").read_text(encoding="utf-8")
            self.assertIn("wait 10", overridden)


if __name__ == "__main__":
    unittest.main()
