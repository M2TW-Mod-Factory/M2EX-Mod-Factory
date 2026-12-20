"""Unit tests for slot-aware connected UV-island dissection and atlas packing."""

import unittest

from PIL import Image

from m2tw_atlas import (
    composite_attachment_atlas,
    composite_island_atlas,
    dissect_attachment_patch,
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

    def test_composite_attachment_atlas_groups_uv_overrides_and_guards_shared_verts(self) -> None:
        musket_diff = Image.new("RGBA", (128, 128), (90, 70, 50, 255))
        musket_norm = Image.new("RGBA", (128, 128), (128, 128, 255, 255))
        axe_diff = Image.new("RGBA", (128, 128), (180, 180, 190, 255))
        axe_norm = Image.new("RGBA", (128, 128), (120, 136, 250, 255))

        res = composite_attachment_atlas(
            [
                {
                    "source_id": "A",
                    "role": "secondary_axe",
                    "group": "secondaryactive0",
                    "uvs": [0.1, 0.1, 0.35, 0.1, 0.22, 0.35],
                    "indices": [0, 1, 2],
                    "diffuse": axe_diff,
                    "normal": axe_norm,
                },
                {
                    "source_id": "B",
                    "role": "primary_musket",
                    "group": "primaryactive0",
                    "uvs": [0.55, 0.55, 0.85, 0.55, 0.70, 0.85],
                    "indices": [0, 1, 2],
                    "diffuse": musket_diff,
                    "normal": musket_norm,
                },
            ],
            atlas_width=128,
            margin=2,
            pad_px=2,
            force_pow2=True,
        )
        self.assertEqual(res["roles"], ["secondary_axe", "primary_musket"])
        self.assertEqual(set(res["uv_overrides"].keys()), {"A", "B"})
        self.assertEqual(set(res["uv_overrides"]["A"].keys()), {0, 1, 2})
        self.assertEqual(set(res["uv_overrides"]["B"].keys()), {0, 1, 2})
        self.assertTrue(all(isl["slot"] == 1 for isl in res["islands"]))
        self.assertIsNotNone(res["normal_atlas"])

        # Shared vertex between two attachment entries in the same source must fail in strict mode
        with self.assertRaises(ValueError):
            composite_attachment_atlas(
                [
                    {
                        "source_id": "A",
                        "group": "primaryactive0",
                        "uvs": [0.1, 0.1, 0.3, 0.1, 0.2, 0.3, 0.4, 0.4, 0.5, 0.5],
                        "indices": [0, 1, 2],
                        "diffuse": axe_diff,
                    },
                    {
                        "source_id": "A",
                        "group": "secondaryactive0",
                        "uvs": [0.1, 0.1, 0.3, 0.1, 0.2, 0.3, 0.4, 0.4, 0.5, 0.5],
                        "indices": [2, 3, 4],
                        "diffuse": axe_diff,
                    },
                ],
                strict=True,
            )

    def test_dissect_attachment_patch_shrinks_unused_area(self) -> None:
        sheet_diff = Image.new("RGBA", (512, 512), (20, 20, 20, 255))
        sheet_norm = Image.new("RGBA", (512, 512), (128, 128, 255, 255))
        # Weapon only occupies a small corner [0.05..0.15, 0.05..0.15]
        uvs = [0.05, 0.05, 0.15, 0.05, 0.10, 0.15]
        patch = dissect_attachment_patch(
            uvs,
            [0, 1, 2],
            sheet_diff,
            normal=sheet_norm,
            group="sword_01",
            pad_px=2,
            margin=2,
            force_pow2=False,
        )
        pw, ph = patch["patch_size"]
        self.assertLess(pw, 128)
        self.assertLess(ph, 128)
        self.assertGreater(patch["savings_ratio"], 0.90)
        self.assertEqual(patch["diffuse_patch"].size, (pw, ph))
        self.assertEqual(patch["normal_patch"].size, (pw, ph))
        self.assertEqual(set(patch["uv_map"].keys()), {0, 1, 2})


if __name__ == "__main__":
    unittest.main()
