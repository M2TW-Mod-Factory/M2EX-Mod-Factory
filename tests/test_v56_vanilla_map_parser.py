import io
import unittest
from pathlib import Path

from types import SimpleNamespace
from PIL import Image

from m2tw_core.config import FactoryConfig
from m2tw_studio.campaign_service import (
    _normalize_rgb,
    parse_map_regions_tga,
    render_map_regions_png,
    seed_campaign_workspace,
)
from shells.web.campaign_api import api_campaign_workspace_map_png


class TestVanillaMapParser(unittest.TestCase):
    def test_normalize_rgb_formats(self) -> None:
        self.assertEqual(_normalize_rgb({"r": 33, "g": 131, "b": 128}), [33, 131, 128])
        self.assertEqual(_normalize_rgb([10, 20, 30]), [10, 20, 30])
        self.assertEqual(len(_normalize_rgb(None, 3)), 3)

    def test_parse_synthetic_map_regions_tga(self) -> None:
        im = Image.new("RGB", (100, 50), (41, 140, 233))
        for y in range(5, 15):
            for x in range(10, 30):
                im.putpixel((x, y), (200, 40, 40))
        for y in range(25, 45):
            for x in range(60, 80):
                im.putpixel((x, y), (40, 90, 200))
        buf = io.BytesIO()
        im.save(buf, format="TGA")

        docs = [
            {"record_key": "london_province", "doc": {"rgb": {"r": 200, "g": 40, "b": 40}}},
            {"record_key": "paris_province", "doc": {"rgb": [40, 90, 200]}},
        ]
        parsed = parse_map_regions_tga(buf.getvalue(), docs)
        self.assertEqual(parsed["width"], 100)
        self.assertEqual(parsed["height"], 50)
        self.assertEqual(parsed["regions"]["london_province"]["pixel_count"], 200)
        self.assertAlmostEqual(parsed["regions"]["london_province"]["x"], 19.5, places=1)
        self.assertAlmostEqual(parsed["regions"]["london_province"]["y"], 19.0, places=1)
        self.assertEqual(parsed["regions"]["paris_province"]["pixel_count"], 400)

    def test_live_vanilla_map_parse_and_png_if_present(self) -> None:
        cfg = FactoryConfig.default()
        if not (cfg.data_vault / "db" / "factory.db").is_file():
            self.skipTest("factory.db not present on disk")
        ws = seed_campaign_workspace(cfg, base_mod_id="vanilla@m2tw")
        self.assertGreaterEqual(len(ws["regions"]), 112)
        self.assertIsNotNone(ws.get("map_meta"))
        self.assertEqual(ws["map_meta"]["matched_regions"], 112)
        png = render_map_regions_png(cfg, mod_id="vanilla@m2tw", scale=2)
        self.assertIsNotNone(png)
        self.assertTrue(png.startswith(b"\x89PNG"))

        req = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(cfg=cfg)))
        resp = api_campaign_workspace_map_png(req, mod_id="vanilla@m2tw", scale=2)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.media_type, "image/png")
        self.assertTrue(resp.body.startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
