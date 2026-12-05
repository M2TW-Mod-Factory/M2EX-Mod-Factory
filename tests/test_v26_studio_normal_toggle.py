"""Tests for Paperdoll Studio Vanilla vs Enhanced Normal toggle & `/api/texture/{sha256}.png?upgrade_normal=true`."""

from __future__ import annotations

import hashlib
import io
import json
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from PIL import Image

try:
    import httpx  # noqa: F401
    from fastapi.testclient import TestClient
except Exception:  # pragma: no cover - fallback when httpx is not installed
    TestClient = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parents[1]
for pkg in ("m2tw-core", "m2tw-indexer", "m2tw-atlas", "m2tw-studio", "m2tw-linter"):
    p = str(ROOT / "packages" / pkg)
    if p not in sys.path:
        sys.path.insert(0, p)
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from m2tw_atlas.reskin import encode_image_to_m2tw_texture
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from shells.web.api import create_app


class _FallbackResponse:
    def __init__(self, status_code: int, headers: dict[str, str], content: bytes) -> None:
        self.status_code = status_code
        self.headers = headers
        self.content = content


class _FallbackClient:
    """Synchronous FastAPI route-table client when `httpx` is unavailable."""

    def __init__(self, app: FastAPI) -> None:
        self.app = app

    def get(self, url: str) -> _FallbackResponse:
        from starlette.routing import Match

        parsed = urllib.parse.urlsplit(url)
        raw_qs = urllib.parse.parse_qs(parsed.query)
        for route in self.app.routes:
            if not hasattr(route, "endpoint"):
                continue
            scope = {"type": "http", "method": "GET", "path": parsed.path, "headers": []}
            match, child_scope = route.matches(scope)
            if match != Match.FULL:
                continue
            kwargs: dict = dict(child_scope.get("path_params") or {})
            dep = getattr(route, "dependant", None)
            if dep:
                for qp in dep.query_params:
                    if qp.name in raw_qs:
                        val = raw_qs[qp.name][-1]
                        ann = getattr(qp.field_info, "annotation", None)
                        if ann is bool:
                            kwargs[qp.name] = val.lower() in {"1", "true", "yes", "on"}
                        elif ann is int:
                            kwargs[qp.name] = int(val)
                        else:
                            kwargs[qp.name] = val
                    else:
                        kwargs[qp.name] = qp.field_info.default
            try:
                res = route.endpoint(**kwargs)
            except HTTPException as exc:
                return _FallbackResponse(exc.status_code, {"content-type": "application/json"}, json.dumps({"detail": exc.detail}).encode("utf-8"))
            if isinstance(res, Response):
                return _FallbackResponse(res.status_code, {"content-type": res.media_type or "application/octet-stream"}, bytes(res.body))
            return _FallbackResponse(200, {"content-type": "application/json"}, json.dumps(res).encode("utf-8"))
        return _FallbackResponse(404, {"content-type": "application/json"}, b'{"detail":"Not Found"}')


class TestV26StudioNormalToggle(unittest.TestCase):
    def test_api_texture_upgrade_normal_query_param(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            cfg = FactoryConfig.default(dev_root=tpath)
            cfg_path = tpath / "factory.config.json"
            cfg_path.write_text(
                json.dumps(
                    {
                        "paths": {
                            "factory_root": str(cfg.factory_root),
                            "data_vault": str(cfg.data_vault),
                            "media_vault": str(cfg.media_vault),
                            "projects_dir": str(cfg.projects_dir),
                            "inbox_dir": str(cfg.inbox_dir),
                        }
                    }
                ),
                encoding="utf-8",
            )

            norm_bytes = encode_image_to_m2tw_texture(
                Image.new("RGBA", (64, 64), (150, 128, 230, 100))
            )
            sha = hashlib.sha256(norm_bytes).hexdigest()
            obj_p = object_path(cfg.media_objects_dir, sha)
            obj_p.parent.mkdir(parents=True, exist_ok=True)
            obj_p.write_bytes(norm_bytes)

            app = create_app(str(cfg_path))
            client = TestClient(app) if TestClient is not None else _FallbackClient(app)

            res_vanilla = client.get(
                f"/api/texture/{sha}.png?tier=orig&max_px=128&keep_alpha=true&upgrade_normal=false"
            )
            self.assertEqual(res_vanilla.status_code, 200)
            self.assertEqual(res_vanilla.headers.get("content-type"), "image/png")

            res_enhanced = client.get(
                f"/api/texture/{sha}.png?tier=orig&max_px=128&keep_alpha=true&upgrade_normal=true"
            )
            self.assertEqual(res_enhanced.status_code, 200)
            self.assertEqual(res_enhanced.headers.get("content-type"), "image/png")

            im_v = Image.open(io.BytesIO(res_vanilla.content)).convert("RGBA")
            im_e = Image.open(io.BytesIO(res_enhanced.content)).convert("RGBA")
            vr, vg, vb, va = im_v.getpixel((32, 32))
            er, eg, eb, ea = im_e.getpixel((32, 32))

            # Enhanced normal boosts XY slope deviation from 128 and boosts specular alpha
            self.assertGreater(abs(er - 128), abs(vr - 128))
            self.assertGreater(ea, va)
            # Re-normalized RGB unit vector
            nx = (er / 255.0) * 2.0 - 1.0
            ny = (eg / 255.0) * 2.0 - 1.0
            nz = (eb / 255.0) * 2.0 - 1.0
            mag = (nx * nx + ny * ny + nz * nz) ** 0.5
            self.assertAlmostEqual(mag, 1.0, delta=0.06)

            # keep_alpha=false with upgrade_normal=true returns RGB PNG
            res_rgb = client.get(
                f"/api/texture/{sha}.png?tier=orig&max_px=128&keep_alpha=false&upgrade_normal=true"
            )
            self.assertEqual(res_rgb.status_code, 200)
            im_rgb = Image.open(io.BytesIO(res_rgb.content))
            self.assertEqual(im_rgb.mode, "RGB")

    def test_composer_html_has_studio_toggle_and_shader_modes(self) -> None:
        html_path = ROOT / "shells" / "web" / "static" / "composer.html"
        html = html_path.read_text(encoding="utf-8")
        self.assertIn("原版材質 (Vanilla)", html)
        self.assertIn("法線強化 (Enhanced)", html)
        self.assertIn("setStudioRenderMode", html)
        self.assertIn("upgrade_normal=", html)
        self.assertIn("texNorm", html)
        self.assertIn("texAttNorm", html)
        self.assertIn("texMountNorm", html)
        self.assertIn("uStudioMode", html)
        self.assertIn("acesFilmic", html)


if __name__ == "__main__":
    unittest.main()
