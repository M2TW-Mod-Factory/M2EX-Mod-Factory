import io
import unittest
from PIL import Image, ImageChops, ImageStat

from m2tw_atlas.faction_palette import (
    apply_faction_patch,
    decompose_faction_patches,
    decompose_faction_textures,
    synthesize_faction_texture,
)


class TestFactionTexturePalette(unittest.TestCase):
    def test_single_faction_stays_untouched(self) -> None:
        im = Image.new("RGB", (32, 32), (100, 120, 140))
        res = decompose_faction_textures({"england": im})
        self.assertEqual(res["mode"], "single")
        self.assertIsNone(res["base_template_png_bytes"])
        self.assertIsNone(res["mask_png_bytes"])
        self.assertEqual(res["color_map"], {})

    def test_multi_faction_dedup_and_resynthesis(self) -> None:
        def make_unit(cloth_rgb: tuple[int, int, int]) -> Image.Image:
            im = Image.new("RGB", (64, 64), (110, 110, 110))
            for y in range(16, 48):
                for x in range(16, 48):
                    shade = 0.85 if (y % 4 == 0) else 1.0
                    im.putpixel((x, y), tuple(int(c * shade) for c in cloth_rgb))
            return im

        res = decompose_faction_textures({
            "england": make_unit((180, 40, 40)),
            "france": make_unit((40, 90, 185)),
            "hre": make_unit((200, 175, 50)),
        })
        self.assertEqual(res["mode"], "palette_dedup")
        self.assertEqual(res["stats"]["faction_count"], 3)
        self.assertAlmostEqual(res["stats"]["mask_coverage_pct"], 25.0, places=1)
        self.assertIn("france", res["color_map"])

        # Reconstruct france and verify very low error
        rebuilt_png = synthesize_faction_texture(
            res["base_template_png_bytes"],
            res["mask_png_bytes"],
            res["color_map"]["france"]["hex"],
        )
        rebuilt_im = Image.open(io.BytesIO(rebuilt_png)).convert("RGB")
        gt_france = make_unit((40, 90, 185))
        err = ImageStat.Stat(ImageChops.difference(gt_france, rebuilt_im)).mean
        self.assertLess(max(err), 3.0)

    def test_lossless_patch_dedup_when_color_and_emblem_both_differ(self) -> None:
        # Shared armor background, different surcoat color + distinct emblem shape per faction
        def make_knight(bg_col: tuple[int, int, int], emblem_col: tuple[int, int, int], cross: bool) -> Image.Image:
            im = Image.new("RGB", (64, 64), (105, 105, 105))
            for y in range(20, 44):
                for x in range(20, 44):
                    im.putpixel((x, y), bg_col)
            if cross:
                for i in range(24, 40):
                    im.putpixel((i, 32), emblem_col)
                    im.putpixel((32, i), emblem_col)
            else:
                for y in range(28, 36):
                    for x in range(28, 36):
                        im.putpixel((x, y), emblem_col)
            return im

        eng = make_knight((180, 30, 30), (235, 200, 60), cross=True)
        fra = make_knight((35, 75, 175), (240, 220, 90), cross=False)
        res = decompose_faction_patches({"england": eng, "france": fra})
        self.assertEqual(res["mode"], "patch_dedup")
        self.assertEqual(res["bbox"], [20, 20, 44, 44])
        self.assertEqual(res["stats"]["patch_size"], [24, 24])

        # Reconstruct france and verify 0.00 lossless error
        rebuilt_png = apply_faction_patch(res["base_png_bytes"], res["patches"]["france"], res["bbox"])
        rebuilt_im = Image.open(io.BytesIO(rebuilt_png)).convert("RGB")
        err = ImageStat.Stat(ImageChops.difference(fra, rebuilt_im)).mean
        self.assertEqual(err, [0.0, 0.0, 0.0])


if __name__ == "__main__":
    unittest.main()
