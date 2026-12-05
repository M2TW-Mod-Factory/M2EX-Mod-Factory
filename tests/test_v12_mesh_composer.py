"""Unit tests for Asset Composer: mesh split, 1:1 auto-atlas UV remapping, and `.mesh` reassembly."""

from __future__ import annotations

import struct
import unittest

from PIL import Image

import orchestrator  # noqa: F401
from m2tw_studio.composer import (
    atlas_parts_and_remap_uvs,
    build_m2tw_mesh_bytes,
    extract_mesh_parts,
    reassemble_mesh_parts,
)
from m2tw_core.config import FactoryConfig
from m2tw_indexer.pack_harvest import harvest_official_packs
from m2tw_mesh.cas_anim import parse_pack_anim_bytes, parse_skeleton_hierarchy_bytes
from m2tw_mesh.mesh import classify_mesh_rig_bytes, extract_mesh_geometry_bytes, parse_mesh_bytes
from m2tw_atlas.reskin import decode_texture_bytes, encode_image_to_m2tw_texture


def _make_full_synthetic_mesh() -> bytes:
    """Build a valid Boost-binary `.mesh` with full SoA (UV, Weight, Pos, Bone)."""
    hdr = b"\x16\x00\x00\x00serialization::archive\x03\x04\x04\x04\x08" + (b"\x00" * 52)
    groups = [
        ("head", "head_01", 1, (0, 1, 2)),
        ("attachments", "shoulder_01", 1, (3, 4, 5)),
        ("primaryactive0", "musket_01", 1, (6, 7, 8)),
    ]
    body = bytearray()
    for g, n, tc, idxs in groups:
        gb, nb = g.encode("ascii"), n.encode("ascii")
        body += struct.pack("<I", len(gb)) + gb + struct.pack("<I", len(nb)) + nb
        body += struct.pack("<I", tc) + struct.pack("<3H", *idxs)

    vcount = 9
    vc_b = struct.pack("<I", vcount)
    uvs = [
        (0.1, 0.1), (0.2, 0.1), (0.15, 0.2),
        (0.3, 0.3), (0.4, 0.3), (0.35, 0.4),
        (0.6, 0.6), (0.7, 0.6), (0.65, 0.7),
    ]
    weights = [(1.0, 0.0)] * vcount
    pos = [(0.1 * (i + 1), 0.2 * (i + 1), 0.3) for i in range(vcount)]
    bones = [(0, 4, 6, 0)] * 3 + [(0, 4, 5, 0)] * 3 + [(0, 20, 20, 0)] * 3

    tail = bytearray()
    tail += vc_b + b"".join(struct.pack("<2f", *uv) for uv in uvs)
    tail += vc_b + b"".join(struct.pack("<2f", *w) for w in weights)
    tail += vc_b + b"".join(struct.pack("<3f", *p) for p in pos)
    tail += vc_b + b"".join(struct.pack("<4B", *b) for b in bones)
    return hdr + bytes(body) + bytes(tail)


