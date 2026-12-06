"""Tests for CLI, FastAPI Web Studio, Voice API, and Docker deployment artifacts."""

from __future__ import annotations

import io
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from m2tw_core.config import FactoryConfig
from m2tw_studio.campaign_service import seed_campaign_workspace
from m2tw_studio.voice_studio import build_tts_command
from shells.cli.main import build_parser
from shells.web.api import create_app
from shells.web.campaign_api import api_campaign_export_recipe_zip

REPO_ROOT = Path(__file__).resolve().parents[2]


class TestWebAPIAndDeployment(unittest.TestCase):
    def test_cli_build_parser_succeeds_on_python314(self) -> None:
        parser = build_parser()
        args = parser.parse_args(["doctor", "--strict"])
        self.assertEqual(args.command, "doctor")
        self.assertTrue(args.strict)

    def test_demo_mode_allows_asset_free_recipe_zip_and_blocks_mutations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = FactoryConfig(
                factory_root=REPO_ROOT,
                data_vault=tmp_path / "data_vault",
                media_vault=tmp_path / "media_vault",
                inbox_dir=tmp_path / "inbox",
                projects_dir=tmp_path / "projects",
            )
            ws = seed_campaign_workspace(cfg, base_mod_id="kingdoms_teutonic_data@official")
            resp = api_campaign_export_recipe_zip({"workspace": ws, "include_runner": True})
            self.assertEqual(resp.status_code, 200)
            zf = zipfile.ZipFile(io.BytesIO(resp.body), "r")
            self.assertIn("recipe.json", zf.namelist())
            self.assertIn("build_mod.py", zf.namelist())
            self.assertIn("install_mod.bat", zf.namelist())
            bat_bytes = zf.read("install_mod.bat")
            self.assertIn(b"\r\n", bat_bytes)
            self.assertIn(b"recipe.json", bat_bytes)
            self.assertIn(b'del /f /q "%~f0"', bat_bytes)

            with patch.dict(os.environ, {"M2EX_APP_MODE": "demo"}):
                app = create_app()
                with TestClient(app) as client:
                    r_mut = client.post("/api/campaign/assemble", json={})
                    self.assertEqual(r_mut.status_code, 403)
                    r_preset = client.get("/api/showcase/england-chaos-preset")
                    self.assertEqual(r_preset.status_code, 200)
                    preset = r_preset.json()
                    self.assertEqual(preset.get("faction"), "england")
                    self.assertTrue(preset.get("units"))
                    r_chaos = client.post("/api/showcase/export-mod-zip", json=preset)
                    self.assertEqual(r_chaos.status_code, 200)
                    czf = zipfile.ZipFile(io.BytesIO(r_chaos.content), "r")
                    self.assertIn("install_mod.bat", czf.namelist())
                    self.assertIn("recipe.json", czf.namelist())
                    self.assertIn("data/export_descr_unit.txt", czf.namelist())
                    edu_txt = czf.read("data/export_descr_unit.txt").decode("utf-8")
                    self.assertIn("can_dismount", edu_txt)
                    self.assertIn("dismount_model=", edu_txt)
                    self.assertNotIn("dismount_skeleton=", edu_txt)
                    self.assertLess(edu_txt.index("stat_cost"), edu_txt.index("dismount_stat_pri"))
                    self.assertTrue(any(n.startswith("art_pack/data/ui/units/") and n.endswith(".tga") for n in czf.namelist()))
                    self.assertTrue(any(n.startswith("art_pack/data/ui/unit_info/") and n.endswith("_info.tga") for n in czf.namelist()))
                    import json as _json
                    import shutil as _sh
                    cue_bin = _sh.which("cue")
                    if cue_bin:
                        cue_path = Path(__file__).resolve().parents[2] / "schema" / "engines" / "m2ex" / "mod_output_format.cue"
                        unit_cnt = sum(1 for l in edu_txt.splitlines() if l.startswith("type "))
                        doc_file = tmp_path / "cue_check.json"
                        doc_file.write_text(_json.dumps({
                            "schema_version": 1,
                            "engine": "m2ex",
                            "edu": {
                                "include_vanilla_base": unit_cnt >= 400,
                                "unit_count": unit_cnt,
                                "has_dismount_skeleton_attr": "dismount_skeleton=" in edu_txt,
                                "siege_missing_engine": 0,
                                "has_dismount_units": "can_dismount" in edu_txt,
                            },
                            "modeldb": {"present": False},
                            "cfg": {"file_first": "1", "log_level": "* warning", "target_exe": "M2EX.exe"},
                            "art_pack": {"tga_unit_cards": sum(1 for n in czf.namelist() if n.endswith(".tga"))},
                        }), encoding="utf-8")
                        import subprocess
                        proc = subprocess.run([cue_bin, "vet", str(cue_path), str(doc_file), "-d", "#ModOutputCheck"], capture_output=True, text=True)
                        self.assertEqual(proc.returncode, 0, proc.stderr)
            with patch.dict(os.environ, {"M2EX_APP_MODE": "single"}):
                app_single = create_app()
                with TestClient(app_single) as client_single:
                    self.assertEqual(client_single.get("/api/showcase/england-chaos-preset").status_code, 404)

    def test_voice_api_and_tts_command(self) -> None:
        cmd, stdin_txt = build_tts_command("edge-tts", text="Forward!", output_wav="out.wav")
        self.assertEqual(cmd[1:3], ["-m", "edge_tts"])
        self.assertIsNone(stdin_txt)

        app = create_app()
        with TestClient(app) as client:
            r_eng = client.get("/api/voice/engines")
            self.assertEqual(r_eng.status_code, 200)
            self.assertIn("engines", r_eng.json())

    def test_docker_and_ui_files_exist(self) -> None:
        self.assertTrue((REPO_ROOT / "docker" / "Dockerfile").is_file())
        self.assertTrue((REPO_ROOT / "docker" / "docker-compose.yml").is_file())
        self.assertTrue((REPO_ROOT / "docker" / "docker-compose.simple.yml").is_file())
        composer_html = (REPO_ROOT / "shells" / "web" / "static" / "composer.html").read_text(encoding="utf-8")
        self.assertIn("uStudioMode", composer_html)
        self.assertIn("rig_family", composer_html)


if __name__ == "__main__":
    unittest.main()
