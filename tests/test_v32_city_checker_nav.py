"""Tests for Mathematical NavMesh Analyzer and Building Slot Boundary Checker."""

from __future__ import annotations

import struct
import unittest

from m2tw_mesh.cas_mesh import parse_cas_static_bytes
from m2tw_mesh.navmesh_math import analyze_cas_navmesh, analyze_navmesh
from m2tw_studio.building_checker import (
    check_building_slot_placement,
    check_city_placements,
    compute_cas_bounds,
    parse_slot_footprint,
)


def _lp(text: str) -> bytes:
    raw = text.encode("ascii")
    return struct.pack("<I", len(raw)) + raw


def _build_box_cas(
    *,
    name: str = "box_building",
    min_pt: tuple[float, float, float] = (-5.0, 0.0, -4.0),
    max_pt: tuple[float, float, float] = (5.0, 8.0, 4.0),
) -> bytes:
    """Build a valid synthetic v3.20 `.cas` file for an axis-aligned box."""
    x0, y0, z0 = min_pt
    x1, y1, z1 = max_pt
    # 8 vertices, 12 triangles
    verts = [
        (x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1),
        (x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1),
    ]
    cx, cy, cz = (x0 + x1) * 0.5, (y0 + y1) * 0.5, (z0 + z1) * 0.5
    norms = []
    for vx, vy, vz in verts:
        dx, dy, dz = vx - cx, vy - cy, vz - cz
        mag = (dx * dx + dy * dy + dz * dz) ** 0.5 or 1.0
        norms.append((dx / mag, dy / mag, dz / mag))
    tris = [
        (4, 7, 6), (4, 6, 5),  # top (+Y)
        (0, 1, 2), (0, 2, 3),  # bottom (-Y)
        (0, 4, 5), (0, 5, 1),  # -Z wall
        (2, 6, 7), (2, 7, 3),  # +Z wall
        (1, 5, 6), (1, 6, 2),  # +X wall
        (3, 7, 4), (3, 4, 0),  # -X wall
    ]

    buf = bytearray()
    buf.extend(struct.pack("<f", 3.20))
    buf.extend(b"\x00" * (0x1D0 - len(buf)))
    buf.extend(_lp("Scene Root\x00"))
    buf.extend(b"\x00" * 41)
    buf.extend(struct.pack("<II", 1, 1))
    buf.extend(_lp(f"{name}\x00"))
    buf.extend(b"\x00" * 5)
    buf.extend(_lp("mesh\x00"))
    buf.extend(b"\x00" * 4)
    buf.extend(struct.pack("<7f", 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0))
    buf.extend(struct.pack("<HHBB", len(verts), len(tris), 0, 0))
    for vx, vy, vz in verts:
        buf.extend(struct.pack("<3f", vx, vy, vz))
    for nx, ny, nz in norms:
        buf.extend(struct.pack("<3f", nx, ny, nz))
    for i0, i1, i2 in tris:
        buf.extend(struct.pack("<3H", i0, i1, i2))
    buf.extend(struct.pack("<i", 0))
    buf.extend(_lp("textures\\stone_wall.tga\x00"))
    return bytes(buf)


