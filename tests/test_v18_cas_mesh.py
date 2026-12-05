"""Unit tests for `m2tw_mesh.cas_mesh` static `.cas` building/prop parser."""

from __future__ import annotations

import math
import pathlib
import sqlite3
import struct
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
MESH_PKG = REPO_ROOT / "packages" / "m2tw-mesh"
if str(MESH_PKG) not in sys.path:
    sys.path.insert(0, str(MESH_PKG))

from m2tw_mesh import (  # noqa: E402
    extract_cas_texture_refs,
    normalize_cas_texture_ref,
    parse_cas_static_bytes,
    parse_cas_static_file,
)


def _build_synthetic_cas(
    *,
    version: float = 3.20,
    nodes: list[dict] | None = None,
    textures: list[str] | None = None,
) -> bytes:
    """Build a minimal valid static `.cas` binary payload for testing."""
    buf = bytearray()
    buf.extend(struct.pack("<f", version))
    # Pad up to 0x1d0 where Scene Root length prefix sits
    buf.extend(b"\x00" * (0x1D0 - len(buf)))
    sr = b"Scene Root\x00"
    buf.extend(struct.pack("<I", len(sr)))
    buf.extend(sr)
    buf.extend(b"\x00" * (36 if version < 3.15 else 41))

    node_list = nodes or []
    buf.extend(struct.pack("<II", 1, len(node_list)))

    for idx, node in enumerate(node_list):
        name_b = node["name"].encode("ascii") + b"\x00"
        buf.extend(struct.pack("<I", len(name_b)))
        buf.extend(name_b)
        buf.extend(struct.pack("<IB", 1, 0))
        if version >= 3.10:
            buf.extend(struct.pack("<IB", 1, 0))  # empty str2
        buf.extend(struct.pack("<I", 0))
        qx, qy, qz, qw = node.get("rotation", (0.0, 0.0, 0.0, 1.0))
        tx, ty, tz = node.get("translation", (0.0, 0.0, 0.0))
        buf.extend(struct.pack("<7f", qx, qy, qz, qw, tx, ty, tz))

        verts = node["positions"]
        norms = node["normals"]
        tris = node["indices"]
        uvs = node.get("uvs")
        vcolors = node.get("vcolors")
        vcount = len(verts) // 3
        tcount = len(tris) // 3
        has_uv = 1 if uvs is not None else 0
        has_vc = 1 if vcolors is not None else 0
        buf.extend(struct.pack("<HHBB", vcount, tcount, has_uv, has_vc))
        buf.extend(struct.pack(f"<{len(verts)}f", *verts))
        buf.extend(struct.pack(f"<{len(norms)}f", *norms))
        buf.extend(struct.pack(f"<{len(tris)}H", *tris))
        buf.extend(struct.pack("<i", node.get("material_index", 0)))
        if has_uv and uvs is not None:
            buf.extend(struct.pack(f"<{len(uvs)}f", *uvs))
        if has_vc and vcolors is not None:
            buf.extend(bytes(vcolors))
        if idx < len(node_list) - 1:
            if version < 3.15:
                buf.append(0)
            else:
                buf.extend(struct.pack("<II", 1, 1))

    # Trailing material/texture block
    tex_list = textures or []
    buf.extend(struct.pack("<II", 5, len(tex_list)))
    for tex in tex_list:
        buf.extend(b"\x01\x01\x00\x00\x00\x00")
        buf.extend(tex.encode("ascii") + b"\x00")
        buf.extend(b"\x00" * 56)

    return bytes(buf)


