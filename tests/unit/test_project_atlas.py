"""Unit tests for project-level AttachmentSets mega-atlas packer and DDS encoder."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from orchestrator.project_atlas import (
    compile_attachment_recipe_json,
    encode_m2tw_texture_bytes,
    pack_project_attachment_atlases,
)


class TestProjectAtlas(unittest.TestCase):
    def test_encode_m2tw_texture_dxt_compression_ratios(self) -> None:
        img = Image.new("RGBA", (128, 128), (120, 80, 60, 255))
        raw_rgba = encode_m2tw_texture_bytes(img, compression="RGBA8")
        raw_dxt5 = encode_m2tw_texture_bytes(img, compression="DXT5")
        raw_dxt1 = encode_m2tw_texture_bytes(img, compression="DXT1")
        for blob in (raw_rgba, raw_dxt5, raw_dxt1):
            self.assertEqual(blob[48:52], b"DDS ")
        self.assertLess(len(raw_dxt5), len(raw_rgba) // 3)
        self.assertLess(len(raw_dxt1), len(raw_dxt5))

    def test_dedup_and_overflow_spill_to_second_atlas(self) -> None:
        diff_a = Image.new("RGBA", (128, 128), (200, 60, 40, 255))
        diff_b = Image.new("RGBA", (128, 128), (40, 140, 220, 255))
        norm = Image.new("RGBA", (128, 128), (128, 128, 255, 255))
        # Each item fills ~70x70 px inside a max 128x128 atlas -> forces spill to 2 atlases
        big_uvs = [0.1, 0.1, 0.75, 0.1, 0.4, 0.75]
        items = [
            {"item_id": "wpn_a", "diffuse": diff_a, "normal": norm, "uvs": big_uvs, "indices": [0, 1, 2]},
            {"item_id": "wpn_a", "diffuse": diff_a, "normal": norm, "uvs": big_uvs, "indices": [0, 1, 2]},  # duplicate
            {"item_id": "wpn_b", "diffuse": diff_b, "normal": norm, "uvs": big_uvs, "indices": [0, 1, 2]},
        ]
        res = pack_project_attachment_atlases(
            items,
            atlas_prefix="test_att",
            atlas_width=128,
            max_atlas_size=128,
            compression="DXT5",
        )
        self.assertEqual(res["unique_items_packed"], 2)
        self.assertEqual(res["atlas_count"], 2)
        self.assertEqual(res["item_bindings"]["wpn_a"]["atlas_name"], "test_att_01")
        self.assertEqual(res["item_bindings"]["wpn_b"]["atlas_name"], "test_att_02")

    def test_compile_attachment_recipe_json_end_to_end(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            diff_p = root / "wpn.png"
            norm_p = root / "wpn_n.png"
            Image.new("RGBA", (128, 128), (90, 90, 100, 255)).save(diff_p)
            Image.new("RGBA", (128, 128), (128, 128, 255, 255)).save(norm_p)
            recipe_p = root / "recipe.json"
            recipe_p.write_text(
                json.dumps(
                    {
                        "atlas_prefix": "proj_att",
                        "items": [
                            {
                                "item_id": "dlv::musket",
                                "group": "primaryactive0",
                                "diffuse_path": diff_p.name,
                                "normal_path": norm_p.name,
                                "uvs": [0.1, 0.1, 0.4, 0.1, 0.25, 0.4],
                                "indices": [0, 1, 2],
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            out_dir = root / "out"
            res = compile_attachment_recipe_json(recipe_p, out_dir, compression="DXT1", atlas_width=128, max_atlas_size=256)
            self.assertTrue(res["ok"])
            self.assertEqual(res["atlas_count"], 1)
            self.assertTrue((out_dir / "proj_att_01_diff.texture").exists())
            self.assertTrue((out_dir / "proj_att_01_norm.texture").exists())
            self.assertTrue((out_dir / "attachment_atlas_manifest.json").exists())


if __name__ == "__main__":
    unittest.main()
