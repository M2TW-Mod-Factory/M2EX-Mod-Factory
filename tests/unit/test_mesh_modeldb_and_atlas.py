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
            # Real vanilla Boost archive layout: first=79, m14=submesh_count, m4=id_base=2
            hdr = bytearray(b"\x16\x00\x00\x00serialization::archive\x03" + b"\x00" * (79 - 27))
            struct.pack_into("<I", hdr, 79 - 14, 1)
            struct.pack_into("<I", hdr, 79 - 4, 2)
            out = bytearray(hdr)
            gb, nb = grp.encode("ascii"), name.encode("ascii")
            out.extend(struct.pack("<I", len(gb)) + gb)
            out.extend(struct.pack("<I", len(nb)) + nb)
            out.extend(struct.pack("<I", len(tris)))
            for a, b, c in tris:
                out.extend(struct.pack("<3H", a, b, c))
            # 31-byte end_trailer
            out.extend(b"\x00" * 31)
            # 8 SoA vcount blocks: scalar + (8, 8, 12, 4, 4, 4, 4) with real gap lengths
            gap_lens = (22, 28, 38, 40, 28, 26, 26)
            out.extend(struct.pack("<I", vcount) + b"\x00" * gap_lens[0])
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
                if idx < 6:
                    out.extend(b"\x00" * gap_lens[idx + 1])
                else:
                    # g7 tail with Boost markers 03 00 01 00 / 27 00 01 04 / 26 00 01 00
                    out.extend(
                        b"\x00" * 16
                        + b"\x03\x00\x01\x00" + b"\x00" * 4
                        + b"\x27\x00\x01\x04" + b"\x00" * 4
                        + b"\x26\x00\x01\x00" + b"\x00" * 14
                    )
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
        self.assertEqual(struct.unpack_from("<I", merged, 79 - 14)[0], 2)
        self.assertEqual(struct.unpack_from("<I", merged, 79 - 4)[0], 2)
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

    def test_texture_header_validator_catches_bad_dds_magic(self) -> None:
        import struct
        from m2tw_linter.texture_validator import validate_texture_bytes

        good = bytearray(48 + 128)
        good[0x0C:0x10] = b"dds\x00"
        good[0x30:0x34] = b"DDS "
        struct.pack_into("<I", good, 0x34, 124)
        struct.pack_into("<II", good, 0x3C, 1024, 2048)
        self.assertEqual(validate_texture_bytes(bytes(good), source_file="ok.texture"), [])

        # Simulate exact b38 bug: overwriting 0x30 ("DDS ") with height=1024
        bad = bytearray(good)
        struct.pack_into("<I", bad, 0x30, 1024)
        issues = validate_texture_bytes(bytes(bad), source_file="bad.texture")
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].rule_id, "texture.bad_dds_magic")
        self.assertEqual(issues[0].severity, "error")

    def test_swap_mesh_head_and_weapons_and_2x1_atlas(self) -> None:
        import io
        import struct
        from PIL import Image
        from m2tw_atlas import compose_2x1_m2tw_texture
        from m2tw_linter.texture_validator import validate_texture_bytes
        from m2tw_mesh import extract_mesh_geometry_bytes, repair_mesh_boost_ids, swap_mesh_head_and_weapons

        def _make_mesh(first: int, id_base: int, grp: str, name: str, vcount: int, u_base: float) -> bytes:
            hdr = bytearray(b"\x16\x00\x00\x00serialization::archive\x03" + b"\x00" * (first - 27))
            struct.pack_into("<I", hdr, first - 14, 1)
            struct.pack_into("<I", hdr, first - 4, id_base)
            out = bytearray(hdr)
            gb, nb = grp.encode("ascii"), name.encode("ascii")
            out.extend(struct.pack("<I", len(gb)) + gb)
            out.extend(struct.pack("<I", len(nb)) + nb)
            out.extend(struct.pack("<I", 1))
            out.extend(struct.pack("<3H", 0, 1, 2))
            out.extend(b"\x00" * 31)
            gap_lens = (22, 28, 38, 40, 28, 26, 26)
            out.extend(struct.pack("<I", vcount) + b"\x00" * gap_lens[0])
            for idx, stride in enumerate((8, 8, 12, 4, 4, 4, 4)):
                out.extend(struct.pack("<I", vcount))
                if idx == 0:
                    for v in range(vcount):
                        out.extend(struct.pack("<2f", u_base + 0.1 * (v % 3), 0.2 + 0.1 * (v % 2)))
                elif idx == 2:
                    for v in range(vcount):
                        out.extend(struct.pack("<3f", 0.1 * (v + 1), 0.5, 0.2 * v))
                else:
                    out.extend(b"\x00" * (vcount * stride))
                if idx < 6:
                    out.extend(b"\x00" * gap_lens[idx + 1])
                else:
                    out.extend(
                        b"\x00" * 16
                        + b"\x03\x00\x01\x00" + b"\x00" * 4
                        + b"\x27\x00\x01\x04" + b"\x00" * 4
                        + b"\x26\x00\x01\x00" + b"\x00" * 14
                    )
            return bytes(out)

        # Cross-format: body first=79/id_base=2, head first=83/id_base=3, weapon first=83/id_base=3
        body = _make_mesh(79, 2, "body", "base_body", 120, 0.10)  # unused verts must NOT inflate head offset
        head = _make_mesh(83, 3, "head", "donor_head", 110, 0.10)  # compacted to 3 verts
        weapon = _make_mesh(83, 3, "sword", "donor_sword", 105, 0.60)  # compacted to 3 verts
        swapped = swap_mesh_head_and_weapons(
            body,
            head,
            head_groups=("head",),
            head_dy=-0.02,
            strip_groups_a=(),
            weapon_raw=weapon,
            weapon_groups=("sword",),
            att_u_slot=(0.75, 1.00),
        )
        self.assertEqual(repair_mesh_boost_ids(swapped), swapped)
        self.assertEqual(struct.unpack_from("<I", swapped, 79 - 14)[0], 3)
        self.assertEqual(struct.unpack_from("<I", swapped, 79 - 4)[0], 2)
        g = extract_mesh_geometry_bytes(swapped)
        flat_u = g["uvs"]
        uvs = [(flat_u[i], flat_u[i + 1]) for i in range(0, len(flat_u), 2)]
        body_u = [uvs[v][0] for v in g["groups"]["body"][0]["indices"]]
        head_u = [uvs[v][0] for v in g["groups"]["head"][0]["indices"]]
        weap_u = [uvs[v][0] for v in g["groups"]["primaryactive0"][0]["indices"]]
        self.assertTrue(all(0.0 <= u <= 0.25 for u in body_u), body_u)
        self.assertTrue(all(0.25 <= u <= 0.50 for u in head_u), head_u)
        self.assertTrue(all(0.75 <= u <= 1.00 for u in weap_u), weap_u)

        # Compose 2x1 M2TW .texture and confirm blocking validator passes
        b1, b2 = io.BytesIO(), io.BytesIO()
        Image.new("RGBA", (64, 64), (180, 120, 90, 255)).save(b1, format="PNG")
        Image.new("RGBA", (64, 64), (90, 140, 200, 255)).save(b2, format="PNG")
        tex = compose_2x1_m2tw_texture(b1.getvalue(), b2.getvalue(), cell_size=64)
        self.assertEqual(validate_texture_bytes(tex, source_file="atlas_2x1.texture"), [])

    def test_pack_attachment_patches_dedup_and_gates(self) -> None:
        import io
        from PIL import Image
        from m2tw_atlas import AttPatchSpec, pack_attachment_patches
        from m2tw_linter.texture_validator import validate_texture_bytes

        buf_a, buf_b = io.BytesIO(), io.BytesIO()
        Image.new("RGBA", (256, 256), (200, 160, 120, 255)).save(buf_a, format="PNG")
        Image.new("RGBA", (256, 256), (80, 120, 220, 255)).save(buf_b, format="PNG")
        raw_a, raw_b = buf_a.getvalue(), buf_b.getvalue()

        res = pack_attachment_patches(
            [
                AttPatchSpec("sword_a", raw_a, (0.0, 0.0, 0.25, 0.25), label="sword_a"),
                AttPatchSpec("sword_a_dup", raw_a, (0.0, 0.0, 0.25, 0.25), label="sword_a_dup"),
                AttPatchSpec("musket_b", raw_b, (0.1, 0.2, 0.5, 0.35), label="musket_b"),
            ],
            padding=4,
            min_atlas_size=256,
            max_atlas_size=4096,
        )
        self.assertEqual(res["input_patches"], 3)
        self.assertEqual(res["unique_patches"], 2)
        self.assertEqual(res["dedup_saved"], 1)
        self.assertEqual(validate_texture_bytes(res["diff_texture"], source_file="att.texture"), [])
        self.assertEqual(validate_texture_bytes(res["norm_texture"], source_file="att_norm.texture"), [])
        for pid, tf in res["uv_transforms"].items():
            u0, v0, u1, v1 = tf["dst_composed_bbox"]
            self.assertTrue(0.5 <= u0 < u1 <= 1.0 and 0.0 <= v0 < v1 <= 1.0, (pid, tf))

    def test_pack_attachment_patches_unions_overlaps_and_texture_dedup(self) -> None:
        import io
        import tempfile
        from pathlib import Path
        from PIL import Image
        from m2tw_atlas import AttPatchSpec, pack_attachment_patches
        from m2tw_linter.texture_dedup import audit_mod_textures, dedup_mod_textures

        buf = io.BytesIO()
        Image.new("RGBA", (256, 256), (180, 140, 100, 255)).save(buf, format="PNG")
        raw = buf.getvalue()

        # Overlapping rects on the same source texture must union into 1 group
        res = pack_attachment_patches(
            [
                AttPatchSpec("w1", raw, (0.10, 0.10, 0.40, 0.40), label="w1"),
                AttPatchSpec("w2", raw, (0.20, 0.20, 0.50, 0.50), label="w2"),
            ],
            padding=4,
            merge_overlapping_rects=True,
        )
        self.assertEqual(res["input_patches"], 2)
        self.assertEqual(res["union_patches"], 1)
        self.assertEqual(res["unique_patches"], 1)
        r1 = res["uv_transforms"]["w1"]["rect_px"]
        r2 = res["uv_transforms"]["w2"]["rect_px"]
        # w2 starts 0.10*256 ≈ 25-26px after w1 inside the same union crop
        self.assertGreater(r2[0], r1[0])
        self.assertGreater(r2[1], r1[1])

        # Test audit_mod_textures + dedup_mod_textures on synthetic mod dir
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            tdir = root / "data" / "unit_models" / "textures"
            tdir.mkdir(parents=True)
            t_canon = "unit_models/textures/a.texture"
            t_dup = "unit_models/textures/a_dup.texture"
            t_orph = "unit_models/textures/orphan.texture"
            (root / "data" / t_canon).write_bytes(b"SAME_BYTES_123")
            (root / "data" / t_dup).write_bytes(b"SAME_BYTES_123")
            (root / "data" / t_orph).write_bytes(b"ORPHAN_999")
            pad = " " * 1020
            mdb = (
                f"22 serialization::archive 3 0 0 0 0 1 0 0 "
                f"4 test 1 1 0 0 15 unit_models/a.m 121 "
                f"1 0 0 1 p {len(t_canon)} {t_canon} {len(t_dup)} {t_dup} 1 s "
                f"0 0 0 1 0 0 4 None 10 MTW2_Spear 0 "
                f"1 14 fs_test_shield 0 "
                f"0 0 16 -0.09 0 0 -0.35 0.8 0.6{pad}"
            )
            (root / "data" / "unit_models" / "battle_models.modeldb").write_bytes(mdb.encode("ascii"))
            aud = audit_mod_textures(root)
            self.assertEqual(len(aud["orphans"]), 1)
            self.assertEqual(len(aud["duplicate_groups"]), 1)
            done = dedup_mod_textures(root)
            self.assertEqual(done["rewritten_refs"], 1)
            self.assertFalse((root / "data" / t_dup).exists())
            self.assertFalse((root / "data" / t_orph).exists())
            self.assertTrue((root / "data" / t_canon).exists())


if __name__ == "__main__":
    unittest.main()
