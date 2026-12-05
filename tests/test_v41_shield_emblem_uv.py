"""Unit tests for Shield Emblem UV Fitting, UV Island Overlap Detection, and emblem_api router."""

from __future__ import annotations

import base64
import io
import struct
from types import SimpleNamespace
import unittest

from fastapi import FastAPI
from PIL import Image

try:
    import httpx  # noqa: F401
    from fastapi.testclient import TestClient
except Exception:  # pragma: no cover
    TestClient = None  # type: ignore[assignment]

from m2tw_atlas.emblem_uv import detect_uv_overlaps, fit_emblem_to_texture
from m2tw_atlas.reskin import DEFAULT_M2TW_TEX_HEADER, decode_texture_bytes, encode_image_to_m2tw_texture
from shells.web.emblem_api import EmblemFitReq, UvCheckReq, api_fit_emblem, api_uv_check_post, router as emblem_router


def _make_quad_geom(rects: dict[str, tuple[float, float, float, float]]) -> dict:
    """Build a synthetic `extract_mesh_geometry_bytes`-shaped dict with one quad (2 tris) per group."""
    uvs: list[float] = []
    groups: dict[str, list[dict]] = {}
    vi = 0
    for gname, (u0, v0, u1, v1) in rects.items():
        uvs.extend([u0, v0, u1, v0, u1, v1, u0, v1])
        groups[gname] = [{
            "name": f"{gname}_01",
            "tri_count": 2,
            "indices": [vi, vi + 1, vi + 2, vi, vi + 2, vi + 3],
        }]
        vi += 4
    return {
        "valid": True,
        "vertex_count": vi,
        "has_uvs": True,
        "uvs": uvs,
        "groups": groups,
    }