class TestV32NavMeshMath(unittest.TestCase):
    def test_ramps_stairs_walls_and_ceilings(self) -> None:
        # Flat landing (2 tris) + ~26.6 deg ramp (2 tris) + vertical wall (2 tris)
        # + steep 70 deg slope (1 tri) + downward ceiling (1 tri)
        positions = [
            # Flat landing y=0, x in [0, 2], z in [0, 2]
            0.0, 0.0, 0.0,  # 0
            2.0, 0.0, 0.0,  # 1
            2.0, 0.0, 2.0,  # 2
            0.0, 0.0, 2.0,  # 3
            # Ramp rising from x=2,y=0 to x=4,y=1 (slope = atan(0.5) = 26.56 deg <= 45)
            4.0, 1.0, 0.0,  # 4
            4.0, 1.0, 2.0,  # 5
            # Vertical wall at x=4, y from 1 to 4
            4.0, 4.0, 0.0,  # 6
            4.0, 4.0, 2.0,  # 7
            # Steep slope (~71.5 deg, dy=3 over dx=1 -> ny ~ 0.316 < cos(45))
            10.0, 0.0, 0.0,  # 8
            11.0, 3.0, 0.0,  # 9
            10.0, 0.0, 2.0,  # 10
            # Ceiling at y=5 above x in [20, 22] (normal pointing -Y)
            20.0, 5.0, 0.0,  # 11
            22.0, 5.0, 0.0,  # 12
            22.0, 5.0, 2.0,  # 13
        ]
        indices = [
            0, 3, 2,  # 0: flat walkable (+Y)
            0, 2, 1,  # 1: flat walkable (+Y)
            1, 2, 5,  # 2: ramp walkable (+Y)
            1, 5, 4,  # 3: ramp walkable (+Y)
            4, 5, 7,  # 4: vertical wall (-X normal)
            4, 7, 6,  # 5: vertical wall (-X normal)
            8, 10, 9,  # 6: steep slope (ny ~ 0.316)
            11, 12, 13,  # 7: ceiling (ny = -1.0)
        ]

        res = analyze_navmesh(positions, indices=indices, max_slope_deg=45.0, min_clearance_m=1.8)
        self.assertTrue(res["valid"])
        self.assertEqual(res["counts"]["walkable"], 4)
        self.assertEqual(res["counts"]["navigable"], 4)
        self.assertEqual(res["counts"]["wall"], 2)
        self.assertEqual(res["counts"]["steep_slope"], 1)
        self.assertEqual(res["counts"]["ceiling"], 1)
        self.assertEqual(res["wall_indices"], [4, 5])
        self.assertEqual(res["steep_slope_indices"], [6])
        self.assertEqual(res["ceiling_indices"], [7])
        # All 4 walkable triangles (landing + ramp) form 1 connected component
        self.assertEqual(res["component_count"], 1)
        self.assertEqual(res["components"][0], [0, 1, 2, 3])
        self.assertIn(2, res["adjacency"][1])
        self.assertIn(1, res["adjacency"][2])

    def test_headroom_blocking_splits_navmesh(self) -> None:
        # Three adjacent floor quads along X: [0..2], [2..4], [4..6] at y=0
        # Place a low ceiling at y=1.2 (< 1.8m) over the middle quad [2..4]
        # and a high ceiling at y=2.5 (>= 1.8m) over the right quad [4..6].
        positions = [
            0.0, 0.0, 0.0,  # 0
            2.0, 0.0, 0.0,  # 1
            4.0, 0.0, 0.0,  # 2
            6.0, 0.0, 0.0,  # 3
            0.0, 0.0, 2.0,  # 4
            2.0, 0.0, 2.0,  # 5
            4.0, 0.0, 2.0,  # 6
            6.0, 0.0, 2.0,  # 7
            # Low overhang at y=1.2 over [2..4]
            2.0, 1.2, 0.0,  # 8
            4.0, 1.2, 0.0,  # 9
            4.0, 1.2, 2.0,  # 10
            2.0, 1.2, 2.0,  # 11
            # High overhang at y=2.5 over [4..6]
            4.0, 2.5, 0.0,  # 12
            6.0, 2.5, 0.0,  # 13
            6.0, 2.5, 2.0,  # 14
            4.0, 2.5, 2.0,  # 15
        ]
        indices = [
            0, 4, 5, 0, 5, 1,  # 0, 1: left floor (clear)
            1, 5, 6, 1, 6, 2,  # 2, 3: middle floor (blocked at 1.2m)
            2, 6, 7, 2, 7, 3,  # 4, 5: right floor (clear at 2.5m)
            8, 9, 10, 8, 10, 11,  # 6, 7: low ceiling
            12, 13, 14, 12, 14, 15,  # 8, 9: high ceiling
        ]

        res = analyze_navmesh(positions, indices=indices, min_clearance_m=1.8)
        self.assertEqual(res["counts"]["walkable"], 6)
        self.assertEqual(res["counts"]["headroom_blocked"], 2)
        self.assertEqual(res["counts"]["navigable"], 4)
        self.assertEqual(res["counts"]["ceiling"], 4)
        blocked_ids = {b["tri_index"] for b in res["headroom_blocked"]}
        self.assertEqual(blocked_ids, {2, 3})
        for b in res["headroom_blocked"]:
            self.assertAlmostEqual(b["clearance_m"], 1.2, places=3)
        # Left [0,1] and Right [4,5] are now disconnected into 2 components!
        self.assertEqual(res["component_count"], 2)

    def test_analyze_cas_navmesh_integration(self) -> None:
        cas_bytes = _build_box_cas(min_pt=(-2.0, 0.0, -2.0), max_pt=(2.0, 3.0, 2.0))
        parsed = parse_cas_static_bytes(cas_bytes)
        self.assertTrue(parsed["valid"])
        res = analyze_cas_navmesh(parsed)
        self.assertTrue(res["valid"])
        self.assertEqual(res["triangle_count"], 12)
        self.assertEqual(res["counts"]["walkable"], 2)   # top face
        self.assertEqual(res["counts"]["ceiling"], 2)    # bottom face
        self.assertEqual(res["counts"]["wall"], 8)       # 4 side walls


