"""Tests for Tactical City 3D Scene builder, /api/buildings/city-scene, and buildings.html viewport."""

from __future__ import annotations

import hashlib
import json
import os
import struct
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema
from m2tw_studio.city_scene import build_city_scene
from shells.web.api import create_app

REPO_ROOT = Path(__file__).resolve().parents[2]
_BOOST_MAGIC = b"\x16\x00\x00\x00serialization::archive"


def _lp(s: str) -> bytes:
    b = s.encode("ascii")
    return struct.pack("<I", len(b)) + b


def _make_worldpkgdesc_bytes(name: str = "large_stone_city", culture: str = "northern_european") -> bytes:
    buf = bytearray()
    buf += _BOOST_MAGIC + bytes([4]) + b"\x00" * 10
    buf += _lp(name)
    buf += _lp("city")
    buf += b"\x00\x00"
    buf += _lp(f"data/settlements/{culture}/{name}.world")
    buf += b"\x00\x00"
    props = {"culture": culture, "size": "large", "type": "city"}
    buf += struct.pack("<I", len(props)) + b"\x00\x00"
    for k, v in props.items():
        buf += _lp(k) + _lp(v)
    return bytes(buf)


def _make_world_bytes(cas_ref: str, pos: tuple[float, float, float], rot_y: float = 0.0) -> bytes:
    import math

    cy, sy = math.cos(rot_y), math.sin(rot_y)
    # Row-major 4x4 affine matrix with Y rotation and translation
    mat = (
        cy, 0.0, sy, pos[0],
        0.0, 1.0, 0.0, pos[1],
        -sy, 0.0, cy, pos[2],
        0.0, 0.0, 0.0, 1.0,
    )
    buf = bytearray()
    buf += _BOOST_MAGIC + bytes([4])
    buf += _lp(cas_ref)
    buf += struct.pack("<16f", *mat)
    # Also embed a TechTreeSlot GameObject
    buf += _lp("TechTreeSlot")
    slot_props = {"GameObject": "slot_1", "Category": "church", "Size": "32x32"}
    buf += struct.pack("<I", len(slot_props))
    for k, v in slot_props.items():
        buf += _lp(k) + _lp(v)
    slot_mat = (
        1.0, 0.0, 0.0, 25.0,
        0.0, 1.0, 0.0, 0.0,
        0.0, 0.0, 1.0, -15.0,
        0.0, 0.0, 0.0, 1.0,
    )
    buf += struct.pack("<16f", *slot_mat)
    return bytes(buf)


_SAMPLE_BUILDING_BATTLE = """
church
{
    stat_cat church
    culture northern_european data/blockset/northern_european/church_01.cas
}
"""