def _png_bytes(color: tuple[int, int, int, int], size: tuple[int, int] = (32, 32)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGBA", size, color).save(buf, format="PNG")
    return buf.getvalue()


class TestV41ShieldEmblemUV(unittest.TestCase):
    def test_detect_uv_overlaps_catches_head_and_shield_collision(self) -> None:
        geom = _make_quad_geom({
            "shield0": (0.10, 0.10, 0.40, 0.40),
            "head": (0.25, 0.25, 0.55, 0.55),
            "body": (0.60, 0.60, 0.95, 0.95),
        })
        res = detect_uv_overlaps(geom, target_group="shield0")
        self.assertTrue(res["has_overlap"])
        self.assertFalse(res["safe_for_emblem"])
        self.assertEqual(res["target_group"], "shield0")
        self.assertEqual(res["target_uv_box"], [0.1, 0.1, 0.4, 0.4])
        self.assertEqual(len(res["overlapping_groups"]), 1)
        hit = res["overlapping_groups"][0]
        self.assertEqual(hit["group"], "head")
        self.assertGreater(hit["overlapping_triangles"], 0)
        self.assertGreater(hit["bbox_overlap_ratio"], 0.0)
        self.assertTrue(any("head" in w for w in res["warnings"]))

    def test_non_overlapping_shield_uv_template_passes(self) -> None:
        geom = _make_quad_geom({
            "shield0": (0.02, 0.02, 0.30, 0.30),
            "head": (0.35, 0.02, 0.60, 0.30),
            "helmet": (0.65, 0.02, 0.95, 0.30),
            "arms": (0.02, 0.35, 0.45, 0.65),
            "body": (0.50, 0.35, 0.98, 0.98),
        })
        res = detect_uv_overlaps(geom, target_group="shield0")
        self.assertFalse(res["has_overlap"])
        self.assertTrue(res["safe_for_emblem"])
        self.assertEqual(res["overlapping_groups"], [])
        self.assertEqual(res["warnings"], [])
        self.assertEqual(set(res["group_uv_boxes"].keys()), {"shield0", "head", "helmet", "arms", "body"})

    def test_touching_edges_do_not_false_positive(self) -> None:
        geom = _make_quad_geom({
            "shield0": (0.0, 0.0, 0.5, 0.5),
            "body": (0.5, 0.0, 1.0, 0.5),
        })
        res = detect_uv_overlaps(geom, target_group="shield0")
        self.assertFalse(res["has_overlap"])
        self.assertTrue(res["safe_for_emblem"])

    def test_missing_target_group_returns_warning(self) -> None:
        geom = _make_quad_geom({"body": (0.1, 0.1, 0.9, 0.9)})
        res = detect_uv_overlaps(geom, target_group="shield0")
        self.assertFalse(res["has_overlap"])
        self.assertFalse(res["safe_for_emblem"])
        self.assertIsNone(res["target_uv_box"])
        self.assertTrue(res["warnings"])

    def test_fit_emblem_to_texture_preserves_header_and_dxt5(self) -> None:
        base_img = Image.new("RGBA", (128, 128), (30, 60, 120, 255))
        # Custom 48-byte header with distinct sentinel at int[2] to verify preservation
        hdr_ints = list(struct.unpack("<12I", DEFAULT_M2TW_TEX_HEADER))
        hdr_ints[2] = 0x12345678
        custom_hdr = struct.pack("<12I", *hdr_ints)
        base_tex = encode_image_to_m2tw_texture(base_img, header_48=custom_hdr)

        emblem_png = _png_bytes((240, 200, 40, 255), size=(32, 32))
        out_tex = fit_emblem_to_texture(
            base_tex,
            emblem_png,
            uv_box=(0.25, 0.25, 0.75, 0.75),
            opacity=1.0,
        )

        # Verify 48-byte M2TW header & DXT5 FourCC
        dds_idx = out_tex.find(b"DDS ")
        self.assertEqual(dds_idx, 48)
        out_ints = struct.unpack("<12I", out_tex[:48])
        self.assertEqual(out_ints[2], 0x12345678)
        self.assertEqual(out_ints[11], 128)
        self.assertEqual(out_tex[48 + 84 : 48 + 88], b"DXT5")

        # Verify pixels inside uv_box changed to yellow-ish, outside stayed blue-ish
        dec_img, dec_hdr = decode_texture_bytes(out_tex)
        self.assertEqual(dec_img.size, (128, 128))
        self.assertEqual(len(dec_hdr or b""), 48)
        center_px = dec_img.getpixel((64, 64))
        corner_px = dec_img.getpixel((4, 4))
        self.assertGreater(center_px[0], 180)
        self.assertGreater(center_px[1], 150)
        self.assertLess(corner_px[0], 60)
        self.assertGreater(corner_px[2], 90)

    def test_fit_emblem_opacity_and_invalid_box(self) -> None:
        base_tex = encode_image_to_m2tw_texture(Image.new("RGBA", (64, 64), (20, 20, 20, 255)))
        emblem_png = _png_bytes((220, 20, 20, 255), size=(32, 32))

        half_tex = fit_emblem_to_texture(base_tex, emblem_png, uv_box=(0.0, 0.0, 0.5, 0.5), opacity=0.5)
        dec_img, _ = decode_texture_bytes(half_tex)
        px = dec_img.getpixel((16, 16))
        # ~50% blend of (20,20,20) and (220,20,20) -> R around 120
        self.assertTrue(95 <= px[0] <= 145)

        with self.assertRaises(ValueError):
            fit_emblem_to_texture(base_tex, emblem_png, uv_box=(0.5, 0.5, 0.2, 0.8))

    def test_emblem_api_router_endpoints(self) -> None:
        geom = _make_quad_geom({
            "shield0": (0.05, 0.05, 0.35, 0.35),
            "head": (0.20, 0.20, 0.50, 0.50),
        })
        base_tex = encode_image_to_m2tw_texture(Image.new("RGBA", (64, 64), (40, 40, 80, 255)))
        emblem_png = _png_bytes((250, 250, 250, 255), size=(16, 16))
        fit_payload = {
            "base_tex_b64": base64.b64encode(base_tex).decode("ascii"),
            "emblem_png_b64": base64.b64encode(emblem_png).decode("ascii"),
            "uv_box": [0.25, 0.25, 0.75, 0.75],
            "opacity": 0.9,
        }

        if TestClient is not None:
            app = FastAPI()
            app.include_router(emblem_router)
            client = TestClient(app)

            r_chk = client.post("/api/emblem/uv-check", json={"geom": geom, "target_group": "shield0"})
            self.assertEqual(r_chk.status_code, 200)
            body = r_chk.json()

            r_fit = client.post("/api/emblem/fit", json=fit_payload)
            self.assertEqual(r_fit.status_code, 200)
            fit_data = r_fit.json()
        else:
            req = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(config_path=None)))
            body = api_uv_check_post(req, UvCheckReq(geom=geom, target_group="shield0"))
            fit_data = api_fit_emblem(req, EmblemFitReq(**fit_payload))

        self.assertTrue(body["has_overlap"])
        self.assertEqual(body["overlapping_groups"][0]["group"], "head")
        self.assertTrue(fit_data["ok"])
        self.assertTrue(fit_data["has_m2_header"])
        self.assertTrue(fit_data["has_dxt5"])
        self.assertEqual((fit_data["width"], fit_data["height"]), (64, 64))
        decoded_tex = base64.b64decode(fit_data["texture_b64"])
        self.assertEqual(decoded_tex.find(b"DDS "), 48)
        self.assertEqual(decoded_tex[48 + 84 : 48 + 88], b"DXT5")


if __name__ == "__main__":
    unittest.main()
