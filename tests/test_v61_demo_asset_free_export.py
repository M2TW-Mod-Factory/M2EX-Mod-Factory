import io
import json
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from m2tw_core.config import FactoryConfig
from m2tw_studio.campaign_service import seed_campaign_workspace
from shells.web.campaign_api import api_campaign_export_recipe_zip
from shells.web.api import create_app


_REPO_ROOT = Path(__file__).resolve().parents[1]


class TestDemoAssetFreeExport(unittest.TestCase):
    def test_export_recipe_zip_contains_no_binary_assets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = FactoryConfig(
                factory_root=_REPO_ROOT,
                data_vault=tmp_path / "data_vault",
                media_vault=tmp_path / "media_vault",
                inbox_dir=tmp_path / "inbox",
                projects_dir=tmp_path / "projects",
            )
            ws = seed_campaign_workspace(cfg, base_mod_id="kingdoms_teutonic_data@official")
            resp = api_campaign_export_recipe_zip({"workspace": ws, "include_runner": True})
            self.assertEqual(resp.status_code, 200)
            self.assertEqual(resp.media_type, "application/zip")

            zf = zipfile.ZipFile(io.BytesIO(resp.body), "r")
            names = set(zf.namelist())
            self.assertIn("recipe.json", names)
            self.assertIn("build_mod.py", names)
            self.assertIn("data/world/maps/base/descr_regions.txt", names)
            self.assertIn("data/script/modules/m2ex_delta_events.nut", names)
            for n in names:
                self.assertFalse(n.lower().endswith((".dds", ".tga", ".mesh", ".cas", ".pack")))
            recipe = json.loads(zf.read("recipe.json").decode("utf-8"))
            self.assertEqual(recipe["campaign_workspace"]["base_mod_id"], "kingdoms_teutonic_data@official")

    def test_demo_mode_allows_safe_recipe_export_and_blocks_assemble(self) -> None:
        from shells.web.campaign_api import router as campaign_router

        paths = [getattr(r, "path", "") for r in campaign_router.routes]
        self.assertIn("/api/campaign/workspace/export-recipe-zip", paths)
        api_src = (_REPO_ROOT / "shells" / "web" / "api.py").read_text(encoding="utf-8")
        self.assertIn('"/api/campaign/workspace/export-recipe-zip"', api_src)
        self.assertIn('"/api/campaign/workspace/merge-block"', api_src)
        self.assertNotIn('"/api/campaign/assemble"', api_src.split("_SHOWCASE_SAFE_POSTS")[1].split("}")[0])


if __name__ == "__main__":
    unittest.main()