class TestV32BuildingChecker(unittest.TestCase):
    def test_compute_cas_bounds_and_slot_footprint_parsing(self) -> None:
        cas_bytes = _build_box_cas(min_pt=(-10.0, 0.0, -5.0), max_pt=(10.0, 12.0, 5.0))
        bounds = compute_cas_bounds(cas_bytes)
        self.assertTrue(bounds["valid"])
        self.assertEqual(bounds["min"], [-10.0, 0.0, -5.0])
        self.assertEqual(bounds["max"], [10.0, 12.0, 5.0])
        self.assertEqual(bounds["footprint_xz"], [20.0, 10.0])
        self.assertEqual(bounds["tri_count"], 12)
        self.assertEqual(parse_slot_footprint("64x32"), (64.0, 32.0))
        self.assertEqual(parse_slot_footprint([16, 24]), (16.0, 24.0))

    def test_slot_bounds_overflow(self) -> None:
        cas_bytes = _build_box_cas(min_pt=(-20.0, 0.0, -10.0), max_pt=(20.0, 8.0, 10.0))  # 40x20
        ok_res = check_building_slot_placement(cas_bytes, {"size": "64x32", "position": [0.0, 0.0, 0.0]})
        self.assertTrue(ok_res["ok"])

        overflow_res = check_building_slot_placement(cas_bytes, {"size": "32x16", "position": [0.0, 0.0, 0.0]})
        self.assertFalse(overflow_res["ok"])
        codes = [e["code"] for e in overflow_res["errors"]]
        self.assertIn("footprint_overflow", codes)

    def test_ground_y_floating_and_sinking(self) -> None:
        # Floating: mesh min_y = 1.5 at ground_y = 0.0 -> delta_y = +1.5 > 0.25
        floating_cas = _build_box_cas(min_pt=(-2.0, 1.5, -2.0), max_pt=(2.0, 5.5, 2.0))
        res_float = check_building_slot_placement(
            floating_cas,
            {"size": "16x16", "position": [0.0, 0.0, 0.0], "ground_y": 0.0},
            float_tolerance=0.25,
        )
        self.assertFalse(res_float["ok"])
        self.assertEqual(res_float["errors"][0]["code"], "floating_above_ground")

        # Sinking: mesh min_y = -1.2 at ground_y = 0.0 -> delta_y = -1.2 < -0.5
        sinking_cas = _build_box_cas(min_pt=(-2.0, -1.2, -2.0), max_pt=(2.0, 4.0, 2.0))
        res_sink = check_building_slot_placement(
            sinking_cas,
            {"size": "16x16", "position": [0.0, 0.0, 0.0], "ground_y": 0.0},
            sink_tolerance=0.5,
        )
        self.assertFalse(res_sink["ok"])
        self.assertEqual(res_sink["errors"][0]["code"], "sinking_below_ground")

    def test_inter_slot_overlap_and_poly_budget(self) -> None:
        b1 = {
            "building_key": "church_a",
            "bounds": {"min": [-5.0, 0.0, -5.0], "max": [5.0, 8.0, 5.0]},
            "tri_count": 6000,
            "position": [0.0, 0.0, 0.0],
            "rotation": [0.0, 0.0, 0.0],
            "slot_size": "16x16",
        }
        b2 = {
            "building_key": "market_b",
            "bounds": {"min": [-5.0, 0.0, -5.0], "max": [5.0, 6.0, 5.0]},
            "tri_count": 3000,
            "position": [8.0, 0.0, 0.0],  # overlaps with b1 along X ([-5,5] vs [3,13])
            "rotation": [0.0, 0.0, 0.0],
            "slot_size": "16x16",
        }
        report = check_city_placements(
            [b1, b2],
            max_tris_per_building=5000,
            max_total_tris=8000,
        )
        self.assertFalse(report["ok"])
        self.assertEqual(len(report["overlaps"]), 1)
        self.assertEqual(report["overlaps"][0]["code"], "slot_overlap_collision")
        warn_codes = [w["code"] for w in report["warnings"]]
        self.assertIn("poly_budget_exceeded", warn_codes)
        self.assertIn("city_poly_budget_exceeded", warn_codes)


if __name__ == "__main__":
    unittest.main()
