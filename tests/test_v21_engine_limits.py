"""Unit tests for v2.1 Engine Limits registry and runtime-aware mod limits audit."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

FACTORY_ROOT = Path(__file__).resolve().parents[1]
if str(FACTORY_ROOT) not in sys.path:
    sys.path.insert(0, str(FACTORY_ROOT))

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_core.engine_limits import (
    DEFAULT_M2EX_VERSION,
    VERIFICATION_SOURCES,
    get_limit,
    list_limits,
    load_engine_limits,
)
from m2tw_linter.limits_audit import audit_mod_limits
from m2tw_linter.linter import lint_mod_dir
from orchestrator.mod_exporter import audit_mod_spec, compile_mod_from_spec_json
from orchestrator.pipeline import audit_capsule_limits, verify_mod_capsule


class TestV21EngineLimits(unittest.TestCase):
    def test_manifest_and_limit_lookups(self) -> None:
        manifest_path = Path(r"D:\M2TW_Dev\m2ex-data-vault\manifests\engine_limits.json")
        data = load_engine_limits(manifest_path if manifest_path.is_file() else None)
        self.assertEqual(data["m2ex_version"], DEFAULT_M2EX_VERSION)

        required_keys = {
            "cultures",
            "factions",
            "religions",
            "beliefs",
            "units_per_army",
            "armour_upgrade_gating",
            "trade_fleet_source",
            "default_recruitment_slots",
            "resource_role_source",
            "convert_culture",
            "building_dismantle",
            "building_downgrade",
            "building_sidegrade",
            "descr_skeleton_ex.txt",
            "etw_ship_flags",
            "road_wagon_model",
            "blood_pool_limit",
            "max_battle_teams",
            "max_players_per_team",
        }
        self.assertTrue(required_keys.issubset(set(data["limits"].keys())))

        for key, entry in data["limits"].items():
            self.assertIn(entry["verification_source"], VERIFICATION_SOURCES, key)

        vanilla_fac = get_limit("factions", runtime="vanilla", limits_data=data)
        self.assertEqual(vanilla_fac["value"]["max"], 31)
        m2ex_armour = get_limit("armour_upgrade_gating", runtime="m2ex", limits_data=data)
        self.assertEqual(m2ex_armour["value"]["mode"], "universal")
        self.assertEqual(m2ex_armour["value"]["max_levels"], 3)

        verified = list_limits(verification_source="verified_in_local_ex", limits_data=data)
        self.assertIn("trade_fleet_source", verified)
        self.assertIn("max_battle_teams", verified)
        documented = list_limits(verification_source="documented_m2ex_release", limits_data=data)
        self.assertIn("cultures", documented)
        self.assertIn("units_per_army", documented)

        with self.assertRaises(KeyError):
            get_limit("nonexistent_limit", limits_data=data)
        with self.assertRaises(ValueError):
            get_limit("factions", runtime="unknown_rt", limits_data=data)

    def test_audit_vanilla_rejects_relaxed_limits_and_m2ex_features(self) -> None:
        vanilla_ok = {
            "cultures": 5,
            "factions": 21,
            "religions": 5,
            "units_per_army": 20,
        }
        rep_ok = audit_mod_limits(vanilla_ok, target_runtime="vanilla")
        self.assertTrue(rep_ok.is_valid)
        self.assertEqual(rep_ok.issues, [])

        vanilla_bad = {
            "cultures": 9,
            "factions": 45,
            "religions": 8,
            "units_per_army": 40,
            "edu_unit_types": 550,
            "edb_building_trees": 150,
            "edb_levels_per_tree": 12,
            "edb_hidden_resources": 80,
            "regions": 250,
            "ex_files": ["data/descr_skeleton_ex.txt", "data/descr_toggles_ex.txt"],
            "armour_upgrade_gating": "universal",
        }
        rep_bad = audit_mod_limits(vanilla_bad, target_runtime="vanilla")
        self.assertFalse(rep_bad.is_valid)
        rule_ids = {i.rule_id for i in rep_bad.issues if i.severity == "error"}
        self.assertIn("limits.vanilla_culture_cap", rule_ids)
        self.assertIn("limits.vanilla_faction_cap", rule_ids)
        self.assertIn("limits.vanilla_religion_cap", rule_ids)
        self.assertIn("limits.vanilla_army_unit_cap", rule_ids)
        self.assertIn("limits.vanilla_edu_unit_cap", rule_ids)
        self.assertIn("limits.vanilla_edb_trees_cap", rule_ids)
        self.assertIn("limits.vanilla_edb_levels_cap", rule_ids)
        self.assertIn("limits.vanilla_hidden_resources_cap", rule_ids)
        self.assertIn("limits.vanilla_regions_cap", rule_ids)
        self.assertIn("limits.vanilla_m2ex_feature_unsupported", rule_ids)

    def test_audit_m2ex_allows_relaxations_and_checks_config_keys(self) -> None:
        m2ex_clean = {
            "cultures": 12,
            "factions": 45,
            "religions": 10,
            "units_per_army": 40,
            "ex_files": ["data/descr_skeleton_ex.txt", "data/descr_ex.txt", "data/descr_caps_ex.txt"],
            "descr_ex": {"max_factions": 45, "blood_pool_limit": 1024, "etw_ship_flags": 8},
            "descr_caps_ex": {
                "trade_fleet_source": "capability",
                "armour_upgrade_gating": "universal",
                "max_battle_teams": 4,
                "max_players_per_team": 7,
            },
            "armour_upgrade_levels": 3,
            "uses_trade_fleet": True,
        }
        rep_clean = audit_mod_limits(m2ex_clean, target_runtime="m2ex", m2ex_version="1.5.3.0")
        self.assertTrue(rep_clean.is_valid)
        self.assertEqual(rep_clean.issues, [])

        m2ex_missing_keys = {
            "cultures": 10,
            "factions": 40,
            "units_per_army": 40,
            "uses_trade_fleet": True,
            "blood_pool_limit": 4096,
            "max_battle_teams": 10,
            "max_players_per_team": 9,
            "etw_ship_flags": 20,
            "road_wagon_model": 5,
            "armour_upgrade_gating": "universal",
            "armour_upgrade_levels": 4,
        }
        rep_warn = audit_mod_limits(m2ex_missing_keys, target_runtime="m2ex", m2ex_version="1.5.3.0")
        self.assertTrue(rep_warn.is_valid)  # warnings/info only, no errors
        warn_ids = {i.rule_id for i in rep_warn.issues if i.severity == "warning"}
        self.assertIn("limits.m2ex_missing_max_factions", warn_ids)
        self.assertIn("limits.m2ex_missing_caps_key", warn_ids)
        self.assertIn("limits.m2ex_blood_pool_cap", warn_ids)
        self.assertIn("limits.m2ex_battle_teams_range", warn_ids)
        self.assertIn("limits.m2ex_players_per_team_range", warn_ids)
        self.assertIn("limits.m2ex_etw_ship_flags_cap", warn_ids)
        self.assertIn("limits.m2ex_road_wagon_cap", warn_ids)
        self.assertIn("limits.m2ex_armour_upgrade_cap", warn_ids)

    def test_directory_lint_and_orchestrator_hooks(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            mod_dir = root / "mod"
            data_dir = mod_dir / "data"
            data_dir.mkdir(parents=True)

            # 8 cultures (>7) and 32 factions (>31) + descr_skeleton_ex.txt
            (data_dir / "descr_cultures.txt").write_text(
                "\n".join(f"culture c{i}" for i in range(8)) + "\n",
                encoding="utf-8",
            )
            (data_dir / "descr_sm_factions.txt").write_text(
                "\n".join(f"faction f{i}\nculture c{i % 8}" for i in range(32)) + "\n",
                encoding="utf-8",
            )
            (data_dir / "descr_skeleton_ex.txt").write_text("; ex skeletons\n", encoding="utf-8")

            van_rep = lint_mod_dir(mod_dir, target_runtime="vanilla")
            self.assertFalse(van_rep.is_valid)
            van_rules = {i.rule_id for i in van_rep.issues}
            self.assertIn("limits.vanilla_culture_cap", van_rules)
            self.assertIn("limits.vanilla_faction_cap", van_rules)
            self.assertIn("limits.vanilla_m2ex_feature_unsupported", van_rules)

            m2ex_rep = verify_mod_capsule(mod_dir, target_runtime="m2ex", m2ex_version="1.5.3.0")
            self.assertTrue(m2ex_rep.is_valid)
            self.assertIn("limits.m2ex_missing_max_factions", {i.rule_id for i in m2ex_rep.issues})

            # Orchestrator mod_exporter hooks
            cfg = FactoryConfig(
                factory_root=FACTORY_ROOT,
                data_vault=root / "dv",
                media_vault=root / "mv",
                inbox_dir=root / "in",
                projects_dir=root / "pr",
            )
            cfg.ensure_dirs()
            spec = {
                "schema_version": "m2ex.mod_spec.v1",
                "cultures": 10,
                "factions": 40,
                "descr_ex": {"max_factions": 40},
                "descr_caps_ex": {"trade_fleet_source": "capability"},
                "edu": {"units": []},
            }
            self.assertFalse(audit_mod_spec(spec, target_runtime="vanilla").is_valid)
            self.assertTrue(audit_capsule_limits(spec, target_runtime="m2ex", m2ex_version="1.5.3.0").is_valid)

            out_compiled = root / "compiled"
            comp_res = compile_mod_from_spec_json(
                cfg, spec, out_compiled, target_runtime="m2ex", m2ex_version="1.5.3.0"
            )
            self.assertIn("limits_audit", comp_res)
            self.assertTrue(comp_res["limits_audit"]["is_valid"])
