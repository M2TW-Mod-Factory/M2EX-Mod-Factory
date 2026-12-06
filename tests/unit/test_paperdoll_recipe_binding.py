"""Unit tests for decoupled paperdoll recipe codes and faction/name/description binding."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from m2tw_core.config import FactoryConfig
from m2tw_core.runtime_db import RuntimeDB
from shells.web.api import create_app


class TestPaperdollRecipeBinding(unittest.TestCase):
    def test_runtime_db_recipe_crud_and_api_bind(self) -> None:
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
            (cfg.projects_dir / "my_mod").mkdir(parents=True, exist_ok=True)

            rdb = RuntimeDB(config=cfg)
            saved = rdb.save_paperdoll_recipe(
                {"schema": "m2ex-unit-recipe/v2", "unit_id": "vanilla__gothic_knights", "body_mesh_sha": "a" * 64},
                label="Gothic Guard",
            )
            self.assertTrue(saved["recipe_code"].startswith("rcp_gothic_knights_"))
            self.assertEqual(len(rdb.list_paperdoll_recipes()), 1)

            app = create_app(str(cfg_file))
            with TestClient(app) as client:
                r_post = client.post(
                    "/api/composer/recipes",
                    json={
                        "recipe_code": "rcp_imperial_halberd",
                        "project_id": "my_mod",
                        "label": "Imperial Halberd",
                        "recipe": {"schema": "m2ex-unit-recipe/v2", "unit_id": "vanilla__billmen", "body_mesh_sha": "b" * 64},
                    },
                )
                self.assertEqual(r_post.status_code, 200)
                self.assertEqual(r_post.json()["recipe_code"], "rcp_imperial_halberd")
                self.assertEqual(r_post.json()["project_id"], "my_mod")

                r_list = client.get("/api/composer/recipes")
                self.assertEqual(r_list.status_code, 200)
                self.assertEqual(r_list.json()["count"], 2)

                r_proj = client.get("/api/composer/recipes", params={"project_id": "my_mod", "q": "halberd"})
                self.assertEqual(r_proj.status_code, 200)
                self.assertEqual(r_proj.json()["count"], 1)
                self.assertEqual(r_proj.json()["recipes"][0]["status"], "incomplete")
                self.assertIn("skin_texture", r_proj.json()["recipes"][0]["missing_fields"])

                r_ready = client.post(
                    "/api/composer/recipes",
                    json={
                        "recipe_code": "rcp_ready_unit",
                        "project_id": "my_mod",
                        "label": "Ready Unit",
                        "recipe": {
                            "schema": "m2ex-unit-recipe/v2",
                            "unit_id": "vanilla__billmen",
                            "body_mesh_sha": "b" * 64,
                            "skin_texture_sha": "c" * 64,
                            "infantry_track": {"enabled": True, "skeleton": "fs_swordsman"},
                        },
                    },
                )
                self.assertEqual(r_ready.status_code, 200)
                self.assertEqual(r_ready.json()["status"], "ready")
                self.assertEqual(r_ready.json()["missing_fields"], [])
                self.assertEqual(client.get("/api/composer/recipes", params={"status": "ready"}).json()["count"], 1)
                self.assertEqual(client.get("/api/composer/recipes", params={"status": "missing"}).json()["count"], 2)

                r_bind = client.post(
                    "/api/projects/my_mod/bind-recipe",
                    json={
                        "recipe_code": "rcp_imperial_halberd",
                        "unit_id": "hre_imperial_halberd",
                        "factions": "hre, teutons",
                        "display_name": "帝國戟兵",
                        "descr_short": "重裝反騎長柄步兵",
                        "descr": "神聖羅馬帝國宮廷精銳戟兵，擅長對抗重騎兵。",
                    },
                )
                self.assertEqual(r_bind.status_code, 200)
                self.assertEqual(r_bind.json()["factions"], ["hre", "teutons"])

                spec = json.loads((cfg.projects_dir / "my_mod" / "layers" / "02_custom_units" / "units_spec.json").read_text(encoding="utf-8"))
                self.assertEqual(len(spec["added_units"]), 1)
                au = spec["added_units"][0]
                self.assertEqual(au["recipe_code"], "rcp_imperial_halberd")
                self.assertEqual([f["faction_id"] for f in au["factions"]], ["hre", "teutons"])
                self.assertEqual(au["shared"]["native_name"], "帝國戟兵")
                self.assertEqual(au["shared"]["i18n"]["zh-TW"]["desc_short"], "重裝反騎長柄步兵")

            with patch.dict(os.environ, {"M2EX_APP_MODE": "demo"}):
                demo_app = create_app(str(cfg_file))
                with TestClient(demo_app) as client:
                    self.assertEqual(client.get("/api/composer/recipes").status_code, 200)
                    self.assertEqual(
                        client.post("/api/composer/recipes", json={"recipe": {"unit_id": "x"}}).status_code,
                        403,
                    )

    def test_faction_texture_auto_match_and_synthesis(self) -> None:
        import hashlib
        from PIL import Image
        from m2tw_atlas.reskin import encode_image_to_m2tw_texture
        from m2tw_core.cas import object_path
        from orchestrator.faction_texture_resolver import resolve_faction_textures_for_recipe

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

            # Build 2 faction variants (hre gold, teutons white) sharing gray border
            im_hre = Image.new("RGBA", (16, 16), (100, 100, 100, 255))
            im_teut = Image.new("RGBA", (16, 16), (100, 100, 100, 255))
            for y in range(4, 12):
                for x in range(4, 12):
                    im_hre.putpixel((x, y), (210, 170, 40, 255))
                    im_teut.putpixel((x, y), (225, 225, 230, 255))

            raw_hre = encode_image_to_m2tw_texture(im_hre)
            raw_teut = encode_image_to_m2tw_texture(im_teut)
            sha_hre = hashlib.sha256(raw_hre).hexdigest()
            sha_teut = hashlib.sha256(raw_teut).hexdigest()
            for sha, raw in ((sha_hre, raw_hre), (sha_teut, raw_teut)):
                p = object_path(cfg.media_objects_dir, sha)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(raw)

            # Mock list_unit_textures_from_cas to return those 2 faction textures
            with patch(
                "orchestrator.faction_texture_resolver.list_unit_textures_from_cas",
                return_value={
                    "textures": [
                        {"faction": "hre", "sha256": sha_hre},
                        {"faction": "teutons", "sha256": sha_teut},
                    ]
                },
            ):
                res = resolve_faction_textures_for_recipe(
                    cfg,
                    source_unit_id="vanilla__dismounted_gothic_knights",
                    skin_texture_sha=sha_hre,
                    factions=["hre", "england"],
                )
            self.assertEqual(res["hre"]["mode"], "matched")
            self.assertEqual(res["hre"]["sha256"], sha_hre)
            self.assertEqual(res["england"]["mode"], "synthesized")
            self.assertTrue(object_path(cfg.media_objects_dir, res["england"]["sha256"]).is_file())

    def test_interactive_flood_recolor_api_and_page(self) -> None:
        import hashlib
        from PIL import Image
        from m2tw_atlas.reskin import decode_texture_bytes, encode_image_to_m2tw_texture
        from m2tw_core.cas import object_path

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

            # 16x16 texture: gray outer border, gold inner 8x8 square
            im = Image.new("RGBA", (16, 16), (60, 60, 60, 255))
            for y in range(4, 12):
                for x in range(4, 12):
                    im.putpixel((x, y), (210, 170, 40, 255))
            raw_tex = encode_image_to_m2tw_texture(im)
            src_sha = hashlib.sha256(raw_tex).hexdigest()
            p = object_path(cfg.media_objects_dir, src_sha)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(raw_tex)

            app = create_app(str(cfg_file))
            with TestClient(app) as client:
                r_page = client.get("/texture-painter")
                self.assertEqual(r_page.status_code, 200)
                self.assertIn("paintCanvas", r_page.text)

                r_paint = client.post(
                    "/api/texture/flood-recolor",
                    json={
                        "source_sha256": src_sha,
                        "seed_x": 6,
                        "seed_y": 6,
                        "target_color": "#b92222",
                        "tolerance": 20,
                        "contiguous": True,
                        "preserve_shading": True,
                    },
                )
                self.assertEqual(r_paint.status_code, 200, r_paint.text)
                body = r_paint.json()
                self.assertEqual(body["pixels_changed"], 64)
                out_p = object_path(cfg.media_objects_dir, body["texture_sha256"])
                self.assertTrue(out_p.is_file())
                out_im, _ = decode_texture_bytes(out_p.read_bytes())
                # Border pixel (0, 0) remains gray, center pixel (6, 6) is recolored red
                self.assertEqual(out_im.getpixel((0, 0))[:3], (60, 60, 60))
                r, g, b = out_im.getpixel((6, 6))[:3]
                self.assertGreater(r, g)
                self.assertGreater(r, b)

    def test_stub_first_recipe_and_building_categories(self) -> None:
        from m2tw_studio.building_service import classify_building_category

        self.assertEqual(classify_building_category("barracks", {}), "military")
        self.assertEqual(classify_building_category("market", {}), "economy")
        self.assertEqual(classify_building_category("cathedral", {"religion": "catholic"}), "religion")
        self.assertEqual(classify_building_category("stone_wall", {}), "defense")
        self.assertEqual(classify_building_category("merchants_guild", {}), "guild")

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
            (cfg.projects_dir / "remix_proj").mkdir(parents=True, exist_ok=True)

            app = create_app(str(cfg_file))
            with TestClient(app) as client:
                # 1. Define stub recipe_code + factions + descriptions first
                r_stub = client.post(
                    "/api/projects/remix_proj/bind-recipe",
                    json={
                        "recipe_code": "rcp_future_knight",
                        "unit_id": "future_knight",
                        "factions": "england, france",
                        "display_name": "未來騎士",
                        "descr_short": "預先定義的兵種",
                    },
                )
                self.assertEqual(r_stub.status_code, 200)
                # 2. Fetch it by recipe_code (as /composer?recipe_code=rcp_future_knight does)
                r_get = client.get("/api/composer/recipes/rcp_future_knight")
                self.assertEqual(r_get.status_code, 200)
                self.assertTrue(r_get.json()["recipe"].get("stub"))
                # 3. Sculpt and save back to the same recipe_code
                r_upd = client.post(
                    "/api/composer/recipes",
                    json={
                        "recipe_code": "rcp_future_knight",
                        "recipe": {"schema": "m2ex-unit-recipe/v2", "unit_id": "vanilla__feudal_knights", "body_mesh_sha": "c" * 64},
                    },
                )
                self.assertEqual(r_upd.status_code, 200)
                r_get2 = client.get("/api/composer/recipes/rcp_future_knight")
                self.assertEqual(r_get2.json()["recipe"]["body_mesh_sha"], "c" * 64)

    def test_emblem_stamp_and_per_faction_texture_mode(self) -> None:
        import base64
        import hashlib
        import io
        from PIL import Image
        from m2tw_atlas.reskin import decode_texture_bytes, encode_image_to_m2tw_texture
        from m2tw_core.cas import object_path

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
            (cfg.projects_dir / "emb_proj").mkdir(parents=True, exist_ok=True)

            base_tex = encode_image_to_m2tw_texture(Image.new("RGBA", (32, 32), (140, 140, 140, 255)))
            base_sha = hashlib.sha256(base_tex).hexdigest()
            bp = object_path(cfg.media_objects_dir, base_sha)
            bp.parent.mkdir(parents=True, exist_ok=True)
            bp.write_bytes(base_tex)

            emb_buf = io.BytesIO()
            Image.new("RGBA", (8, 8), (30, 80, 220, 255)).save(emb_buf, format="PNG")
            emb_b64 = base64.b64encode(emb_buf.getvalue()).decode("ascii")

            app = create_app(str(cfg_file))
            with TestClient(app) as client:
                r_stamp = client.post(
                    "/api/texture/stamp-emblem",
                    json={
                        "source_sha256": base_sha,
                        "emblem_b64": f"data:image/png;base64,{emb_b64}",
                        "x": 8,
                        "y": 8,
                        "width": 12,
                        "height": 12,
                        "opacity": 1.0,
                        "blend_shading": False,
                    },
                )
                self.assertEqual(r_stamp.status_code, 200, r_stamp.text)
                new_sha = r_stamp.json()["texture_sha256"]
                out_im, _ = decode_texture_bytes(object_path(cfg.media_objects_dir, new_sha).read_bytes())
                self.assertEqual(out_im.getpixel((0, 0))[:3], (140, 140, 140))
                r, g, b = out_im.getpixel((12, 12))[:3]
                self.assertGreater(b, r)

                r_bind = client.post(
                    "/api/projects/emb_proj/bind-recipe",
                    json={
                        "recipe_code": "rcp_emb_unit",
                        "unit_id": "emb_unit",
                        "factions": "hre, england",
                        "display_name": "徽章騎士",
                        "texture_mode": "per_faction",
                        "faction_textures": {"hre": base_sha, "england": new_sha},
                    },
                )
                self.assertEqual(r_bind.status_code, 200)
                spec = json.loads((cfg.projects_dir / "emb_proj" / "layers" / "02_custom_units" / "units_spec.json").read_text(encoding="utf-8"))
                au = spec["added_units"][0]
                self.assertEqual(au["texture_mode"], "per_faction")
                by_fac = {f["faction_id"]: f["texture_sha256"] for f in au["factions"]}
                self.assertEqual(by_fac["hre"], base_sha)
                self.assertEqual(by_fac["england"], new_sha)


if __name__ == "__main__":
    unittest.main()