class TestV18CasMesh(unittest.TestCase):
    def test_normalize_and_extract_texture_refs(self) -> None:
        self.assertEqual(normalize_cas_texture_ref(r"textures\NE_wood_castle.tga"), "textures/NE_wood_castle.tga.dds")
        self.assertEqual(normalize_cas_texture_ref(r"textures\WALL.TGA" + "\x00"), "textures/WALL.TGA.dds")
        self.assertEqual(normalize_cas_texture_ref("textures/already.tga.dds"), "textures/already.tga.dds")
        self.assertEqual(normalize_cas_texture_ref(""), "")

        tail = (
            b"\x00\x01textures\\NE_wood_castle.tga\x00\xff\xff"
            b"textures\\NE_wood_castle.tga\x00"
            b"roman_small_temple_lowlod.tga\x00"
        )
        mats, refs = extract_cas_texture_refs(tail, 0)
        self.assertEqual(len(mats), 3)
        self.assertEqual(
            refs,
            ["textures/NE_wood_castle.tga.dds", "roman_small_temple_lowlod.tga.dds"],
        )

    def test_synthetic_v320_multi_node_with_symbol_and_vcolors(self) -> None:
        raw = _build_synthetic_cas(
            version=3.20,
            nodes=[
                {
                    "name": "symbol",
                    "positions": [0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0],
                    "normals": [0.0, 0.0, 1.0] * 3,
                    "indices": [0, 1, 2],
                    "material_index": -1,
                },
                {
                    "name": "keep_wall",
                    "positions": [0.0, 0.0, 0.0, 2.0, 0.0, 0.0, 2.0, 3.0, 0.0],
                    "normals": [0.0, 0.0, 1.0] * 3,
                    "indices": [0, 1, 2],
                    "uvs": [0.0, 0.0, 1.0, 0.0, 1.0, 1.0],
                    "vcolors": [255, 255, 255, 255] * 3,
                    "material_index": 1,
                },
            ],
            textures=[r"textures\NE_castle.tga"],
        )

        res_all = parse_cas_static_bytes(raw, rel_path="synthetic.cas", include_symbol=True)
        self.assertTrue(res_all["valid"])
        self.assertEqual(res_all["version"], 3.2)
        self.assertEqual(res_all["node_count"], 2)
        self.assertEqual(res_all["vertex_count"], 6)
        self.assertEqual(res_all["tri_count"], 2)
        self.assertTrue(res_all["has_uvs"])
        self.assertEqual(res_all["texture_refs"], ["textures/NE_castle.tga.dds"])
        # Second node indices must be offset by 3
        self.assertEqual(res_all["groups"]["keep_wall"][0]["indices"], [3, 4, 5])
        self.assertEqual(res_all["bounds"]["min"], [0.0, 0.0, 0.0])
        self.assertEqual(res_all["bounds"]["max"], [2.0, 3.0, 0.0])

        res_no_sym = parse_cas_static_bytes(raw, include_symbol=False)
        self.assertTrue(res_no_sym["valid"])
        self.assertEqual(res_no_sym["vertex_count"], 3)
        self.assertEqual(res_no_sym["tri_count"], 1)
        self.assertNotIn("symbol", res_no_sym["groups"])
        self.assertEqual(res_no_sym["groups"]["keep_wall"][0]["indices"], [0, 1, 2])

    def test_synthetic_v318_and_error_handling(self) -> None:
        raw_318 = _build_synthetic_cas(
            version=3.18,
            nodes=[
                {
                    "name": "roof01",
                    "positions": [-1.0, 0.0, -1.0, 1.0, 0.0, -1.0, 0.0, 2.0, 0.0],
                    "normals": [0.0, 1.0, 0.0] * 3,
                    "indices": [0, 1, 2],
                    "uvs": [0.0, 0.0, 1.0, 0.0, 0.5, 1.0],
                    "material_index": 0,
                }
            ],
            textures=[r"textures\rooftiles_large.tga"],
        )
        res = parse_cas_static_bytes(raw_318)
        self.assertTrue(res["valid"])
        self.assertEqual(res["version"], 3.18)
        self.assertEqual(res["texture_refs"], ["textures/rooftiles_large.tga.dds"])

        for bad in (b"", b"short", b"\x00" * 100, struct.pack("<f", 3.20) + b"\x00" * 100, raw_318[:520]):
            err = parse_cas_static_bytes(bad)
            self.assertFalse(err["valid"])
            self.assertTrue(err.get("error"))

        missing = parse_cas_static_file(REPO_ROOT / "nonexistent_building.cas")
        self.assertFalse(missing["valid"])
        self.assertEqual(missing["error"], "os_read_error")

    def test_real_vault_static_cas_files_if_present(self) -> None:
        workspace_root = REPO_ROOT.parent
        db_path = workspace_root / "m2ex-data-vault" / "db" / "factory.db"
        objects_dir = workspace_root / "asset-vault" / "objects"
        if not db_path.exists() or not objects_dir.exists():
            self.skipTest("m2ex-data-vault / asset-vault not present")

        conn = sqlite3.connect(str(db_path))
        try:
            targets = [
                ("data/models_strat/residences/northern_european_stone_keep.cas", 3.2, 4, 485, 252, [
                    "textures/NE_wood_castle.tga.dds",
                    "textures/castle_misc.tga.dds",
                    "textures/NE_castle.tga.dds",
                ]),
                ("data/models_building/offmap_city_roman.CAS", 3.18, 175, 1979, 944, [
                    "textures/rooftiles_large.tga.dds",
                    "textures/brck42S_wall.tga.dds",
                    "roman_small_temple_lowlod.tga.dds",
                ]),
            ]
            for rel_path, exp_ver, exp_nodes, exp_verts, exp_tris, exp_tex_sub in targets:
                row = conn.execute(
                    "SELECT sha256 FROM files WHERE mod_id='vanilla@m2tw' AND rel_path=?",
                    (rel_path,),
                ).fetchone()
                self.assertIsNotNone(row, f"Missing {rel_path} in factory.db")
                blob_path = objects_dir / row[0][:2] / row[0]
                if not blob_path.exists():
                    self.skipTest(f"Missing blob {blob_path}")
                res = parse_cas_static_file(blob_path)
                self.assertTrue(res["valid"], f"Failed on {rel_path}: {res.get('error')}")
                self.assertEqual(res["version"], exp_ver)
                self.assertEqual(res["node_count"], exp_nodes)
                self.assertEqual(res["vertex_count"], exp_verts)
                self.assertEqual(res["tri_count"], exp_tris)
                self.assertEqual(len(res["positions"]), exp_verts * 3)
                self.assertEqual(len(res["normals"]), exp_verts * 3)
                self.assertEqual(len(res["uvs"]), exp_verts * 2)
                self.assertTrue(all(math.isfinite(v) for v in res["positions"]))
                for tex in exp_tex_sub:
                    self.assertIn(tex, res["texture_refs"])
                for grp_list in res["groups"].values():
                    for sub in grp_list:
                        self.assertTrue(all(0 <= i < exp_verts for i in sub["indices"]))
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
