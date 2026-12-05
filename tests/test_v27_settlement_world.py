"""Tests for M2TW settlement `.worldpkgdesc`/`.world` parser and Tactical City 3D Assembler."""

from __future__ import annotations

import hashlib
import json
import math
import sqlite3
import struct
import tempfile
import unittest
from pathlib import Path

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema
from m2tw_indexer.parsers.settlement_world import (
    parse_world_bytes,
    parse_world_file,
    parse_worldpkgdesc_bytes,
    parse_worldpkgdesc_file,
)
from m2tw_studio.city_assembler import assemble_tactical_city

_VAULT_DB = Path(r"D:\M2TW_Dev\m2ex-data-vault\db\factory.db")
_MEDIA_OBJECTS = Path(r"D:\M2TW_Dev\asset-vault\objects")
_HAS_REAL_VAULT = _VAULT_DB.is_file() and _MEDIA_OBJECTS.is_dir()


def _lp(text: str) -> bytes:
    raw = text.encode("ascii")
    return struct.pack("<I", len(raw)) + raw


def _build_synthetic_worldpkgdesc(
    *,
    name: str = "test_city_A",
    category: str = "settlement",
    world_path: str = "settlements/North_European/Settlements/City/test_city_A.world",
    props: dict[str, str] | None = None,
) -> bytes:
    buf = bytearray()
    buf.extend(_lp("serialization::archive"))
    buf.extend(b"\x03\x04\x04\x04\x08\x01\x00\x00\x00\x00\x00")
    buf.extend(_lp(name))
    buf.extend(_lp(category))
    buf.extend(b"\x00\x00")
    buf.extend(_lp(world_path))
    buf.extend(b"\x00\x00")
    prop_map = props if props is not None else {
        "culture": "northern_european",
        "size": "large",
        "type": "city",
    }
    buf.extend(struct.pack("<I", len(prop_map)))
    buf.extend(b"\x00\x00")
    for k, v in prop_map.items():
        buf.extend(_lp(k))
        buf.extend(_lp(v))
    return bytes(buf)


def _mat4_translation_yaw(tx: float, ty: float, tz: float, yaw: float = 0.0) -> bytes:
    c = math.cos(yaw)
    s = math.sin(yaw)
    return struct.pack(
        "<16f",
        c, 0.0, s, tx,
        0.0, 1.0, 0.0, ty,
        -s, 0.0, c, tz,
        0.0, 0.0, 0.0, 1.0,
    )


def _build_synthetic_world(
    *,
    slots: list[dict] | None = None,
    cas_props: list[dict] | None = None,
) -> bytes:
    buf = bytearray()
    buf.extend(_lp("serialization::archive"))
    buf.extend(b"\x03\x04\x04\x04\x08\x01\x00\x00\x00\x00\x0b")
    buf.extend(_lp("BlockSet/Textures/ambient_buildings_NE.texture"))
    buf.extend(_lp("settlements/North_European/Settlements/City/test_city_A.worldTerrain"))

    for cp in cas_props or []:
        buf.extend(_lp(cp["cas_path"]))
        pos = cp.get("position", (0.0, 0.0, 0.0))
        yaw = cp.get("yaw", 0.0)
        buf.extend(_mat4_translation_yaw(pos[0], pos[1], pos[2], yaw))

    for slot in slots or []:
        buf.extend(_lp("TechTreeSlot"))
        kv = {
            "Category": slot.get("category", "generic"),
            "GameObject": "1",
            "GameObjectName": "TechTreeSlot",
            "GameObjectType": "point",
            "Size": slot.get("size", "64x32"),
        }
        buf.extend(struct.pack("<I", len(kv)))
        for k, v in kv.items():
            buf.extend(_lp(k))
            buf.extend(_lp(v))
        pos = slot.get("position", (0.0, 0.0, 0.0))
        yaw = slot.get("yaw", 0.0)
        buf.extend(_mat4_translation_yaw(pos[0], pos[1], pos[2], yaw))

    return bytes(buf)


def _build_synthetic_cas(name: str = "church_mesh") -> bytes:
    buf = bytearray()
    buf.extend(struct.pack("<f", 3.20))
    buf.extend(b"\x00" * (0x1D0 - len(buf)))
    buf.extend(_lp("Scene Root\x00"))
    buf.extend(b"\x00" * 41)
    buf.extend(struct.pack("<II", 1, 1))  # 1 node

    buf.extend(_lp(f"{name}\x00"))
    buf.extend(struct.pack("<IB", 1, 0))
    buf.extend(struct.pack("<IB", 1, 0))
    buf.extend(struct.pack("<I", 0))
    buf.extend(struct.pack("<7f", 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0))
    buf.extend(struct.pack("<HHBB", 3, 1, 1, 0))  # 3 verts, 1 tri, has_uv=1, has_vc=0
    # 3 positions, 3 normals, 1 tri (3 uint16), 3 uvs, 4B mat_idx
    buf.extend(struct.pack("<9f", 0.0, 0.0, 0.0, 10.0, 0.0, 0.0, 0.0, 10.0, 0.0))
    buf.extend(struct.pack("<9f", 0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0))
    buf.extend(struct.pack("<3H", 0, 1, 2))
    buf.extend(struct.pack("<6f", 0.0, 0.0, 1.0, 0.0, 0.0, 1.0))
    buf.extend(struct.pack("<I", 0))
    buf.extend(b"\x00" * 16)
    buf.extend(b"textures\\stone_wall.tga\x00")
    return bytes(buf)


