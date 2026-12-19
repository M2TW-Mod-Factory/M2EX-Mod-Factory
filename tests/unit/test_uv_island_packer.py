"""Unit tests for slot-aware connected UV-island dissection and atlas packing."""

import unittest

from PIL import Image

from m2tw_atlas import (
    composite_island_atlas,
    extract_uv_islands,
    find_shared_vertices,
    has_wrapped_uv,
    pack_uv_islands,
    transform_island_uv_dx,
)


class TestUVIslandPacker(unittest.TestCase):
    def test_extracts_separate_connected_islands(self) -> None:
        # Two disjoint triangles in a 128x128 texture
        uvs = [
            0.05, 0.05, 0.20, 0.05, 0.12, 0.20,  # island 1
            0.60, 0.60, 0.85, 0.60, 0.72, 0.85,  # island 2
        ]
        indices = [0, 1, 2, 3, 4, 5]
        islands = extract_uv_islands(uvs, indices, 128, 128, pad_px=2, slot=0, group="body")
        self.assertEqual(len(islands), 2)
        for isl in islands:
            self.assertEqual(isl.group, "body")
            self.assertGreater(isl.width, 0)
            self.assertGreater(isl.height, 0)

    def test_pack_is_strictly_non_overlapping(self) -> None:
        uvs = [
            0.05, 0.05, 0.40, 0.05, 0.22, 0.40,
            0.55, 0.55, 0.90, 0.55, 0.72, 0.90,
        ]
        islands = extract_uv_islands(uvs, [0, 1, 2, 3, 4, 5], 128, 128, pad_px=2)
        packed = pack_uv_islands(islands, atlas_width=128, margin=2, force_pow2=True)
        rects = [p["dst_rect"] for p in packed["placements"]]
        self.assertEqual(len(rects), 2)
        r0, r1 = rects[0], rects[1]
        overlap = not (r0[2] <= r1[0] or r1[2] <= r0[0] or r0[3] <= r1[1] or r1[3] <= r0[1])
        self.assertFalse(overlap)

    def test_dual_layer_diffuse_and_normal_compositing_and_uv_bounds(self) -> None:
        diff_a = Image.new("RGBA", (128, 128), (40, 120, 220, 255))
        norm_a = Image.new("RGBA", (128, 128), (120, 130, 250, 255))
        diff_b = Image.new("RGBA", (128, 128), (220, 60, 40, 255))
        norm_b = Image.new("RGBA", (128, 128), (135, 122, 248, 255))

        res = composite_island_atlas(
            [
                {
                    "group": "body",
                    "slot": 0,
                    "uvs": [0.1, 0.1, 0.4, 0.1, 0.25, 0.4],
                    "indices": [0, 1, 2],
                    "diffuse": diff_a,
                    "normal": norm_a,
                },
                {
                    "group": "head0",
                    "slot": 1,
                    "uvs": [0.6, 0.6, 0.85, 0.6, 0.72, 0.85],
                    "indices": [0, 1, 2],
                    "diffuse": diff_b,
                    "normal": norm_b,
                },
            ],
            atlas_width=128,
            margin=2,
            pad_px=2,
            force_pow2=True,
        )
        aw, ah = res["atlas_size"]
        self.assertEqual(res["island_count"], 2)
        self.assertIsNotNone(res["normal_atlas"])
        self.assertEqual(res["diffuse_atlas"].size, (aw, ah))
        self.assertEqual(res["normal_atlas"].size, (aw, ah))
        for isl in res["islands"]:
            r = isl["dst_rect"]
            for nu, nv in isl["uv_map"].values():
                px = nu * (aw - 1)
                py = nv * (ah - 1)
                self.assertGreaterEqual(px, r[0] - 0.5)
                self.assertLessEqual(px, r[2] + 0.5)
                self.assertGreaterEqual(py, r[1] - 0.5)
                self.assertLessEqual(py, r[3] + 0.5)

    def test_transform_island_uv_dx_identity(self) -> None:
        nu, nv = transform_island_uv_dx(0.25, 0.5, (0, 0, 100, 100), (100, 100), (0, 0), (100, 100))
        self.assertAlmostEqual(nu, 0.25, places=4)
        self.assertAlmostEqual(nv, 0.5, places=4)

    def test_strict_boundary_guards(self) -> None:
        # Shared vertex detection
        self.assertEqual(find_shared_vertices([0, 1, 2], [2, 3, 4]), [2])
        # Wrapped UV rejection (strict=True) and skip (strict=False)
        wrap_uvs = [0.1, 0.1, 1.4, 0.1, 0.5, 0.5]
        self.assertTrue(has_wrapped_uv(wrap_uvs, [0, 1, 2]))
        diff = Image.new("RGBA", (64, 64), (100, 100, 100, 255))
        with self.assertRaises(ValueError):
            composite_island_atlas(
                [{"group": "mail", "uvs": wrap_uvs, "indices": [0, 1, 2], "diffuse": diff}],
                strict=True,
            )
        non_strict = composite_island_atlas(
            [
                {"group": "mail", "uvs": wrap_uvs, "indices": [0, 1, 2], "diffuse": diff},
                {"group": "head", "uvs": [0.1, 0.1, 0.3, 0.1, 0.2, 0.3], "indices": [0, 1, 2], "diffuse": diff},
            ],
            strict=False,
        )
        self.assertEqual(non_strict["skipped_groups"], [{"group": "mail", "reason": "wrapped_uv"}])
        self.assertEqual(non_strict["island_count"], 1)

        # Mismatched normal map dimension rejected in strict mode
        bad_norm = Image.new("RGBA", (32, 32), (128, 128, 255, 255))
        with self.assertRaises(ValueError):
            composite_island_atlas(
                [{"group": "body", "uvs": [0.1, 0.1, 0.3, 0.1, 0.2, 0.3], "indices": [0, 1, 2], "diffuse": diff, "normal": bad_norm}],
                strict=True,
            )

        # Oversized atlas guard
        islands = extract_uv_islands([0.05, 0.05, 0.95, 0.05, 0.5, 0.95], [0, 1, 2], 128, 128, pad_px=2)
        with self.assertRaises(ValueError):
            pack_uv_islands(islands, atlas_width=64, max_atlas_size=64, force_pow2=True)


if __name__ == "__main__":
    unittest.main()