class TestCitySceneViewport(unittest.TestCase):
    def test_build_city_scene_from_world_pkg_and_building_battle(self) -> None:
        world_bytes = _make_world_bytes("data/blockset/walls/stone_wall.cas", (10.0, 0.0, -5.0), rot_y=0.5)
        pkg_bytes = _make_worldpkgdesc_bytes("test_city", "northern_european")

        res = build_city_scene(
            world=world_bytes,
            worldpkgdesc=pkg_bytes,
            building_battle_text=_SAMPLE_BUILDING_BATTLE,
        )
        self.assertEqual(res["errors"], [])
        self.assertEqual(res["settlement"]["name"], "test_city")
        self.assertEqual(res["settlement"]["culture"], "northern_european")
        self.assertEqual(res["slot_count"], 1)
        self.assertEqual(res["scene_count"], 2)

        wall_item = res["scene"][0]
        self.assertEqual(wall_item["cas_rel_path"], "data/blockset/walls/stone_wall.cas")
        self.assertEqual(wall_item["pos"], [10.0, 0.0, -5.0])
        self.assertAlmostEqual(wall_item["rot_y"], 0.5, places=4)
        self.assertEqual(wall_item["scale"], 1.0)
        self.assertEqual(wall_item["role"], "wall")

        church_item = res["scene"][1]
        self.assertEqual(church_item["cas_rel_path"], "data/blockset/northern_european/church_01.cas")
        self.assertEqual(church_item["pos"], [25.0, 0.0, -15.0])
        self.assertEqual(church_item["role"], "church")

    def test_graceful_fallback_when_optional_files_absent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            # Missing world, worldpkgdesc, and building_battle paths should not raise
            res_empty = build_city_scene(
                world_path=tmp_path / "missing.world",
                worldpkgdesc_path=tmp_path / "missing.worldpkgdesc",
                building_battle_path=tmp_path / "missing_descr_building_battle.txt",
            )
            self.assertEqual(res_empty["scene"], [])
            self.assertGreaterEqual(len(res_empty["warnings"]), 3)

            # Fallback to descr_building_battle.txt grid placement when .world is absent
            res_bb_only = build_city_scene(building_battle_text=_SAMPLE_BUILDING_BATTLE, culture="northern_european")
            self.assertEqual(res_bb_only["scene_count"], 1)
            self.assertEqual(res_bb_only["scene"][0]["cas_rel_path"], "data/blockset/northern_european/church_01.cas")
            self.assertEqual(res_bb_only["scene"][0]["pos"], [0.0, 0.0, 0.0])

    def test_api_city_scene_endpoint_and_db_sha_resolution(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg_file = tmp_path / "factory.json"
            cfg_file.write_text(
                json.dumps({
                    "data_vault": str(tmp_path / "data_vault"),
                    "media_vault": str(tmp_path / "media_vault"),
                    "inbox_dir": str(tmp_path / "inbox"),
                    "projects_dir": str(tmp_path / "projects"),
                }),
                encoding="utf-8",
            )
            cfg = FactoryConfig.load(cfg_file)
            conn = connect(config=cfg)
            init_schema(conn)

            world_bytes = _make_world_bytes("data/blockset/gates/main_gate.cas", (4.0, 1.0, 8.0), rot_y=0.0)
            cas_bytes = b"CAS_STUB"
            world_sha = hashlib.sha256(world_bytes).hexdigest()
            cas_sha = hashlib.sha256(cas_bytes).hexdigest()
            world_p = object_path(cfg.media_objects_dir, world_sha)
            world_p.parent.mkdir(parents=True, exist_ok=True)
            world_p.write_bytes(world_bytes)
            cas_p = object_path(cfg.media_objects_dir, cas_sha)
            cas_p.parent.mkdir(parents=True, exist_ok=True)
            cas_p.write_bytes(cas_bytes)

            try:
                conn.execute("INSERT INTO mods(mod_id, engine, name) VALUES ('m1', 'm2tw', 'M1')")
                conn.execute("INSERT INTO blobs(sha256, vault, size) VALUES (?, 'media', ?)", (world_sha, len(world_bytes)))
                conn.execute("INSERT INTO blobs(sha256, vault, size) VALUES (?, 'media', ?)", (cas_sha, len(cas_bytes)))
                conn.execute(
                    "INSERT INTO files(mod_id, rel_path, sha256) VALUES ('m1', ?, ?)",
                    ("data/settlements/northern_european/test.world", world_sha),
                )
                conn.execute(
                    "INSERT INTO files(mod_id, rel_path, sha256) VALUES ('m1', ?, ?)",
                    ("data/blockset/gates/main_gate.cas", cas_sha),
                )
                conn.commit()
            finally:
                conn.close()

            with patch.dict(os.environ, {"M2EX_CONFIG": str(cfg_file)}):
                app = create_app()
                with TestClient(app) as client:
                    r = client.get(f"/api/buildings/city-scene?world_sha={world_sha}")
                    self.assertEqual(r.status_code, 200)
                    body = r.json()
                    self.assertEqual(body["settlement"]["culture"], "northern_european")
                    self.assertEqual(body["scene_count"], 1)
                    self.assertEqual(body["scene"][0]["sha256"], cas_sha)
                    self.assertEqual(body["scene"][0]["role"], "gate")

                    # Empty query fallback should still return 200 cleanly
                    r_empty = client.get("/api/buildings/city-scene")
                    self.assertEqual(r_empty.status_code, 200)
                    self.assertEqual(r_empty.json()["scene"], [])

    def test_buildings_html_wired_for_city_scene_viewport(self) -> None:
        html = (REPO_ROOT / "shells" / "web" / "static" / "buildings.html").read_text(encoding="utf-8")
        self.assertIn("/api/buildings/city-scene", html)
        self.assertIn("loadCityScene", html)
        self.assertIn("sceneItems", html)


if __name__ == "__main__":
    unittest.main()
