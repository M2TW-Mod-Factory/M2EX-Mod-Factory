"""Tests for m2tw-modeldb, m2tw-atlas, and m2tw-studio."""

from __future__ import annotations

import io
import unittest

from PIL import Image

from m2tw_atlas.emblem_uv import detect_uv_overlaps
from m2tw_modeldb.modeldb import parse_modeldb_text
from m2tw_studio.studio import classify_card_eligibility, render_tga_from_rgba_png


class TestMeshModelDBAndAtlas(unittest.TestCase):
    def test_modeldb_roundtrip_and_length_prefix(self) -> None:
        def _lp(s: str) -> str:
            return f"{len(s)} {s}"

        sample = (
            "22 serialization::archive 3 0 0 0 0 1 0\n"
            f"{_lp('sample_knight')}\n"
            "1 1\n"
            f"{_lp('unit_models/sample_knight_lod0.mesh')} 121\n"
            "1\n"
            f"{_lp('england')}\n"
            f"{_lp('unit_models/textures/sample_eng.texture')}\n"
            f"{_lp('unit_models/textures/sample_norm.texture')}\n"
            f"{_lp('unit_sprites/eng_sample_knight.spr')}\n"
            "1\n"
            f"{_lp('england')}\n"
            "0 0 0\n"
            "1\n"
            "4 None\n"
            f"{_lp('MTW2_Swordsman')} 0\n"
            "1\n"
            f"{_lp('MTW2_Sword_Primary')} 0\n"
            f"{_lp('-0.09 0 0 -0.35 0.8 0.6')}\n"
        )
        parsed = parse_modeldb_text(sample)
        self.assertIn("sample_knight", parsed)
        self.assertEqual(parsed["sample_knight"]["faction_textures"][0]["faction"], "england")

    def test_studio_tga_unit_card_and_eligibility(self) -> None:
        buf = io.BytesIO()
        Image.new("RGBA", (64, 64), (200, 160, 80, 255)).save(buf, format="PNG")
        tga_bytes = render_tga_from_rgba_png(buf.getvalue(), size=(48, 64))
        im = Image.open(io.BytesIO(tga_bytes))
        self.assertEqual(im.size, (48, 64))
        self.assertEqual(im.mode, "RGBA")

        elig = classify_card_eligibility("infantry")
        self.assertTrue(elig["eligible"])

    def test_emblem_uv_overlap_detection(self) -> None:
        geom = {
            "valid": True,
            "has_uvs": True,
            "uvs": [0.1, 0.1, 0.4, 0.1, 0.1, 0.4, 0.2, 0.2, 0.5, 0.2, 0.2, 0.5],
            "groups": {
                "shield0": [{"indices": [0, 1, 2]}],
                "body0": [{"indices": [3, 4, 5]}],
            },
        }
        res = detect_uv_overlaps(geom, target_group="shield0")
        self.assertTrue(res["has_overlap"])

    def test_merge_mesh_bytes_synthetic(self) -> None:
        import struct
        from m2tw_mesh.mesh import extract_mesh_geometry_bytes, merge_mesh_bytes, parse_mesh_bytes

        def _make_mesh(grp: str, name: str, vcount: int, tris: list[tuple[int, int, int]]) -> bytes:
            out = bytearray(b"\x16\x00\x00\x00serialization::archive\x03" + b"\x00" * (0x4C - 27))
            out.extend(struct.pack("<I", 1))
            gb, nb = grp.encode("ascii"), name.encode("ascii")
            out.extend(struct.pack("<I", len(gb)) + gb)
            out.extend(struct.pack("<I", len(nb)) + nb)
            out.extend(struct.pack("<I", len(tris)))
            for a, b, c in tris:
                out.extend(struct.pack("<3H", a, b, c))
            out.extend(b"\x00" * 24)
            # 8 SoA vcount blocks: scalar + (8, 8, 12, 4, 4, 4, 4)
            out.extend(struct.pack("<I", vcount) + b"\x00" * 10)
            for idx, stride in enumerate((8, 8, 12, 4, 4, 4, 4)):
                out.extend(struct.pack("<I", vcount))
                if idx == 0:  # UVs
                    for v in range(vcount):
                        out.extend(struct.pack("<2f", 0.1 + 0.2 * (v % 3), 0.2 + 0.2 * (v % 2)))
                elif idx == 2:  # Positions
                    for v in range(vcount):
                        out.extend(struct.pack("<3f", 0.1 * (v + 1), 0.5, 0.2 * v))
                else:
                    out.extend(b"\x00" * (vcount * stride))
                out.extend(b"\x00" * 8)
            return bytes(out)

        body = _make_mesh("body", "base_body", 3, [(0, 1, 2)])
        weapon = _make_mesh("primaryactive0", "cool_sword", 3, [(0, 1, 2)])
        merged = merge_mesh_bytes(body, weapon, attach_groups=("primaryactive0",))
        p = parse_mesh_bytes(merged, rel_path="merged.mesh")
        g = extract_mesh_geometry_bytes(merged)
        self.assertTrue(p["valid"])
        self.assertTrue(g["valid"])
        self.assertEqual(p["submeshes"], 2)
        self.assertEqual(p["vertices"], 6)
        self.assertIn("body", g["groups"])
        self.assertIn("primaryactive0", g["groups"])


    def test_boost_modeldb_archive_validator_catches_bad_skeleton_and_len(self) -> None:
        from m2tw_linter.linter import lint_modeldb_char_counts

        def _lp(s: str) -> str:
            return f"{len(s)} {s}"

        pad = " " * 1020
        good = (
            f"{_lp('serialization::archive')} 3 0 0 0 0 1 0 0 "
            f"{_lp('test_inf')} 1 1 0 0 {_lp('unit_models/a.mesh')} 121 "
            f"1 0 0 {_lp('england')} {_lp('unit_models/a.texture')} {_lp('unit_models/n.texture')} {_lp('unit_sprites/a.spr')} "
            f"0 0 0 1 0 0 {_lp('None')} {_lp('MTW2_Spear')} 0 "
            f"2 {_lp('MTW2_Spear_primary')} {_lp('fs_test_shield')} 0 "
            f"0 0 16 -0.09 0 0 -0.35 0.8 0.6{pad}"
        )
        self.assertEqual(lint_modeldb_char_counts(good), [])

        bad = (
            f"{_lp('serialization::archive')} 3 0 0 0 0 1 0 0 "
            f"{_lp('kiwi_zelda_gendarme')} 1 1 0 0 {_lp('unit_models/a.mesh')} 121 "
            f"1 0 0 {_lp('prussia')} {_lp('unit_models/a.texture')} {_lp('unit_models/n.texture')} {_lp('unit_sprites/a.spr')} "
            f"0 0 0 1 0 0 13 MTW2_Sword_Pri 0 "
            f"1 {_lp('fs_test_shield')} 0 "
            f"0 0 16 -0.09 0 0 -0.35 0.8 0.6{pad}"
        )
        issues = lint_modeldb_char_counts(bad)
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].rule_id, "modeldb.char_count_mismatch")
        self.assertIn("kiwi_zelda_gendarme", issues[0].message)
        self.assertIn("MTW2_Sword_Pr", issues[0].message)

        missing_mount = (
            f"{_lp('serialization::archive')} 3 0 0 0 0 1 0 0 "
            f"{_lp('kiwi_bad_mount')} 1 1 0 0 {_lp('unit_models/a.mesh')} 121 "
            f"1 0 0 {_lp('prussia')} {_lp('unit_models/a.texture')} {_lp('unit_models/n.texture')} {_lp('unit_sprites/a.spr')} "
            f"0 0 0 1 0 0 {_lp('MTW2_Spear')} 0 "
            f"1 {_lp('fs_test_shield')} 0 "
            f"0 0 16 -0.09 0 0 -0.35 0.8 0.6{pad}"
        )
        issues2 = lint_modeldb_char_counts(missing_mount)
        self.assertEqual(len(issues2), 1)
        self.assertIn(issues2[0].rule_id, ("modeldb.char_count_mismatch", "modeldb.boost_archive_corrupt"))


if __name__ == "__main__":
    unittest.main()
