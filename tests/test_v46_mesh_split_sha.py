"""Tests for pre-split mesh integrity check & canonical body/attachment SHA-256 deduplication."""

from __future__ import annotations

import struct
import unittest

from m2tw_studio.composer import (
    build_m2tw_mesh_bytes,
    can_split_mesh_bytes,
    reassemble_mesh_parts,
    split_and_hash_mesh_bytes,
)


def _make_part(group: str, name: str, x_offset: float, bone: int) -> dict:
    pos = struct.pack(
        "<9f",
        x_offset, 0.0, 0.0,
        x_offset + 0.5, 0.0, 0.0,
        x_offset, 1.0, 0.0,
    )
    uv = struct.pack("<6f", 0.0, 0.0, 0.5, 0.0, 0.0, 0.5)
    weight = struct.pack("<6f", 1.0, 0.0, 1.0, 0.0, 1.0, 0.0)
    bone_buf = bytes([0, bone, 255, 0] * 3)
    return {
        "vcount": 3,
        "submeshes": [{"group": group, "name": name, "tri_count": 1, "indices": (0, 1, 2)}],
        "pos": pos,
        "uv": uv,
        "weight": weight,
        "bone": bone_buf,
    }


class MeshSplitShaTest(unittest.TestCase):
    def test_rejects_corrupt_or_locked_mesh_before_split(self) -> None:
        bad = can_split_mesh_bytes(b"NOT_A_MESH")
        self.assertFalse(bad["splittable"])
        self.assertEqual(bad["reason"], "invalid_boost_magic")

        res = split_and_hash_mesh_bytes(b"NOT_A_MESH")
        self.assertFalse(res["splittable"])
        self.assertIsNone(res["body_sha256"])

        mount_mesh = build_m2tw_mesh_bytes(reassemble_mesh_parts([_make_part("horse_body", "horse_01", 0.0, 1)]))
        mount_chk = can_split_mesh_bytes(mount_mesh, rel_path="data/models_unit/mounts/horse_lod0.mesh")
        self.assertFalse(mount_chk["splittable"])
        self.assertTrue(mount_chk["reason"].startswith("rig_locked:"))

    def test_identical_body_with_different_secondary_attachment_has_same_body_sha(self) -> None:
        head = _make_part("head", "head_01", 0.0, 6)
        torso = _make_part("torso", "torso_01", 1.0, 3)
        mace_a = _make_part("secondaryactive", "secondaryactive0", 2.0, 14)
        mace_b = _make_part("secondaryactive", "secondaryactive1", 5.5, 14)

        mesh_a = build_m2tw_mesh_bytes(reassemble_mesh_parts([head, torso, mace_a]))
        mesh_b = build_m2tw_mesh_bytes(reassemble_mesh_parts([head, torso, mace_b]))
        self.assertNotEqual(mesh_a, mesh_b)

        chk_a = can_split_mesh_bytes(mesh_a, rel_path="data/models_unit/gothic_knights_lod0.mesh")
        chk_b = can_split_mesh_bytes(mesh_b, rel_path="data/models_unit/gothic_knights_lod0.mesh")
        self.assertTrue(chk_a["splittable"])
        self.assertTrue(chk_b["splittable"])

        res_a = split_and_hash_mesh_bytes(mesh_a, rel_path="data/models_unit/gothic_knights_lod0.mesh")
        res_b = split_and_hash_mesh_bytes(mesh_b, rel_path="data/models_unit/gothic_knights_lod0.mesh")
        self.assertTrue(res_a["splittable"])
        self.assertEqual(res_a["body_sha256"], res_b["body_sha256"])
        self.assertNotEqual(
            res_a["weapon_kit_sha256s"][0]["sha256"],
            res_b["weapon_kit_sha256s"][0]["sha256"],
        )

    def test_different_bodies_with_identical_attachment_share_weapon_kit_sha(self) -> None:
        head = _make_part("head", "head_01", 0.0, 6)
        torso_a = _make_part("torso", "torso_01", 1.0, 3)
        torso_b = _make_part("torso", "torso_02", 3.5, 3)
        sword = _make_part("primaryactive", "primaryactive0", 2.0, 13)

        mesh_a = build_m2tw_mesh_bytes(reassemble_mesh_parts([head, torso_a, sword]))
        mesh_b = build_m2tw_mesh_bytes(reassemble_mesh_parts([head, torso_b, sword]))

        res_a = split_and_hash_mesh_bytes(mesh_a, rel_path="data/models_unit/unit_a_lod0.mesh")
        res_b = split_and_hash_mesh_bytes(mesh_b, rel_path="data/models_unit/unit_b_lod0.mesh")
        self.assertNotEqual(res_a["body_sha256"], res_b["body_sha256"])
        self.assertEqual(
            res_a["weapon_kit_sha256s"][0]["sha256"],
            res_b["weapon_kit_sha256s"][0]["sha256"],
        )


if __name__ == "__main__":
    unittest.main()