def _read_real_blob(rel_path: str) -> bytes:
    conn = sqlite3.connect(f"file:{_VAULT_DB.as_posix()}?mode=ro", uri=True)
    try:
        row = conn.execute("SELECT sha256 FROM files WHERE rel_path = ?", (rel_path,)).fetchone()
        if not row:
            raise FileNotFoundError(rel_path)
        sha = row[0]
    finally:
        conn.close()
    return object_path(_MEDIA_OBJECTS, sha).read_bytes()


class TestV27SettlementWorld(unittest.TestCase):
    def test_graceful_error_handling(self) -> None:
        for fn in (parse_worldpkgdesc_bytes, parse_world_bytes):
            res_empty = fn(b"")
            self.assertFalse(res_empty["valid"])
            self.assertEqual(res_empty["error"], "empty_input")

            res_bad = fn(b"not a boost archive")
            self.assertFalse(res_bad["valid"])
            self.assertEqual(res_bad["error"], "not_boost_archive")

        trunc = b"\x16\x00\x00\x00serialization::archive\x03\x04\x04\x04\x08\x01\x00\x00\x00\x00\x00\x10\x00\x00\x00abc"
        res_trunc = parse_worldpkgdesc_bytes(trunc)
        self.assertFalse(res_trunc["valid"])
        self.assertTrue(res_trunc["error"])

        res_missing_pkg = parse_worldpkgdesc_file("nonexistent_file_xyz.worldpkgdesc")
        self.assertFalse(res_missing_pkg["valid"])
        self.assertTrue(res_missing_pkg["error"].startswith("io_error:"))

        res_missing_world = parse_world_file("nonexistent_file_xyz.world")
        self.assertFalse(res_missing_world["valid"])
        self.assertTrue(res_missing_world["error"].startswith("io_error:"))

    def test_synthetic_worldpkgdesc_world_and_city_assembly(self) -> None:
        pkg_bytes = _build_synthetic_worldpkgdesc(
            name="north_european_city_synth",
            props={
                "culture": "northern_european",
                "size": "large",
                "type": "city",
                "environment": "generic",
            },
        )
        parsed_pkg = parse_worldpkgdesc_bytes(pkg_bytes)
        self.assertTrue(parsed_pkg["valid"])
        self.assertEqual(parsed_pkg["name"], "north_european_city_synth")
        self.assertEqual(parsed_pkg["category"], "settlement")
        self.assertEqual(parsed_pkg["culture"], "northern_european")
        self.assertEqual(parsed_pkg["size"], "large")
        self.assertEqual(parsed_pkg["type"], "city")

        world_bytes = _build_synthetic_world(
            cas_props=[
                {"cas_path": "data/models_building/ambient_prop_a.cas", "position": (12.5, 1.0, -4.0), "yaw": 0.5},
            ],
            slots=[
                {"category": "church", "size": "128x64", "position": (64.0, 1.0, -40.0), "yaw": 0.0},
                {"category": "smithy", "size": "64x32", "position": (-56.0, 0.5, 24.0), "yaw": 1.570796},
            ],
        )
        parsed_world = parse_world_bytes(world_bytes)
        self.assertTrue(parsed_world["valid"])
        self.assertIn("data/models_building/ambient_prop_a.cas", parsed_world["cas_refs"])
        self.assertEqual(len(parsed_world["building_slots"]), 2)
        self.assertEqual(parsed_world["building_slots"][0]["category"], "church")
        self.assertAlmostEqual(parsed_world["building_slots"][0]["position"][0], 64.0, places=3)
        self.assertAlmostEqual(parsed_world["building_slots"][1]["position"][2], 24.0, places=3)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "m2ex-data-vault" / "db").mkdir(parents=True, exist_ok=True)
            cfg = FactoryConfig.default(dev_root=root)
            conn = connect(config=cfg)
            init_schema(conn)
            conn.execute("INSERT INTO mods(mod_id, engine, name) VALUES ('m1', 'm2tw', 'TestMod')")

            cas_specs = {
                "data/models_building/ambient_prop_a.cas": _build_synthetic_cas("prop_a"),
                "data/models_building/ne_church.cas": _build_synthetic_cas("ne_church"),
                "data/models_building/ne_smith.cas": _build_synthetic_cas("ne_smith"),
            }
            shas: dict[str, str] = {}
            for rel_path, cas_raw in cas_specs.items():
                sha = hashlib.sha256(cas_raw).hexdigest()
                shas[rel_path] = sha
                conn.execute("INSERT INTO blobs(sha256, vault, size) VALUES (?, 'media', ?)", (sha, len(cas_raw)))
                conn.execute("INSERT INTO files(mod_id, rel_path, sha256) VALUES ('m1', ?, ?)", (rel_path, sha))
                obj = object_path(cfg.media_objects_dir, sha)
                obj.parent.mkdir(parents=True, exist_ok=True)
                obj.write_bytes(cas_raw)

            records = [
                (
                    "building_battle",
                    "church",
                    {
                        "building": "church",
                        "stat_cat": "medium_stone",
                        "cas_paths": ["data/models_building/ne_church.cas"],
                        "cultures": {"northern_european": {"cas_paths": ["data/models_building/ne_church.cas"]}},
                    },
                ),
                (
                    "building_battle",
                    "blacksmith",
                    {
                        "building": "blacksmith",
                        "stat_cat": "small_stone",
                        "cas_paths": ["data/models_building/ne_smith.cas"],
                    },
                ),
                (
                    "edb",
                    "church",
                    {"building": "church", "levels": {"small_church": {"name": "small_church"}}},
                ),
                (
                    "edb",
                    "blacksmith",
                    {"building": "blacksmith", "levels": {"leather_tanner": {"name": "leather_tanner"}}},
                ),
            ]
            for kind, rkey, doc in records:
                doc_s = json.dumps(doc)
                rsha = hashlib.sha256(f"{kind}:{rkey}:{doc_s}".encode("utf-8")).hexdigest()
                conn.execute(
                    "INSERT INTO config_records(record_sha256, engine, kind, record_key, doc_json) "
                    "VALUES (?, 'm2tw', ?, ?, ?)",
                    (rsha, kind, rkey, doc_s),
                )
            conn.commit()
            conn.close()

            assembled = assemble_tactical_city(
                cfg=cfg,
                worldpkgdesc=pkg_bytes,
                world=world_bytes,
                include_geometry=True,
            )
            self.assertEqual(assembled["errors"], [])
            self.assertEqual(assembled["settlement"]["name"], "north_european_city_synth")
            self.assertEqual(assembled["slot_count"], 2)
            self.assertEqual(assembled["placement_count"], 3)

            by_key = {p["building_key"]: p for p in assembled["placements"]}
            self.assertIn("ambient_prop_a", by_key)
            self.assertIn("church", by_key)
            self.assertIn("blacksmith", by_key)

            self.assertEqual(by_key["church"]["cas_sha256"], shas["data/models_building/ne_church.cas"])
            self.assertTrue(by_key["church"]["mesh_valid"])
            self.assertEqual(by_key["church"]["vertex_count"], 3)
            self.assertEqual(by_key["church"]["tri_count"], 1)
            self.assertTrue(by_key["church"]["mesh"]["valid"])
            self.assertAlmostEqual(by_key["church"]["position"][0], 64.0, places=3)

            self.assertEqual(by_key["blacksmith"]["cas_sha256"], shas["data/models_building/ne_smith.cas"])
            self.assertTrue(by_key["blacksmith"]["mesh_valid"])

    @unittest.skipUnless(_HAS_REAL_VAULT, "Real vanilla factory.db / asset-vault not present")
    def test_real_vanilla_north_european_settlements(self) -> None:
        pkg_raw = _read_real_blob(
            "data/settlements/north_european/settlements/city/north_european_city_a.worldpkgdesc"
        )
        pkg = parse_worldpkgdesc_bytes(pkg_raw)
        self.assertTrue(pkg["valid"], msg=pkg.get("error"))
        self.assertEqual(pkg["name"], "north_european_city_A")
        self.assertEqual(pkg["category"], "settlement")
        self.assertEqual(pkg["culture"], "northern_european")
        self.assertEqual(pkg["type"], "city")
        self.assertTrue(pkg["size"])
        self.assertTrue(pkg["world_path"].endswith("north_european_city_A.world"))

        world_raw = _read_real_blob(
            "data/settlements/north_european/settlements/city/north_european_city_a.world"
        )
        world = parse_world_bytes(world_raw)
        self.assertTrue(world["valid"], msg=world.get("error"))
        self.assertEqual(len(world["building_slots"]), 11)
        self.assertGreater(len(world["texture_refs"]), 0)
        self.assertGreater(len(world["companion_files"]), 0)
        for slot in world["building_slots"]:
            self.assertEqual(len(slot["position"]), 3)
            self.assertEqual(len(slot["rotation"]), 3)
            self.assertTrue(slot["category"])

        cfg = FactoryConfig.default(dev_root=Path(r"D:\M2TW_Dev"))
        assembled = assemble_tactical_city(cfg=cfg, worldpkgdesc=pkg_raw, world=world_raw)
        self.assertEqual(assembled["errors"], [])
        self.assertEqual(assembled["settlement"]["name"], "north_european_city_A")
        self.assertEqual(assembled["slot_count"], 11)
        self.assertEqual(assembled["placement_count"], 11)
        for placement in assembled["placements"]:
            self.assertIn("building_key", placement)
            self.assertIn("cas_sha256", placement)
            self.assertEqual(len(placement["position"]), 3)
            self.assertEqual(len(placement["rotation"]), 3)
