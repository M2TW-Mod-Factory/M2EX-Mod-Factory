"""Phase C tests for static `.cas` writer, OBJ-to-CAS+proxy splitter, and Building Checker/NavMesh API."""

from __future__ import annotations

import hashlib
import json
import pathlib
import struct
import tempfile
import unittest

from fastapi import FastAPI

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema
from m2tw_mesh.cas_mesh import parse_cas_static_bytes
from m2tw_mesh.cas_writer import convert_obj_to_cas_and_proxy, write_cas_static_bytes
from m2tw_mesh.navmesh_math import analyze_cas_navmesh
from shells.web import buildings_api
from tests.test_v24_building_editor import _RouterClient


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _put_blob(conn, cfg: FactoryConfig, data: bytes, *, vault: str = "media") -> str:
    sha = _sha256(data)
    conn.execute(
        "INSERT OR IGNORE INTO blobs(sha256, vault, size) VALUES (?, ?, ?)",
        (sha, vault, len(data)),
    )
    if vault == "media":
        dst = object_path(cfg.media_objects_dir, sha)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
    return sha


def _make_subdivided_grid_obj(nx: int = 12, nz: int = 12) -> str:
    """Generate a high-poly `.obj` with a flat walkable floor + vertical wall and UVs."""
    lines = ["o keep_tower", "usemtl stone_wall"]
    # Grid of (nx+1) x (nz+1) vertices at y=0
    for iz in range(nz + 1):
        for ix in range(nx + 1):
            x = -10.0 + (20.0 * ix / nx)
            z = -10.0 + (20.0 * iz / nz)
            u = ix / nx
            v = iz / nz
            lines.append(f"v {x:.4f} 0.0000 {z:.4f}")
            lines.append(f"vt {u:.4f} {v:.4f}")

    stride = nx + 1
    for iz in range(nz):
        for ix in range(nx):
            v0 = iz * stride + ix + 1
            v1 = v0 + 1
            v2 = v0 + stride + 1
            v3 = v0 + stride
            lines.append(f"f {v0}/{v0} {v3}/{v3} {v2}/{v2}")
            lines.append(f"f {v0}/{v0} {v2}/{v2} {v1}/{v1}")

    # Add a vertical wall along z=-10 from y=0 to y=6
    base = (nx + 1) * (nz + 1)
    for iy in range(4):
        y = 2.0 * iy
        for ix in range(nx + 1):
            x = -10.0 + (20.0 * ix / nx)
            lines.append(f"v {x:.4f} {y:.4f} -10.0000")
            lines.append(f"vt {ix / nx:.4f} {iy / 3.0:.4f}")
    for iy in range(3):
        for ix in range(nx):
            v0 = base + iy * stride + ix + 1
            v1 = v0 + 1
            v2 = v0 + stride + 1
            v3 = v0 + stride
            lines.append(f"f {v0}/{v0} {v1}/{v1} {v2}/{v2}")
            lines.append(f"f {v0}/{v0} {v2}/{v2} {v3}/{v3}")
    return "\n".join(lines)


def _build_synthetic_world_bytes(slots: list[dict]) -> bytes:
    """Build a minimal valid `.world` binary matching `parse_world_bytes`."""
    buf = bytearray()
    buf.extend(b"WorldFile\x00")
    buf.extend(struct.pack("<I", len(slots)))
    # Minimal text-like TechTreeSlot blocks recognized by settlement_world parser?
    # Check if settlement_world uses binary or text:
    return bytes(buf)


