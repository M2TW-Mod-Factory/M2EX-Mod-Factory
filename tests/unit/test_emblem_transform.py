"""Unit tests for emblem rotation and mirror flip transforms in Texture Painter."""

from __future__ import annotations

import base64
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient
from PIL import Image

from m2tw_atlas.reskin import encode_image_to_m2tw_texture, stamp_emblem_on_texture_bytes
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from shells.web.api import create_app

REPO_ROOT = Path(__file__).resolve().parents[2]


def _make_base_texture_bytes(w: int = 64, h: int = 64) -> bytes:
    im = Image.new("RGBA", (w, h), (128, 128, 128, 255))
    return encode_image_to_m2tw_texture(im)


def _make_quadrant_emblem_png(w: int = 16, h: int = 16) -> bytes:
    """Create an asymmetric 4-quadrant emblem:
    top-left = red, top-right = green, bottom-left = blue, bottom-right = yellow.
    """
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = im.load()
    for y in range(h):
        for x in range(w):
            if y < h // 2 and x < w // 2:
                px[x, y] = (255, 0, 0, 255)
            elif y < h // 2 and x >= w // 2:
                px[x, y] = (0, 255, 0, 255)
            elif y >= h // 2 and x < w // 2:
                px[x, y] = (0, 0, 255, 255)
            else:
                px[x, y] = (255, 255, 0, 255)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return buf.getvalue()


class TestEmblemTransform(unittest.TestCase):
    def test_flip_x_and_flip_y(self) -> None:
        base_tex = _make_base_texture_bytes(32, 32)
        emb_png = _make_quadrant_emblem_png(16, 16)

        res_fx = stamp_emblem_on_texture_bytes(
            base_tex,
            emb_png,
            x=0,
            y=0,
            width=16,
            height=16,
            opacity=1.0,
            blend_shading=False,
            flip_x=True,
        )
        out_fx = Image.open(io.BytesIO(res_fx["png_bytes"])).convert("RGBA")
        # Top-left was red, after flip_x top-left should be green (from top-right)
        self.assertGreater(out_fx.getpixel((2, 2))[1], 200)
        self.assertLess(out_fx.getpixel((2, 2))[0], 50)
        # Top-right should be red
        self.assertGreater(out_fx.getpixel((13, 2))[0], 200)
        self.assertLess(out_fx.getpixel((13, 2))[1], 50)

        res_fy = stamp_emblem_on_texture_bytes(
            base_tex,
            emb_png,
            x=0,
            y=0,
            width=16,
            height=16,
            opacity=1.0,
            blend_shading=False,
            flip_y=True,
        )
        out_fy = Image.open(io.BytesIO(res_fy["png_bytes"])).convert("RGBA")
        # Top-left was red, after flip_y top-left should be blue (from bottom-left)
        self.assertGreater(out_fy.getpixel((2, 2))[2], 200)
        self.assertLess(out_fy.getpixel((2, 2))[0], 50)

    def test_rotate_90_clockwise_and_expand(self) -> None:
        base_tex = _make_base_texture_bytes(64, 64)
        # Rectangular emblem: 32x16
        emb_png = _make_quadrant_emblem_png(32, 16)

        # 90 deg clockwise: 32x16 becomes 16x32; with width=16, height=0 -> height=32
        res_rot = stamp_emblem_on_texture_bytes(
            base_tex,
            emb_png,
            x=4,
            y=4,
            width=16,
            height=0,
            opacity=1.0,
            blend_shading=False,
            rotate_deg=90.0,
        )
        self.assertEqual(res_rot["emblem_box"], [4, 4, 16, 32])
        out = Image.open(io.BytesIO(res_rot["png_bytes"])).convert("RGBA")
        # Under 90 deg clockwise rotation:
        # original top-left (red) moves to top-right
        r, g, b, _ = out.getpixel((4 + 13, 4 + 3))
        self.assertGreater(r, 200)
        self.assertLess(g, 50)
        self.assertLess(b, 50)
        # original top-right (green) moves to bottom-right
        r2, g2, b2, _ = out.getpixel((4 + 13, 4 + 28))
        self.assertGreater(g2, 200)
        self.assertLess(r2, 50)

    def test_flip_then_rotate_order(self) -> None:
        base_tex = _make_base_texture_bytes(32, 32)
        emb_png = _make_quadrant_emblem_png(16, 16)

        # flip_x swaps red(TL) <-> green(TR), blue(BL) <-> yellow(BR).
        # Then 90 deg clockwise moves TL(green) -> TR, TR(red) -> BR, BL(yellow) -> TL.
        res = stamp_emblem_on_texture_bytes(
            base_tex,
            emb_png,
            x=0,
            y=0,
            width=16,
            height=16,
            opacity=1.0,
            blend_shading=False,
            flip_x=True,
            rotate_deg=90.0,
        )
        out = Image.open(io.BytesIO(res["png_bytes"])).convert("RGBA")
        # Top-right should be green
        r, g, b, _ = out.getpixel((13, 2))
        self.assertGreater(g, 200)
        self.assertLess(r, 50)
        # Bottom-right should be red
        r2, g2, b2, _ = out.getpixel((13, 13))
        self.assertGreater(r2, 200)
        self.assertLess(g2, 50)

    def test_api_texture_stamp_emblem_accepts_transform_params(self) -> None:
        base_tex = _make_base_texture_bytes(32, 32)
        emb_png = _make_quadrant_emblem_png(16, 16)
        src_sha = hashlib.sha256(base_tex).hexdigest()

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg_file = tmp_path / "m2ex.config.json"
            cfg_file.write_text(
                json.dumps(
                    {
                        "schema": "m2ex-factory-config/v1",
                        "paths": {
                            "data_vault": "./data-vault",
                            "media_vault": "./media-vault",
                            "inbox": "./inbox",
                            "projects": "./projects",
                        },
                    }
                ),
                encoding="utf-8",
            )
            cfg = FactoryConfig.load(str(cfg_file))
            cfg.ensure_dirs()
            obj_file = object_path(cfg.media_objects_dir, src_sha)
            obj_file.parent.mkdir(parents=True, exist_ok=True)
            obj_file.write_bytes(base_tex)

            app = create_app(str(cfg_file))
            with TestClient(app) as client:
                resp = client.post(
                    "/api/texture/stamp-emblem",
                    json={
                        "source_sha256": src_sha,
                        "emblem_b64": base64.b64encode(emb_png).decode("ascii"),
                        "x": 0,
                        "y": 0,
                        "width": 16,
                        "height": 16,
                        "opacity": 1.0,
                        "blend_shading": False,
                        "rotate_deg": 90,
                        "flip_x": True,
                        "flip_y": False,
                    },
                )
                self.assertEqual(resp.status_code, 200, resp.text)
                data = resp.json()
                self.assertTrue(data["ok"])
                preview = Image.open(io.BytesIO(base64.b64decode(data["preview_png_b64"]))).convert("RGBA")
                r, g, _b, _a = preview.getpixel((13, 2))
                self.assertGreater(g, 200)
                self.assertLess(r, 50)

    def test_texture_painter_html_has_transform_controls(self) -> None:
        html = (REPO_ROOT / "shells" / "web" / "static" / "texture_painter.html").read_text(encoding="utf-8")
        for token in ("embRotRange", "embRot", "chkEmbFlipX", "chkEmbFlipY", "rotate_deg", "flip_x", "flip_y"):
            self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main()
