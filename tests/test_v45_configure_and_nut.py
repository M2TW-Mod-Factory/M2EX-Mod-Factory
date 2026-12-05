"""Unit tests for v4.5: `factory configure` wizard and M2EX `.nut` runtime compilers."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_core.doctor import (
    DoctorReport,
    build_install_plan,
    check_optional_tools,
    detect_game_install,
    run_configure,
)
from m2tw_linter.validate import validate_mod_dir
from orchestrator.nut_compiler import (
    compile_logistics_nut,
    compile_mongol_ai_nut,
    write_nut_modules,
)
from shells.cli.main import build_parser, main as cli_main


def _valid_logistics_spec() -> dict:
    return {
        "schema_version": 1,
        "engine": "m2ex",
        "resources": {"iron": {"engine_resource": "iron", "base_growth": 1}},
        "goods": {
            "melee_l1": {"category": "melee", "tier": 1, "trade_value": 50},
            "musket_l1": {"category": "firearm", "tier": 2, "trade_value": 120},
        },
        "provincial_cap": {
            "base_cap": 100,
            "overflow_by_transport": True,
            "tax_share_by_level": {"low": 0.1, "normal": 0.2, "high": 0.35},
        },
        "royal_stockpile": {
            "authority": {"king": 1.0, "heir": 0.5, "family_general": 0.1, "other_general": 0.0},
            "battle_death_penalty": {"defeat_cap_ratio": 1.0, "victory_cap_ratio": 0.5},
            "diplomacy_arms_trade": True,
        },
        "recipes": [
            {
                "building": "blacksmith",
                "level": 1,
                "inputs": {"iron": 2},
                "outputs": {"melee_l1": 1},
                "requires_region_resource": "iron",
            }
        ],
        "connectors": [{"building": "road", "min_level": 1, "transport_weight": 1.0}],
        "ai_policy": "strict",
    }


def _valid_mongol_ai_spec() -> dict:
    return {
        "schema_version": 1,
        "engine": "m2ex",
        "ai_behavior": {
            "refit_rotation": True,
            "merge_armies": True,
            "flank_or_assault": True,
            "fort_nodes": [
                {"region": "Smolensk_Province", "x": 210, "y": 180, "priority": 5},
                {"region": "Kiev_Province", "x": 195, "y": 140, "priority": 9},
            ],
        },
        "mongol_event": {
            "faction": "mongols",
            "trigger_on_first_conquest": True,
            "westernize_path": {"unlock_buildings": True, "start_from_current_level": True},
            "vassal_path": {
                "lock_buildings": True,
                "tribute_output_ratio": 0.5,
                "decline_region_threshold": 3,
                "resurrect_at_capital": True,
            },
        },
    }


class TestConfigureWizard(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.factory_root = self.root / "M2EX-Mod-Factory"
        self.factory_root.mkdir(parents=True, exist_ok=True)
        self.cfg = FactoryConfig.default(dev_root=self.root)
        self.cfg = FactoryConfig(
            factory_root=self.factory_root,
            data_vault=self.root / "m2ex-data-vault",
            media_vault=self.root / "asset-vault",
            inbox_dir=self.root / "inbox",
            projects_dir=self.root / "projects",
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_detect_game_install_from_extra_candidate(self) -> None:
        fake_game = self.root / "Medieval II Total War"
        (fake_game / "packs").mkdir(parents=True)
        (fake_game / "M2EX.exe").write_bytes(b"MZ")

        res = detect_game_install(extra_candidates=[self.root / "missing", fake_game])
        self.assertTrue(res["found"])
        self.assertEqual(Path(res["game_root"]), fake_game.resolve())
        self.assertEqual(Path(res["m2ex_exe"]), (fake_game / "M2EX.exe").resolve())
        self.assertTrue(res["has_packs"])

    def test_check_optional_tools_and_install_plan(self) -> None:
        tools_all = check_optional_tools(
            which_fn=lambda name: f"/usr/bin/{name}",
            find_spec_fn=lambda name: object(),
            find_7z_fn=lambda: "/usr/bin/7z",
        )
        self.assertEqual(set(tools_all.keys()), {"7z", "ffmpeg", "piper", "kokoro", "edge-tts"})
        self.assertTrue(all(v["available"] for v in tools_all.values()))

        tools_missing = check_optional_tools(
            which_fn=lambda name: None,
            find_spec_fn=lambda name: None,
            find_7z_fn=lambda: None,
        )
        self.assertFalse(any(v["available"] for v in tools_missing.values()))

        rep = DoctorReport(core_ready=True, gui_ready=True, checks=[], next_actions=[])
        plan = build_install_plan(rep, tools=tools_missing, config=self.cfg)
        self.assertEqual(set(plan["missing_system_tools"]), {"7z", "ffmpeg"})
        self.assertEqual(set(plan["missing_optional_tts"]), {"piper", "kokoro", "edge-tts"})
        self.assertGreaterEqual(plan["missing_count"], 5)

    def test_run_configure_writes_unified_workspace_config_and_cli_works(self) -> None:
        ws = self.root / "unified-ws"
        fake_game = self.root / "M2TW_Game"
        (fake_game / "packs").mkdir(parents=True)
        (fake_game / "M2EX.exe").write_bytes(b"MZ")

        dry = run_configure(
            self.cfg,
            workspace_root=ws,
            game_root=fake_game,
            apply=False,
        )
        self.assertFalse(dry["written"])
        self.assertIsNone(dry["config_path"])
        self.assertFalse((self.factory_root / "factory.config.json").exists())

        out_cfg = self.factory_root / "factory.config.json"
        rc = cli_main(
            [
                "--json",
                "configure",
                "--workspace",
                str(ws),
                "--game-root",
                str(fake_game),
                "--out",
                str(out_cfg),
            ]
        )
        self.assertEqual(rc, 0)
        self.assertTrue(out_cfg.is_file())
        loaded = FactoryConfig.from_file(out_cfg)
        self.assertEqual(loaded.data_vault, (ws / "m2ex-data-vault").resolve())
        self.assertEqual(loaded.media_vault, (ws / "asset-vault").resolve())
        self.assertEqual(loaded.inbox_dir, (ws / "inbox").resolve())
        self.assertEqual(loaded.projects_dir, (ws / "projects").resolve())
        self.assertEqual(loaded.game_root, fake_game.resolve())
        self.assertEqual(loaded.m2ex_exe, (fake_game / "M2EX.exe").resolve())

        # Verify argparse help formatting across all subparsers (no %C escape bug)
        parser = build_parser()
        help_text = parser.format_help()
        self.assertIn("configure", help_text)


class TestNutCompiler(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_compile_logistics_and_mongol_nut_from_json_and_validate(self) -> None:
        log_path = self.root / "logistics_spec.json"
        mon_path = self.root / "mongol_and_ai_spec.json"
        log_path.write_text(json.dumps(_valid_logistics_spec()), encoding="utf-8")
        mon_path.write_text(json.dumps(_valid_mongol_ai_spec()), encoding="utf-8")

        log_nut = compile_logistics_nut(log_path)
        mon_nut = compile_mongol_ai_nut(mon_path)

        self.assertIn("::m2ex_logistics", log_nut)
        self.assertIn("step_faction_turn", log_nut)
        self.assertIn("attempt_unit_refit", log_nut)
        self.assertIn("allocate_royal_to_province", log_nut)
        self.assertIn('"blacksmith"', log_nut)

        self.assertIn("::m2ex_mongol_ai", mon_nut)
        self.assertIn("on_conquer_faction", mon_nut)
        self.assertIn("step_vassal_tribute", mon_nut)
        self.assertIn("check_decline_resurrection", mon_nut)
        self.assertIn("plan_ai_actions", mon_nut)
        # Higher priority fort node (Kiev priority=9) must precede Smolensk (priority=5)
        self.assertLess(mon_nut.index("Kiev_Province"), mon_nut.index("Smolensk_Province"))

        mod_dir = self.root / "test_m2ex_mod"
        written = write_nut_modules(mod_dir, logistics_spec=log_path, mongol_ai_spec=mon_path)
        self.assertEqual(set(written.keys()), {"m2ex_logistics.nut", "m2ex_mongol_ai.nut"})
        for p in written.values():
            raw = p.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"))

        # Run M2EX linter Squirrel checks on generated modules
        (mod_dir / "data").mkdir(parents=True, exist_ok=True)
        (mod_dir / "data" / "export_descr_unit.txt").write_text("", encoding="utf-8")
        report = validate_mod_dir(mod_dir, FactoryConfig.default(dev_root=self.root))
        squirrel_errors = [e for e in report.errors if e["category"] == "squirrel"]
        self.assertEqual(squirrel_errors, [])

    def test_nut_compiler_rejects_invalid_specs(self) -> None:
        bad_log = _valid_logistics_spec()
        bad_log["royal_stockpile"]["authority"]["heir"] = 0.05
        bad_log["royal_stockpile"]["authority"]["family_general"] = 0.9
        with self.assertRaises(ValueError):
            compile_logistics_nut(bad_log)

        bad_mon = _valid_mongol_ai_spec()
        bad_mon["ai_behavior"]["fort_nodes"].append({"region": "Dup", "x": 195, "y": 140, "priority": 3})
        with self.assertRaises(ValueError):
            compile_mongol_ai_nut(bad_mon)


if __name__ == "__main__":
    unittest.main()