class TestV42CasWriterAndProxy(unittest.TestCase):
    def test_write_cas_static_bytes_roundtrip(self) -> None:
        nodes = [
            {
                "name": "keep_body",
                "positions": [
                    -2.0, 0.0, -2.0,
                    2.0, 0.0, -2.0,
                    2.0, 0.0, 2.0,
                    -2.0, 0.0, 2.0,
                ],
                "uvs": [0.0, 0.0, 1.0, 0.0, 1.0, 1.0, 0.0, 1.0],
                "indices": [0, 3, 2, 0, 2, 1],
                "material_index": 0,
            },
            {
                "name": "keep_roof",
                "positions": [
                    -2.0, 4.0, -2.0,
                    2.0, 4.0, -2.0,
                    0.0, 7.0, 0.0,
                ],
                "indices": [0, 1, 2],
                "material_index": 0,
            },
        ]
        raw = write_cas_static_bytes(nodes, ["textures\\castle_stone.tga"])
        parsed = parse_cas_static_bytes(raw)
        self.assertTrue(parsed["valid"])
        self.assertAlmostEqual(parsed["version"], 3.2, places=2)
        self.assertEqual(parsed["node_count"], 2)
        self.assertEqual(parsed["vertex_count"], 7)
        self.assertEqual(parsed["tri_count"], 3)
        self.assertTrue(parsed["has_uvs"])
        self.assertIn("textures/castle_stone.tga.dds", parsed["texture_refs"])
        self.assertIn("keep_body", parsed["groups"])
        self.assertIn("keep_roof", parsed["groups"])

    def test_write_cas_static_bytes_validation(self) -> None:
        with self.assertRaises(ValueError):
            write_cas_static_bytes([], [])
        with self.assertRaises(ValueError):
            write_cas_static_bytes([{"name": "bad", "positions": [0.0, 0.0, 0.0], "indices": [0, 1, 2]}])

    def test_convert_obj_to_cas_and_proxy_decimation_and_navmesh(self) -> None:
        obj_text = _make_subdivided_grid_obj(nx=12, nz=12)  # 12*12*2 + 3*12*2 = 360 tris
        res = convert_obj_to_cas_and_proxy(obj_text, max_tris=120)
        self.assertTrue(res["valid"])
        self.assertTrue(res["visual"]["decimated"])
        self.assertLessEqual(res["visual"]["tri_count"], 120)
        self.assertTrue(res["visual"]["has_uvs"])
        self.assertFalse(res["proxy"]["has_uvs"])
        self.assertLess(res["proxy"]["tri_count"], res["visual"]["tri_count"])

        vis_parsed = parse_cas_static_bytes(res["cas_bytes"])
        self.assertTrue(vis_parsed["valid"])
        self.assertTrue(vis_parsed["has_uvs"])
        self.assertIn("textures/stone_wall.tga.dds", vis_parsed["texture_refs"])

        proxy_parsed = parse_cas_static_bytes(res["proxy_cas_bytes"])
        self.assertTrue(proxy_parsed["valid"])
        self.assertFalse(proxy_parsed["has_uvs"])
        nav = analyze_cas_navmesh(proxy_parsed)
        self.assertTrue(nav["valid"])
        self.assertGreater(nav["counts"]["walkable"], 0)
        self.assertGreater(nav["counts"]["wall"], 0)
        self.assertGreaterEqual(nav["component_count"], 1)

    def test_convert_obj_preserves_low_poly_uvs(self) -> None:
        low_obj = "\n".join([
            "o simple_pad",
            "v 0 0 0",
            "v 4 0 0",
            "v 4 0 4",
            "v 0 0 4",
            "vt 0.1 0.2",
            "vt 0.9 0.2",
            "vt 0.9 0.8",
            "vt 0.1 0.8",
            "f 1/1 4/4 3/3 2/2",
        ])
        res = convert_obj_to_cas_and_proxy(low_obj, max_tris=3000)
        self.assertFalse(res["visual"]["decimated"])
        self.assertEqual(res["visual"]["tri_count"], 2)
        parsed = parse_cas_static_bytes(res["cas_bytes"])
        self.assertTrue(parsed["valid"])
        self.assertAlmostEqual(parsed["uvs"][0], 0.1, places=3)
        self.assertAlmostEqual(parsed["uvs"][1], 0.2, places=3)


