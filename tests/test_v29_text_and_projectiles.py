"""Unit tests for v2.9 UTF-16LE localization text parsers and projectile/siege engine parsers."""

from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.i18n import encode_m2tw_utf16le
from m2tw_indexer.parsers.projectiles import (
    parse_descr_engines_file,
    parse_descr_engines_text,
    parse_descr_mounted_engines_file,
    parse_descr_mounted_engines_text,
    parse_descr_projectile_file,
    parse_descr_projectile_text,
)
from m2tw_indexer.parsers.units_text import (
    group_unit_texts,
    parse_export_units_file,
    parse_export_units_text,
    parse_export_vnvs_file,
    parse_export_vnvs_text,
    parse_names_file,
    parse_names_text,
    serialize_m2tw_kv_text,
)

_FACTORY_DB = Path("D:/M2TW_Dev/m2ex-data-vault/db/factory.db")
_VAULT_OBJECTS = Path("D:/M2TW_Dev/m2ex-data-vault/objects")


def _load_vanilla_blob(rel_path: str) -> bytes | None:
    if not _FACTORY_DB.is_file():
        return None
    conn = sqlite3.connect(f"file:{_FACTORY_DB}?mode=ro", uri=True)
    try:
        row = conn.execute(
            "SELECT sha256 FROM files WHERE mod_id = 'vanilla@m2tw' AND rel_path = ?",
            (rel_path,),
        ).fetchone()
        if not row:
            return None
        sha = row[0]
        blob_path = _VAULT_OBJECTS / sha[:2] / sha
        return blob_path.read_bytes() if blob_path.is_file() else None
    finally:
        conn.close()


class TestV29TextParsers(unittest.TestCase):
    def test_utf16le_export_units_roundtrip_and_grouping(self) -> None:
        raw_entries = {
            "Gothic_Knights": "Gothic Knights",
            "Gothic_Knights_descr": "Heavily armoured knights\\n\\nElite shock cavalry.",
            "Gothic_Knights_descr_short": "Elite heavy shock cavalry.",
            "Peasant_Archers": "Peasant Archers",
        }
        payload = serialize_m2tw_kv_text(raw_entries)
        self.assertTrue(payload.startswith(b"\xff\xfe"))

        parsed = parse_export_units_text(payload)
        self.assertEqual(parsed, raw_entries)

        grouped = group_unit_texts(parsed)
        self.assertEqual(grouped["Gothic_Knights"]["name"], "Gothic Knights")
        self.assertIn("Elite shock cavalry.", grouped["Gothic_Knights"]["descr"])
        self.assertEqual(grouped["Gothic_Knights"]["descr_short"], "Elite heavy shock cavalry.")
        self.assertEqual(grouped["Peasant_Archers"], {"name": "Peasant Archers"})

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "export_units.txt"
            p.write_bytes(payload)
            self.assertEqual(parse_export_units_file(p), raw_entries)

    def test_names_and_vnvs_utf16le(self) -> None:
        names_raw = encode_m2tw_utf16le("¬ Character names\n{Aaron}Aaron\n{Albrecht}Albrecht\n")
        vnvs_raw = encode_m2tw_utf16le(
            "¬ Traits and ancillaries\n{Brave}Brave\n{Brave_desc}Fearless in battle.\n"
        )
        self.assertEqual(parse_names_text(names_raw), {"Aaron": "Aaron", "Albrecht": "Albrecht"})
        self.assertEqual(
            parse_export_vnvs_text(vnvs_raw),
            {"Brave": "Brave", "Brave_desc": "Fearless in battle."},
        )

        with tempfile.TemporaryDirectory() as tmp:
            np = Path(tmp) / "names.txt"
            vp = Path(tmp) / "export_vnvs.txt"
            np.write_bytes(names_raw)
            vp.write_bytes(vnvs_raw)
            self.assertEqual(parse_names_file(np)["Albrecht"], "Albrecht")
            self.assertEqual(parse_export_vnvs_file(vp)["Brave_desc"], "Fearless in battle.")

    def test_vanilla_text_blobs_readonly(self) -> None:
        units_blob = _load_vanilla_blob("data/text/english/export_units.txt")
        names_blob = _load_vanilla_blob("data/text/english/names.txt")
        vnvs_blob = _load_vanilla_blob("data/text/english/export_vnvs.txt")
        if units_blob is None or names_blob is None or vnvs_blob is None:
            self.skipTest("vanilla@m2tw text blobs not available in local vault")

        units = parse_export_units_text(units_blob)
        self.assertGreater(len(units), 1000)
        grouped = group_unit_texts(units)
        self.assertIn("AS_Ballista", grouped)
        self.assertEqual(grouped["AS_Ballista"]["name"], "Ballista")
        self.assertTrue(grouped["AS_Ballista"]["descr"])
        self.assertTrue(grouped["AS_Ballista"]["descr_short"])

        names = parse_names_text(names_blob)
        self.assertGreater(len(names), 5000)
        self.assertEqual(names["Aaron"], "Aaron")

        vnvs = parse_export_vnvs_text(vnvs_blob)
        self.assertGreater(len(vnvs), 3000)
        self.assertEqual(vnvs["A_Bishop"], "A Bishop")


