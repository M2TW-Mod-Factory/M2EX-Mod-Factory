"""Unit tests for One-Click Cook Pipeline, Semantic Diff, Cook API router, and UI modal."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi import FastAPI
from fastapi.testclient import TestClient

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_core.i18n import encode_m2tw_utf16le
from orchestrator.asset_domain_registry import save_domain_overrides
from orchestrator.cook_pipeline import (
    check_missing_unit_cards_and_texts,
    compute_project_semantic_diff,
    run_one_click_cook,
)
from orchestrator.project import init_project
from orchestrator.ui_art_registry import save_ui_art_overrides
from shells.web.cook_api import router as cook_router

REPO_ROOT = Path(__file__).resolve().parents[2]


def _make_cfg(root: Path) -> tuple[FactoryConfig, Path]:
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
    return cfg, cfg_file


def _seed_cas_file(cfg: FactoryConfig, vault: str, data: bytes) -> str:
    sha = hashlib.sha256(data).hexdigest()
    dst = object_path(cfg.objects_dir_for_vault(vault), sha)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(data)
    return sha


def _seed_base_index(cfg: FactoryConfig, mod_id: str, files_spec: dict[str, tuple[str, bytes]]) -> None:
    files_map: dict[str, dict[str, object]] = {}
    for rel_path, (vault, content) in files_spec.items():
        sha = _seed_cas_file(cfg, vault, content)
        files_map[rel_path] = {
            "sha256": sha,
            "vault": vault,
            "size": len(content),
        }
    idx_dir = cfg.data_vault / "indexes"
    idx_dir.mkdir(parents=True, exist_ok=True)
    safe_id = mod_id.replace("/", "_")
    (idx_dir / f"{safe_id}.json").write_text(
        json.dumps(
            {
                "schema": "m2ex-mod-index/v1",
                "mod_id": mod_id,
                "stats": {"total_files": len(files_map)},
                "files": files_map,
            },
            indent=2,
        ),
        encoding="utf-8",
    )


class TestCookPipeline(unittest.TestCase):
    def test_semantic_diff_aggregates_units_ui_art_and_asset_domains(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg, _ = _make_cfg(root)
            base_id = "vanilla@m2tw"
            _seed_base_index(cfg, base_id, {"data/descr_mount.txt": ("data", b"; mount\n")})

            pdir = cfg.projects_dir / "demo_proj"
            init_project(pdir, base_id, cfg, profile_name="dev", git_init=False)

            # Add a layer with units_spec.json
            prof_path = pdir / "profiles" / "dev.json"
            prof = json.loads(prof_path.read_text(encoding="utf-8"))
            prof["layers"].append(
                {
                    "id": "02_custom_units",
                    "path": "layers/02_custom_units",
                    "enabled": True,
                }
            )
            prof_path.write_text(json.dumps(prof, indent=2), encoding="utf-8")

            spec_path = pdir / "layers" / "02_custom_units" / "units_spec.json"
            spec_path.parent.mkdir(parents=True, exist_ok=True)
            spec_path.write_text(
                json.dumps(
                    {
                        "schema": "m2ex-unit-layer/v1",
                        "added_units": [
                            {
                                "id": "teutonic_halberdier",
                                "new_type": "Teutonic Halberdier",
                                "dictionary": "Teutonic_Halberdier",
                                "factions": ["teutonic_order"],
                                "recipe_code": "recipe_01",
                            }
                        ],
                        "base_overrides": [
                            {
                                "base_unit_type": "Peasants",
                                "stat_overrides": {"pri_attack": 9},
                                "ownership": ["england", "france"],
                            }
                        ],
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

            sha_old = "a" * 64
            sha_new = "b" * 64
            save_ui_art_overrides(
                cfg,
                {
                    "data/loading_screen/load_1.tga": {
                        "rel_path": "data/loading_screen/load_1.tga",
                        "category": "loading_screen",
                        "source_sha256": sha_old,
                        "replacement_sha256": sha_new,
                    }
                },
                mod_id=base_id,
            )
            save_domain_overrides(
                cfg,
                {
                    "data/terrain/grass.tga": {
                        "rel_path": "data/terrain/grass.tga",
                        "domain": "environment",
                        "sub_type": "terrain",
                        "source_sha256": sha_old,
                        "replacement_sha256": sha_new,
                    }
                },
                mod_id=base_id,
            )

            diff = compute_project_semantic_diff(pdir, cfg, profile_name="dev")
            self.assertEqual(diff["base_mod_id"], base_id)
            self.assertEqual(diff["summary"]["added_units_count"], 1)
            self.assertEqual(diff["summary"]["base_overrides_count"], 1)
            self.assertEqual(diff["summary"]["ui_art_overrides_count"], 1)
            self.assertEqual(diff["summary"]["asset_domain_overrides_count"], 1)
            self.assertEqual(diff["summary"]["total_changes"], 4)
            self.assertEqual(diff["units_spec"]["added_units"][0]["dictionary"], "Teutonic_Halberdier")
            self.assertEqual(diff["units_spec"]["base_overrides"][0]["stat_overrides"]["pri_attack"]["new"], 9)

    def test_missing_unit_cards_and_texts_detection(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            mod_dir = Path(td)
            (mod_dir / "data" / "text").mkdir(parents=True)
            (mod_dir / "data" / "export_descr_unit.txt").write_text(
                (
                    "type             Test Spearmen\n"
                    "dictionary       Test_Spearmen\n"
                    "category         infantry\n"
                    "class            light\n"
                    "soldier          spearmen, 40, 0, 1\n"
                    "ownership        england\n"
                ),
                encoding="utf-8",
            )

            rep_missing = check_missing_unit_cards_and_texts(mod_dir)
            self.assertFalse(rep_missing["ok"])
            self.assertEqual(rep_missing["checked_units"], 1)
            self.assertEqual(len(rep_missing["missing_unit_cards"]), 1)
            self.assertEqual(len(rep_missing["missing_unit_info"]), 1)
            self.assertEqual(len(rep_missing["missing_unit_texts"]), 1)

            # Populate cards & texts
            card_p = mod_dir / "data" / "ui" / "units" / "england" / "#Test_Spearmen.tga"
            info_p = mod_dir / "data" / "ui" / "unit_info" / "england" / "Test_Spearmen_info.tga"
            card_p.parent.mkdir(parents=True, exist_ok=True)
            info_p.parent.mkdir(parents=True, exist_ok=True)
            card_p.write_bytes(b"TGA")
            info_p.write_bytes(b"TGA")
            (mod_dir / "data" / "text" / "export_units.txt").write_bytes(
                encode_m2tw_utf16le(
                    "{Test_Spearmen}Test Spearmen\n"
                    "{Test_Spearmen_descr}Desc\n"
                    "{Test_Spearmen_descr_short}Short\n"
                )
            )

            rep_ok = check_missing_unit_cards_and_texts(mod_dir)
            self.assertTrue(rep_ok["ok"])
            self.assertEqual(rep_ok["missing_count"], 0)

    def test_one_click_cook_and_router_endpoints(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg, cfg_file = _make_cfg(root)
            base_id = "vanilla@m2tw"
            edu_bytes = (
                "type             Test Militia\n"
                "dictionary       Test_Militia\n"
                "category         infantry\n"
                "class            light\n"
                "soldier          militia, 40, 0, 1\n"
                "ownership        england\n"
            ).encode("utf-8")
            txt_bytes = encode_m2tw_utf16le(
                "{Test_Militia}Test Militia\n"
                "{Test_Militia_descr}Desc\n"
                "{Test_Militia_descr_short}Short\n"
            )

            _seed_base_index(
                cfg,
                base_id,
                {
                    "data/export_descr_unit.txt": ("data", edu_bytes),
                    "data/text/export_units.txt": ("data", txt_bytes),
                    "data/ui/units/england/#Test_Militia.tga": ("media", b"TGA_CARD"),
                    "data/ui/unit_info/england/Test_Militia_info.tga": ("media", b"TGA_INFO"),
                },
            )

            pdir = cfg.projects_dir / "cook_proj"
            init_project(pdir, base_id, cfg, profile_name="dev", git_init=False)

            out_dir = root / "built_mod"
            report = run_one_click_cook(pdir, "dev", cfg, output_override=out_dir)
            self.assertTrue(report["ok"])
            self.assertIn("semantic_diff", report)
            self.assertIn("build", report)
            self.assertIn("missing_cards", report)
            self.assertIn("lint", report)
            self.assertTrue(report["missing_cards"]["ok"])
            self.assertTrue(report["lint"]["is_valid"])

            # Test FastAPI router directly
            app = FastAPI()
            app.state.config_path = str(cfg_file)
            app.include_router(cook_router)

            with TestClient(app) as client:
                r_diff = client.get("/api/projects/cook_proj/semantic-diff?profile=dev")
                self.assertEqual(r_diff.status_code, 200)
                self.assertEqual(r_diff.json()["project_name"], "cook_proj")

                r_cook = client.post("/api/projects/cook_proj/cook", json={"profile": "dev"})
                self.assertEqual(r_cook.status_code, 200)
                self.assertTrue(r_cook.json()["ok"])

                r_missing = client.get("/api/projects/nonexistent_proj/semantic-diff")
                self.assertEqual(r_missing.status_code, 404)

            with patch.dict(os.environ, {"M2EX_APP_MODE": "demo"}):
                with TestClient(app) as client:
                    r_demo_diff = client.get("/api/projects/cook_proj/semantic-diff")
                    self.assertEqual(r_demo_diff.status_code, 200)
                    r_demo_cook = client.post("/api/projects/cook_proj/cook", json={"profile": "dev"})
                    self.assertEqual(r_demo_cook.status_code, 403)

    def test_index_html_has_cook_modal_and_button(self) -> None:
        html = (REPO_ROOT / "shells" / "web" / "static" / "index.html").read_text(encoding="utf-8")
        self.assertIn("📊 語意 Diff 與一鍵 Cook", html)
        self.assertIn("cookPipelineModal", html)
        self.assertIn("runOneClickCook", html)
        self.assertIn("loadSemanticDiff", html)
