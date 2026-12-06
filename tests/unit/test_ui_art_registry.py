"""Tests for UI Art & Loading Screen SHA-256 registry, mod reconstruction, and Web API."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from m2tw_core.cas import sha256_file, store_object
from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb
from m2tw_indexer.ingest import ingest_mod
from orchestrator.mod_exporter import compile_full_mod_spec, export_full_mod_spec
from orchestrator.ui_art_registry import (
    apply_ui_art_overrides,
    build_ui_art_registry_from_index,
    classify_ui_art_category,
    reconstruct_ui_art_from_registry,
    summarize_ui_art_registry,
)
from shells.web.api import create_app

REPO_ROOT = Path(__file__).resolve().parents[2]

# Minimal valid 1x1 PNG bytes
_TINY_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x06\x00\x00\x00\x1f\x15c4\x00\x00\x00\rIDATx\x9cc`\x00\x02\x00"
    b"\x00\x05\x00\x01\x0d\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82"
)


def _make_cfg(tmp_path: Path) -> FactoryConfig:
    cfg = FactoryConfig(
        factory_root=REPO_ROOT,
        data_vault=tmp_path / "data_vault",
        media_vault=tmp_path / "media_vault",
        inbox_dir=tmp_path / "inbox",
        projects_dir=tmp_path / "projects",
        game_root=tmp_path / "game",
    )
    cfg.ensure_dirs()
    return cfg


def _seed_sample_mod(tmp_path: Path, cfg: FactoryConfig) -> tuple[Path, dict[str, str]]:
    mod_dir = tmp_path / "sample_mod"
    files = {
        "data/loading_screen/loading_01.tga": b"TGA_LOADING_VANILLA_1",
        "data/menu/main_bg.dds": b"DDS_MENU_VANILLA_1",
        "data/ui/shared/faction_crest.tga": b"TGA_UI_ICON_VANILLA_1",
        "data/ui_hd/buttons/start.png": _TINY_PNG,
        # Derived unit cards must be excluded from ui_art registry
        "data/ui/units/romans/#hastati.tga": b"DERIVED_UNIT_CARD",
        "data/ui/unit_info/romans/hastati_info.tga": b"DERIVED_UNIT_INFO",
    }
    hashes: dict[str, str] = {}
    for rel, content in files.items():
        fp = mod_dir / rel
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_bytes(content)
        hashes[rel] = sha256_file(fp)
    ingest_mod(mod_dir, "vanilla", "m2tw", cfg, commit=True, official_base=True)
    return mod_dir, hashes


class TestUIArtRegistry(unittest.TestCase):
    def test_classify_ui_art_category_and_exclusions(self) -> None:
        self.assertEqual(classify_ui_art_category("data/loading_screen/battle_01.tga"), "loading_screen")
        self.assertEqual(classify_ui_art_category("data\\menu\\splash.dds"), "menu")
        self.assertEqual(classify_ui_art_category("data/ui/shared/advisor.tga"), "ui_icon")
        self.assertEqual(classify_ui_art_category("data/ui_hd/hud/minimap.png"), "ui_hd")
        # Derived unit cards and non-image configs excluded
        self.assertIsNone(classify_ui_art_category("data/ui/units/england/#peasants.tga"))
        self.assertIsNone(classify_ui_art_category("data/ui/unit_info/england/peasants_info.tga"))
        self.assertIsNone(classify_ui_art_category("data/ui/custom/#card.tga"))
        self.assertIsNone(classify_ui_art_category("data/ui/custom/card_info.tga"))
        self.assertIsNone(classify_ui_art_category("data/export_descr_unit.txt"))

    def test_registry_overrides_and_reconstruction(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = _make_cfg(tmp_path)
            _, hashes = _seed_sample_mod(tmp_path, cfg)

            registry = build_ui_art_registry_from_index(cfg, "vanilla@m2tw")
            self.assertEqual(len(registry), 4)
            self.assertNotIn("data/ui/units/romans/#hastati.tga", registry)
            self.assertEqual(registry["data/loading_screen/loading_01.tga"]["category"], "loading_screen")
            self.assertEqual(registry["data/loading_screen/loading_01.tga"]["source_sha256"], hashes["data/loading_screen/loading_01.tga"])

            # Store replacement loading screen in CAS
            rep_src = tmp_path / "new_loading.tga"
            rep_src.write_bytes(b"TGA_LOADING_CUSTOM_HD")
            rep_sha = sha256_file(rep_src)
            store_object(rep_src, cfg.media_objects_dir, rep_sha)

            # Store custom menu addition in CAS
            add_src = tmp_path / "new_menu_overlay.png"
            add_src.write_bytes(b"PNG_CUSTOM_MENU_OVERLAY")
            add_sha = sha256_file(add_src)
            store_object(add_src, cfg.media_objects_dir, add_sha)

            updated = apply_ui_art_overrides(
                registry,
                [
                    {
                        "rel_path": "data/loading_screen/loading_01.tga",
                        "replacement_sha256": rep_sha,
                        "notes": "Custom HD loading screen",
                    },
                    {
                        "rel_path": "data/menu/custom_overlay.png",
                        "replacement_sha256": add_sha,
                    },
                ],
            )
            summary = summarize_ui_art_registry(updated)
            self.assertEqual(summary["total"], 5)
            self.assertEqual(summary["overridden"], 2)
            self.assertEqual(summary["by_category"]["loading_screen"], 1)
            self.assertEqual(summary["by_category"]["menu"], 2)

            out_dir = tmp_path / "reconstructed_ui"
            rep = reconstruct_ui_art_from_registry(cfg, updated, out_dir, verify=True)
            self.assertEqual(rep["written_files"], 5)
            self.assertEqual(rep["overridden_count"], 2)
            self.assertEqual(rep["missing_objects"], [])
            self.assertEqual((out_dir / "data/loading_screen/loading_01.tga").read_bytes(), b"TGA_LOADING_CUSTOM_HD")
            self.assertEqual((out_dir / "data/menu/custom_overlay.png").read_bytes(), b"PNG_CUSTOM_MENU_OVERLAY")
            self.assertEqual((out_dir / "data/menu/main_bg.dds").read_bytes(), b"DDS_MENU_VANILLA_1")

            # Second run should skip all unchanged files
            rep2 = reconstruct_ui_art_from_registry(cfg, updated, out_dir)
            self.assertEqual(rep2["written_files"], 0)
            self.assertEqual(rep2["skipped_unchanged"], 5)

            # Invalid SHA-256 should raise ValueError
            with self.assertRaises(ValueError):
                apply_ui_art_overrides(registry, {"data/loading_screen/loading_01.tga": "not_a_sha"})

    def test_mod_exporter_roundtrip_with_ui_art_overrides(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = _make_cfg(tmp_path)
            _seed_sample_mod(tmp_path, cfg)
            fdb.rebuild_db(cfg, include_catalog_units=False)

            spec = export_full_mod_spec(cfg, mod_id="vanilla@m2tw")
            self.assertIn("ui_art", spec)
            self.assertEqual(len(spec["ui_art"]), 4)

            rep_src = tmp_path / "custom_menu.dds"
            rep_src.write_bytes(b"DDS_MENU_OVERRIDDEN")
            rep_sha = sha256_file(rep_src)
            store_object(rep_src, cfg.media_objects_dir, rep_sha)

            spec["ui_art_overrides"] = {
                "data/menu/main_bg.dds": rep_sha,
            }
            out_dir = tmp_path / "compiled_mod"
            compile_res = compile_full_mod_spec(cfg, spec, out_dir, check_lint=False)
            self.assertIn("ui_art_report", compile_res)
            self.assertEqual(compile_res["ui_art_report"]["overridden_count"], 1)
            self.assertEqual((out_dir / "data/menu/main_bg.dds").read_bytes(), b"DDS_MENU_OVERRIDDEN")
            self.assertEqual((out_dir / "data/ui_hd/buttons/start.png").read_bytes(), _TINY_PNG)

            # Copyright manifest should include the overridden SHA-256
            cm = json.loads(Path(compile_res["copyright_manifest_path"]).read_text(encoding="utf-8"))
            cm_shas = {e["sha256"] for e in cm["entries"]}
            self.assertIn(rep_sha, cm_shas)

    def test_web_api_ui_art_endpoints_and_demo_guard(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = _make_cfg(tmp_path)
            _, hashes = _seed_sample_mod(tmp_path, cfg)

            cfg_file = tmp_path / "factory.json"
            cfg.save_local(cfg_file)

            rep_src = tmp_path / "rep_loading.tga"
            rep_src.write_bytes(b"TGA_API_OVERRIDE")
            rep_sha = sha256_file(rep_src)
            store_object(rep_src, cfg.media_objects_dir, rep_sha)

            with patch.dict(os.environ, {"M2EX_APP_MODE": "single_user"}):
                app = create_app(str(cfg_file))
                with TestClient(app) as client:
                    r_list = client.get("/api/ui-art", params={"mod_id": "vanilla@m2tw"})
                    self.assertEqual(r_list.status_code, 200)
                    body = r_list.json()
                    self.assertEqual(body["summary"]["total"], 4)
                    self.assertEqual(body["summary"]["overridden"], 0)

                    # Preview PNG endpoint
                    png_sha = hashes["data/ui_hd/buttons/start.png"]
                    r_prev = client.get(f"/api/ui-art/preview/{png_sha}.png")
                    self.assertEqual(r_prev.status_code, 200)
                    self.assertEqual(r_prev.content, _TINY_PNG)

                    # Apply override
                    r_ov = client.post(
                        "/api/ui-art/override",
                        json={
                            "mod_id": "vanilla@m2tw",
                            "rel_path": "data/loading_screen/loading_01.tga",
                            "replacement_sha256": rep_sha,
                            "verify_cas": True,
                        },
                    )
                    self.assertEqual(r_ov.status_code, 200)
                    self.assertEqual(r_ov.json()["summary"]["overridden"], 1)

                    # Filter only_overridden
                    r_filt = client.get(
                        "/api/ui-art",
                        params={"mod_id": "vanilla@m2tw", "only_overridden": "true"},
                    )
                    self.assertEqual(r_filt.status_code, 200)
                    self.assertEqual(r_filt.json()["filtered_count"], 1)
                    self.assertEqual(r_filt.json()["entries"][0]["replacement_sha256"], rep_sha)

                    # Delete override
                    r_del = client.delete(
                        "/api/ui-art/override",
                        params={"mod_id": "vanilla@m2tw", "rel_path": "data/loading_screen/loading_01.tga"},
                    )
                    self.assertEqual(r_del.status_code, 200)
                    self.assertEqual(r_del.json()["removed"], 1)

            # Demo mode: read-only endpoints allowed, mutations blocked (403)
            with patch.dict(os.environ, {"M2EX_APP_MODE": "demo"}):
                demo_app = create_app(str(cfg_file))
                with TestClient(demo_app) as client:
                    r_get = client.get("/api/ui-art", params={"mod_id": "vanilla@m2tw"})
                    self.assertEqual(r_get.status_code, 200)
                    r_post = client.post(
                        "/api/ui-art/override",
                        json={
                            "mod_id": "vanilla@m2tw",
                            "rel_path": "data/loading_screen/loading_01.tga",
                            "replacement_sha256": rep_sha,
                        },
                    )
                    self.assertEqual(r_post.status_code, 403)
                    r_del_demo = client.delete(
                        "/api/ui-art/override",
                        params={"mod_id": "vanilla@m2tw", "clear_all": "true"},
                    )
                    self.assertEqual(r_del_demo.status_code, 403)

    def test_ui_art_crop_override_and_page(self) -> None:
        import base64
        import hashlib
        import io
        from PIL import Image
        from m2tw_core.cas import object_path

        buf = io.BytesIO()
        Image.new("RGBA", (16, 12), (120, 40, 200, 255)).save(buf, format="PNG")
        valid_png = buf.getvalue()

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg_file = root / "factory.config.local.json"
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
            src_sha = hashlib.sha256(valid_png).hexdigest()
            src_obj = object_path(cfg.media_objects_dir, src_sha)
            src_obj.parent.mkdir(parents=True, exist_ok=True)
            src_obj.write_bytes(valid_png)
            (cfg.indexes_dir / "vanilla@m2tw.json").write_text(
                json.dumps(
                    {
                        "mod_id": "vanilla@m2tw",
                        "files": {
                            "data/loading_screen/loading_01.tga": {"sha256": src_sha, "vault": "media", "size": len(valid_png)},
                        },
                    }
                ),
                encoding="utf-8",
            )
            app = create_app(str(cfg_file))
            with TestClient(app) as client:
                r_page = client.get("/ui-art")
                self.assertEqual(r_page.status_code, 200)
                self.assertIn("cropCanvas", r_page.text)
                b64_png = base64.b64encode(valid_png).decode("ascii")
                r_crop = client.post(
                    "/api/ui-art/crop-override",
                    json={
                        "mod_id": "vanilla@m2tw",
                        "rel_path": "data/loading_screen/loading_01.tga",
                        "image_b64": f"data:image/png;base64,{b64_png}",
                        "target_width": 64,
                        "target_height": 48,
                    },
                )
                self.assertEqual(r_crop.status_code, 200)
                body = r_crop.json()
                self.assertEqual(body["width"], 64)
                self.assertEqual(body["height"], 48)
                self.assertEqual(body["format"], "TGA")
                out_obj = object_path(cfg.media_objects_dir, body["replacement_sha256"])
                self.assertTrue(out_obj.is_file())
                with Image.open(out_obj) as im:
                    self.assertEqual(im.size, (64, 48))
                    self.assertEqual(im.mode, "RGBA")


if __name__ == "__main__":
    unittest.main()