class TestV12MeshComposer(unittest.TestCase):
    def test_split_atlas_and_reassemble_roundtrip(self) -> None:
        raw_mesh = _make_full_synthetic_mesh()
        parts = extract_mesh_parts(raw_mesh, strip_cosmetic=True)
        self.assertEqual(parts["rig"]["rig_family"], "humanoid_std")
        self.assertIsNotNone(parts["body"])
        self.assertEqual(len(parts["weapon_kits"]), 1)
        self.assertEqual(len(parts["cosmetic_attachments"]), 1)

        # Build two distinct 128x128 textures with unique colors at each part's UV region
        img_a = Image.new("RGBA", (128, 128), (10, 20, 30, 255))
        img_b = Image.new("RGBA", (128, 128), (200, 150, 50, 255))
        tex_a = encode_image_to_m2tw_texture(img_a)
        tex_b = encode_image_to_m2tw_texture(img_b)

        atlased = atlas_parts_and_remap_uvs(
            [
                {"part": parts["cosmetic_attachments"][0], "texture_bytes": tex_a},
                {"part": parts["weapon_kits"][0], "texture_bytes": tex_b},
            ],
            atlas_size=256,
            padding=4,
        )
        decoded_atlas, _ = decode_texture_bytes(atlased["atlas_texture_bytes"])
        self.assertEqual(decoded_atlas.size, (256, 256))

        # Reassemble body + remapped cosmetic + remapped weapon into M2TW .mesh bytes
        rebuilt_dict = reassemble_mesh_parts([parts["body"], *atlased["remapped_parts"]])
        rebuilt_bytes = build_m2tw_mesh_bytes(rebuilt_dict)

        parsed = parse_mesh_bytes(rebuilt_bytes)
        self.assertTrue(parsed["valid"])
        self.assertEqual(parsed["submeshes"], 3)
        self.assertEqual(parsed["vertices"], 9)
        self.assertEqual(classify_mesh_rig_bytes(rebuilt_bytes)["rig_family"], "humanoid_std")

        geom = extract_mesh_geometry_bytes(rebuilt_bytes)
        self.assertTrue(geom["valid"])
        self.assertTrue(geom["has_uvs"])

    def test_harvest_official_missing_game_root_raises(self) -> None:
        import tempfile
        from pathlib import Path
        from shells.web.api import create_app

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig(
                factory_root=root,
                data_vault=root / "dv",
                media_vault=root / "mv",
                inbox_dir=root / "in",
                projects_dir=root / "pr",
                game_root=str(root / "nonexistent_m2tw_root"),
            )
            with self.assertRaises(FileNotFoundError):
                harvest_official_packs(cfg, dry_run=True)

        app = create_app()
        routes = {r.path: r.endpoint for r in app.routes if hasattr(r, "endpoint")}
        self.assertIn("/composer", routes)
        self.assertIn("/api/composer/parts", routes)
        self.assertIn("/api/composer/preview3d", routes)
        self.assertIn("/api/composer/anim", routes)
        self.assertIn("Asset Composer", routes["/composer"]())

    def test_pack_anim_keyframe_decoder(self) -> None:
        # 2 frames x 2 bones x 16 bytes identity quaternions
        raw = struct.pack("<HHB", 2, 2, 2) + (struct.pack("<4f", 0.0, 0.0, 0.0, 1.0) * 4)
        parsed = parse_pack_anim_bytes(raw)
        self.assertTrue(parsed["valid"])
        self.assertEqual(parsed["nframes"], 2)
        self.assertEqual(parsed["nbones"], 2)
        self.assertEqual(len(parsed["quats"]), 16)

    def test_config_records_dedup_and_provenance(self) -> None:
        import hashlib
        import tempfile
        from pathlib import Path
        from m2tw_core.config import FactoryConfig
        from m2tw_indexer.db import _ingest_config_records, connect, init_schema, query_config_provenance
        from m2tw_indexer.parsers.mount import parse_descr_mount_text

        mount_a = "type armoured horse\nclass horse\nmodel Mount_Armoured_Horse\nrider_offset 0.0, 0.38, 0.70\n"
        mount_b = "type armoured horse\nclass horse\nmodel Mount_Armoured_Horse\nrider_offset 0.0, 0.45, 0.72\n"
        parsed = parse_descr_mount_text(mount_a)
        self.assertEqual(parsed["armoured horse"]["rider_offset"], [0.0, 0.38, 0.7])

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig(
                factory_root=root,
                data_vault=root / "dv",
                media_vault=root / "mv",
                inbox_dir=root / "in",
                projects_dir=root / "pr",
            )
            from m2tw_core.cas import object_path
            conn = connect(config=cfg)
            try:
                init_schema(conn)
                for mod_id, text in (("m1", mount_a), ("m2", mount_a), ("m3", mount_b)):
                    raw = text.encode("utf-8")
                    sha = hashlib.sha256(raw).hexdigest()
                    obj = object_path(cfg.data_objects_dir, sha)
                    obj.parent.mkdir(parents=True, exist_ok=True)
                    obj.write_bytes(raw)
                    conn.execute("INSERT INTO mods(mod_id,engine,name) VALUES(?,?,?)", (mod_id, "m2tw", mod_id))
                    conn.execute("INSERT OR IGNORE INTO blobs(sha256,vault,size) VALUES(?,?,?)", (sha, "data", len(raw)))
                    conn.execute(
                        "INSERT INTO files(mod_id,rel_path,sha256) VALUES(?,?,?)",
                        (mod_id, "data/descr_mount.txt", sha),
                    )
                conn.commit()
                _ingest_config_records(conn, cfg)
                prov = query_config_provenance(conn, "mount", "armoured horse")
                self.assertEqual(len(prov), 2)
                self.assertEqual(prov[0]["mods"], ["m1", "m2"])
                self.assertEqual(prov[1]["mods"], ["m3"])
                self.assertEqual(prov[1]["doc"]["rider_offset"], [0.0, 0.45, 0.72])
            finally:
                conn.close()