class TestV42BuildingCheckerAndNavmeshAPI(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        self.cfg = FactoryConfig.default(dev_root=self.root)
        self.cfg_file = self.root / "factory.config.json"
        self.cfg_file.write_text(
            json.dumps({
                "paths": {
                    "factory_root": str(self.cfg.factory_root),
                    "data_vault": str(self.cfg.data_vault),
                    "media_vault": str(self.cfg.media_vault),
                    "inbox_dir": str(self.cfg.inbox_dir),
                    "projects_dir": str(self.cfg.projects_dir),
                }
            }),
            encoding="utf-8",
        )

        # Build a valid static .cas box using our new writer
        box_cas = write_cas_static_bytes(
            [
                {
                    "name": "barracks_box",
                    "positions": [
                        -3.0, 0.0, -3.0,
                        3.0, 0.0, -3.0,
                        3.0, 0.0, 3.0,
                        -3.0, 0.0, 3.0,
                        -3.0, 4.0, -3.0,
                        3.0, 4.0, -3.0,
                        3.0, 4.0, 3.0,
                        -3.0, 4.0, 3.0,
                    ],
                    "indices": [
                        4, 7, 6, 4, 6, 5,  # top (+Y)
                        0, 1, 2, 0, 2, 3,  # bottom (-Y)
                        0, 4, 5, 0, 5, 1,  # -Z wall
                        2, 6, 7, 2, 7, 3,  # +Z wall
                        1, 5, 6, 1, 6, 2,  # +X wall
                        3, 7, 4, 3, 4, 0,  # -X wall
                    ],
                }
            ],
            ["textures\\barracks.tga"],
        )

        # Build a synthetic .world text/script or binary? Let's check parse_world_bytes via a simple JSON/mock or real world
        world_text = (
            "TechTreeSlot\n"
            "{\n"
            "  Category church\n"
            "  Size 32x32\n"
            "  Position 0.0 0.0 0.0\n"
            "  Rotation 0.0 0.0 0.0\n"
            "}\n"
        ).encode("utf-8")

        conn = connect(config=self.cfg)
        try:
            init_schema(conn)
            conn.execute(
                "INSERT INTO mods(mod_id, engine, name, version, tier) VALUES (?, 'm2tw', ?, '1.0', 'base')",
                ("test_mod@1.0", "Test Mod"),
            )
            self.cas_sha = _put_blob(conn, self.cfg, box_cas, vault="media")
            self.world_sha = _put_blob(conn, self.cfg, world_text, vault="media")
            conn.execute(
                "INSERT OR IGNORE INTO files(mod_id, rel_path, sha256) VALUES (?, ?, ?)",
                ("test_mod@1.0", "data/models_building/barracks_box.cas", self.cas_sha),
            )
            conn.execute(
                "INSERT OR IGNORE INTO files(mod_id, rel_path, sha256) VALUES (?, ?, ?)",
                ("test_mod@1.0", "data/settlements/northern_european/test_city.world", self.world_sha),
            )
            conn.execute(
                "INSERT INTO config_records(record_sha256, engine, kind, record_key, doc_json) VALUES (?, 'm2tw', 'building_battle', ?, ?)",
                (
                    _sha256(b"church_bb"),
                    "abbey",
                    json.dumps({"cas_paths": ["data/models_building/barracks_box.cas"]}),
                ),
            )
            conn.commit()
        finally:
            conn.close()

        app = FastAPI()
        app.state.config_path = str(self.cfg_file)
        app.include_router(buildings_api.router)
        self.client = _RouterClient(app)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_navmesh_endpoint(self) -> None:
        r = self.client.get(f"/api/buildings/cas/{self.cas_sha}/navmesh")
        self.assertEqual(r.status_code, 200)
        d = r.json()
        self.assertTrue(d["valid"])
        self.assertEqual(d["triangle_count"], 12)
        self.assertEqual(d["counts"]["walkable"], 2)
        self.assertEqual(d["counts"]["wall"], 8)
        self.assertEqual(d["counts"]["ceiling"], 2)

    def test_cities_check_get_and_post(self) -> None:
        r = self.client.get("/api/buildings/cities/check", params={"world_sha": self.world_sha})
        self.assertEqual(r.status_code, 200)
        d = r.json()
        self.assertIn("ok", d)
        self.assertIn("total_tris", d)
        self.assertIn("overlaps", d)

        r_post = self.client.post(
            "/api/buildings/cities/check",
            json={
                "placements": [
                    {
                        "building_key": "a_keep",
                        "position": [0.0, 0.0, 0.0],
                        "slot_size": "20x20",
                        "bounds": {"min": [-5.0, 0.0, -5.0], "max": [5.0, 6.0, 5.0]},
                        "tri_count": 1200,
                    },
                    {
                        "building_key": "b_keep",
                        "position": [2.0, 0.0, 0.0],
                        "slot_size": "20x20",
                        "bounds": {"min": [-5.0, 0.0, -5.0], "max": [5.0, 6.0, 5.0]},
                        "tri_count": 6000,
                    },
                ],
                "max_tris_per_building": 5000,
                "max_total_tris": 7000,
            },
        )
        self.assertEqual(r_post.status_code, 200)
        dp = r_post.json()
        self.assertFalse(dp["ok"])
        self.assertEqual(len(dp["overlaps"]), 1)
        self.assertEqual(dp["overlaps"][0]["code"], "slot_overlap_collision")
        warn_codes = {w["code"] for w in dp["warnings"]}
        self.assertIn("poly_budget_exceeded", warn_codes)
        self.assertIn("city_poly_budget_exceeded", warn_codes)

    def test_buildings_html_includes_diagnostics_ui(self) -> None:
        r = self.client.get("/api/buildings/ui")
        self.assertEqual(r.status_code, 200)
        self.assertIn("/api/buildings/cities/check", r.text)
        self.assertIn("/navmesh", r.text)
        self.assertIn("cityCheckSummary", r.text)
        self.assertIn("casNavmeshSummary", r.text)
