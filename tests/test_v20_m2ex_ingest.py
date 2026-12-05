"""Tests for M2EX extension layer ingestion and version diffing (`m2ex_ingest.py`)."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

FACTORY_ROOT = Path(__file__).resolve().parents[1]
if str(FACTORY_ROOT) not in sys.path:
    sys.path.insert(0, str(FACTORY_ROOT))

from m2tw_core.config import FactoryConfig
from m2tw_indexer.m2ex_ingest import (
    DEFAULT_CHANGELOG_REMARK,
    DEFAULT_OFFICIAL_RELEASE,
    M2EX_SOURCE_TIER,
    diff_m2ex_versions,
    ingest_m2ex,
)
from shells.cli.main import main as cli_main


def _make_cfg(root: Path) -> FactoryConfig:
    return FactoryConfig(
        factory_root=FACTORY_ROOT,
        data_vault=root / "m2ex-data-vault",
        media_vault=root / "asset-vault",
        inbox_dir=root / "inbox",
        projects_dir=root / "projects",
    )


def _write_synthetic_game_root(game_root: Path) -> None:
    game_root.mkdir(parents=True, exist_ok=True)
    (game_root / "M2EX.exe").write_bytes(b"MZ-SYNTHETIC-M2EX-V1")
    (game_root / "M2EX.xdb").write_bytes(b"XDB-SYNTHETIC-V1")

    data_dir = game_root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "descr_ex.txt").write_text(
        "; comment\nrolloff_factor 0.25\nmax_factions 31\nsnap_battle_camera false\n",
        encoding="utf-8",
    )
    (data_dir / "descr_caps_ex.txt").write_text(
        "trade_fleet_source capability\nenable_file_toggles true\n",
        encoding="utf-8",
    )
    (data_dir / "descr_toggles_ex.txt").write_text(
        "section BATTLE_WATER\n{\n\tenabled true\n\tdefault enhanced\n"
        "\tconfiguration classic\n\t{\n\t\twater none\n\t}\n"
        "\tconfiguration enhanced\n\t{\n\t\twater descr_water_ex.txt\n\t}\n}\n",
        encoding="utf-8",
    )
    (data_dir / "descr_campaign_ai_db_ex.xml").write_text("<root/>\n", encoding="utf-8")

    ui_hd = data_dir / "ui_hd"
    (ui_hd / "sub").mkdir(parents=True, exist_ok=True)
    (ui_hd / "top.png").write_bytes(b"\x89PNG\r\n\x1a\nTOP")
    (ui_hd / "sub" / "nested.png").write_bytes(b"\x89PNG\r\n\x1a\nNESTED")


class TestV20M2exIngest(unittest.TestCase):
    def test_synthetic_ingest_and_no_vanilla_pollution(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            cfg = _make_cfg(tmp)
            cfg.ensure_dirs()

            # Seed an existing vanilla@m2tw.json to ensure it is never modified
            vanilla_idx = cfg.indexes_dir / "vanilla@m2tw.json"
            vanilla_payload = {"mod_id": "vanilla@m2tw", "tier": "official_base", "files": {}}
            vanilla_idx.write_text(json.dumps(vanilla_payload), encoding="utf-8")
            vanilla_before = vanilla_idx.read_text(encoding="utf-8")

            game_root = tmp / "M2TW"
            _write_synthetic_game_root(game_root)

            res = ingest_m2ex(game_root, cfg, commit=True, fallback_version="1.5.3.0")
            self.assertEqual(res["mode"], "commit")
            self.assertEqual(res["mod_id"], "m2ex@1.5.3.0")
            self.assertEqual(res["source_tier"], M2EX_SOURCE_TIER)
            self.assertEqual(res["official_release"], DEFAULT_OFFICIAL_RELEASE)
            self.assertEqual(res["ex_files_count"], 4)
            self.assertEqual(res["ui_hd_count"], 2)
            self.assertEqual(res["total_files"], 8)  # exe + xdb + 4 ex + 2 png
            self.assertIsNone(res["diff_from_previous"])

            # Vanilla index untouched
            self.assertEqual(vanilla_idx.read_text(encoding="utf-8"), vanilla_before)

            # Verify m2ex@1.5.3.0.json
            idx_path = cfg.indexes_dir / "m2ex@1.5.3.0.json"
            self.assertTrue(idx_path.is_file())
            idx = json.loads(idx_path.read_text(encoding="utf-8"))
            self.assertEqual(idx["source_tier"], "m2ex_ext")
            self.assertEqual(idx["tier"], "m2ex_ext")
            self.assertIn("M2EX.exe", idx["files"])
            self.assertIn("data/ui_hd/sub/nested.png", idx["files"])

            # Verify manifests/m2ex_version.json
            manifest_path = cfg.data_vault / "manifests" / "m2ex_version.json"
            self.assertTrue(manifest_path.is_file())
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["file_version"], "1.5.3.0")
            self.assertEqual(manifest["official_release"], DEFAULT_OFFICIAL_RELEASE)
            self.assertEqual(manifest["remark"], DEFAULT_CHANGELOG_REMARK)
            self.assertEqual(manifest["ui_hd_count"], 2)
            self.assertEqual(manifest["parsed_summary"]["descr_ex"]["settings"]["max_factions"], 31)
            self.assertTrue(manifest["parsed_summary"]["descr_caps_ex"]["settings"]["enable_file_toggles"])
            self.assertIn("BATTLE_WATER", manifest["parsed_summary"]["descr_toggles_ex"]["sections"])

    def test_diff_m2ex_versions_detects_updates(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            cfg = _make_cfg(tmp)
            game_root = tmp / "M2TW"
            _write_synthetic_game_root(game_root)

            ingest_m2ex(game_root, cfg, commit=True, fallback_version="1.5.3.0")
            old_manifest = json.loads((cfg.data_vault / "manifests" / "m2ex_version.json").read_text(encoding="utf-8"))

            # Simulate an M2EX update
            (game_root / "M2EX.exe").write_bytes(b"MZ-SYNTHETIC-M2EX-V2")
            (game_root / "data" / "descr_ex.txt").write_text(
                "rolloff_factor 0.25\nmax_factions 45\nsnap_battle_camera true\nnew_flag 1\n",
                encoding="utf-8",
            )
            (game_root / "data" / "ui_hd" / "added.png").write_bytes(b"\x89PNG\r\n\x1a\nNEW")

            res2 = ingest_m2ex(
                game_root,
                cfg,
                commit=True,
                official_release="REX/M2EX HD Hotfix #2",
                fallback_version="1.5.4.0",
            )
            diff = res2["diff_from_previous"]
            self.assertIsNotNone(diff)
            self.assertTrue(diff["has_changes"])
            self.assertEqual(diff["from_version"], "1.5.3.0")
            self.assertEqual(diff["to_version"], "1.5.4.0")
            self.assertTrue(diff["exe_changed"])
            self.assertFalse(diff["xdb_changed"])
            self.assertIn("data/descr_ex.txt", diff["ex_files_diff"]["modified"])
            self.assertIn("data/ui_hd/added.png", diff["ui_hd_diff"]["added"])
            self.assertEqual(
                diff["settings_diff"]["descr_ex"]["changed"]["max_factions"],
                {"old": 31, "new": 45},
            )
            self.assertEqual(diff["settings_diff"]["descr_ex"]["added"]["new_flag"], 1)

            # Direct diff_m2ex_versions call with dict + Path
            direct = diff_m2ex_versions(old_manifest, cfg.data_vault / "manifests" / "m2ex_version.json")
            self.assertEqual(direct["to_version"], "1.5.4.0")
            self.assertTrue(direct["has_changes"])

    def test_cli_ingest_m2ex_dry_run(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            game_root = tmp / "M2TW"
            _write_synthetic_game_root(game_root)
            cfg_path = tmp / "factory.config.json"
            cfg_path.write_text(
                json.dumps(
                    {
                        "paths": {
                            "data_vault": str(tmp / "m2ex-data-vault"),
                            "media_vault": str(tmp / "asset-vault"),
                            "inbox": str(tmp / "inbox"),
                            "projects": str(tmp / "projects"),
                            "game_root": str(game_root),
                        }
                    }
                ),
                encoding="utf-8",
            )
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = cli_main(["--config", str(cfg_path), "--json", "ingest-m2ex", "--dry-run"])
            self.assertEqual(rc, 0)
            payload = json.loads(buf.getvalue())
            self.assertEqual(payload["mode"], "dry-run")
            self.assertFalse((tmp / "m2ex-data-vault" / "manifests" / "m2ex_version.json").exists())


if __name__ == "__main__":
    unittest.main()