class TestV29ProjectileAndEngineParsers(unittest.TestCase):
    def test_synthetic_descr_projectile(self) -> None:
        sample = """
        ; global delays
        delay standard 0.0
        delay flaming 15.0

        projectile test_bolt
        effect bolts_set
        damage 12
        damage_to_troops 8
        radius 0.15
        mass 0.08
        affected_by_rain
        effect_only
        min_angle -45
        max_angle 60
        velocity 25 55
        display aimed spin
        model data/models_missile/bolt.cas, 50.0
        triangle
            texture data\\textures\\arrow_test.tga
            tail 0.3
            length 2.5
            head_tex 1 0.125
        end

        projectile test_bolt_fiery
        flaming test_bolt
        fiery
        damage 15
        """
        parsed = parse_descr_projectile_text(sample)
        self.assertEqual(parsed["delays"], {"standard": 0.0, "flaming": 15.0})
        self.assertEqual(parsed["order"], ["test_bolt", "test_bolt_fiery"])

        bolt = parsed["projectiles"]["test_bolt"]
        self.assertEqual(bolt["damage"], 12)
        self.assertEqual(bolt["damage_to_troops"], 8)
        self.assertEqual(bolt["velocity"], [25.0, 55.0])
        self.assertEqual(bolt["display"], ["aimed", "spin"])
        self.assertIn("affected_by_rain", bolt["flags"])
        self.assertIn("effect_only", bolt["flags"])
        self.assertEqual(bolt["models"][0]["path"], "data/models_missile/bolt.cas")
        self.assertEqual(bolt["models"][0]["lod_distance"], 50.0)
        self.assertEqual(bolt["triangle"]["texture"], "data/textures/arrow_test.tga")
        self.assertEqual(bolt["triangle"]["tail"], 0.3)
        self.assertEqual(bolt["triangle"]["head_tex"], [1.0, 0.125])

        fiery = parsed["projectiles"]["test_bolt_fiery"]
        self.assertEqual(fiery["flaming_base"], "test_bolt")
        self.assertIn("fiery", fiery["flags"])

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "descr_projectile.txt"
            p.write_text(sample, encoding="utf-8")
            self.assertEqual(parse_descr_projectile_file(p)["order"], ["test_bolt", "test_bolt_fiery"])

    def test_synthetic_descr_engines_and_mounted_engines(self) -> None:
        engines_sample = """
        type tower
        culture all
        class tower
        variant small
        pathfinding_data siege_engines\\siege_tower_small.modelTraversableNetwork
        surface_occupants 20
        engine_model_group normal, dying
        engine_skeleton siege_tower
        engine_collision siege_engines\\collision_models\\tower.CAS
        engine_mesh siege_engines\\tower.mesh, 40.0
        engine_mesh siege_engines\\lods\\tower_low.mesh, max
        engine_push_point dummy 0.0 -2.0
        engine_station dummy 1.0 -2.0
        missile_pos 0.0 1.0 1.2
        crew_animations
            crank Left_Stoke, crew_left
            fire Left_Stoke, crew_left_cover, crew_left
        end

        type tower
        culture all
        class tower
        variant large
        engine_radius 5.0
        """
        eng_parsed = parse_descr_engines_text(engines_sample)
        self.assertEqual(eng_parsed["order"], ["tower:small", "tower:large"])
        small = eng_parsed["engines"]["tower:small"]
        self.assertEqual(small["variant"], "small")
        self.assertEqual(small["props"]["surface_occupants"], 20)
        self.assertEqual(small["props"]["missile_pos"], [0.0, 1.0, 1.2])
        self.assertEqual(len(small["model_groups"]["normal"]["meshes"]), 2)
        self.assertEqual(len(small["model_groups"]["dying"]["meshes"]), 2)
        self.assertEqual(len(small["crew_animations"]), 2)
        self.assertEqual(small["crew_animations"][0]["action"], "crank")

        mounted_sample = """
        type elephant_serpentine
        culture all
        class serpentine
        reference_points siege_engines/Elephant_cannon_lod0.modelReferencePoints
        missile_pos 0.0 1.0 0.0
        crew_animations
            crank Cannon_Crew, elephant_crew_reload
            fire Cannon_Crew, elephant_crew_fire
        end
        shot_pfx_front cannon_shot_elephant_serpentine_set
        """
        mounted_parsed = parse_descr_mounted_engines_text(mounted_sample)
        self.assertIn("elephant_serpentine", mounted_parsed["engines"])
        self.assertEqual(
            mounted_parsed["engines"]["elephant_serpentine"]["props"]["shot_pfx_front"],
            "cannon_shot_elephant_serpentine_set",
        )

        with tempfile.TemporaryDirectory() as tmp:
            ep = Path(tmp) / "descr_engines.txt"
            mp = Path(tmp) / "descr_mounted_engines.txt"
            ep.write_text(engines_sample, encoding="utf-8")
            mp.write_text(mounted_sample, encoding="utf-8")
            self.assertEqual(len(parse_descr_engines_file(ep)["records"]), 2)
            self.assertEqual(len(parse_descr_mounted_engines_file(mp)["records"]), 1)

    def test_vanilla_projectile_and_engine_blobs_readonly(self) -> None:
        proj_blob = _load_vanilla_blob("data/descr_projectile.txt")
        eng_blob = _load_vanilla_blob("data/descr_engines.txt")
        mounted_blob = _load_vanilla_blob("data/descr_mounted_engines.txt")
        if proj_blob is None or eng_blob is None or mounted_blob is None:
            self.skipTest("vanilla@m2tw projectile/engine blobs not available in local vault")

        proj = parse_descr_projectile_text(proj_blob.decode("utf-8", errors="replace"))
        self.assertIn("standard", proj["delays"])
        self.assertIn("flaming", proj["delays"])
        self.assertIn("gunpowder", proj["delays"])
        self.assertIn("arrow", proj["projectiles"])
        self.assertIn("arrow_fiery", proj["projectiles"])
        self.assertEqual(proj["projectiles"]["arrow_fiery"]["flaming_base"], "arrow")
        self.assertIn("triangle", proj["projectiles"]["elephant_rocket"])

        eng = parse_descr_engines_text(eng_blob.decode("utf-8", errors="replace"))
        self.assertIn("huge_bombard", eng["engines"])
        self.assertIn("rocket_launcher", eng["engines"])
        self.assertIn("siege_tower:small", eng["engines"])
        self.assertIn("middle_tower:medium", eng["engines"])
        self.assertIn("heliopolis:large", eng["engines"])
        self.assertIn("town_ladder:small", eng["engines"])
        self.assertGreater(len(eng["engines"]["huge_bombard"]["crew_animations"]), 0)

        mounted = parse_descr_mounted_engines_text(mounted_blob.decode("utf-8", errors="replace"))
        self.assertIn("elephant_serpentine", mounted["engines"])
        self.assertIn("elephant_rocket_launcher", mounted["engines"])


if __name__ == "__main__":
    unittest.main()
