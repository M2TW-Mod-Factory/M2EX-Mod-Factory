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


if __name__ == "__main__":
    unittest.main()
