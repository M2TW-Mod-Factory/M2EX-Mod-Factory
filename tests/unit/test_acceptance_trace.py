"""Unit tests for acceptance test plan generation and system.log.txt trace analysis."""

from __future__ import annotations

import unittest

from orchestrator.acceptance_trace import analyze_system_log, generate_acceptance_test_plan


class TestAcceptanceTrace(unittest.TestCase):
    def test_generate_plan_and_trace_pass_and_fail(self) -> None:
        spec = {
            "mod_id": "kurland_exp",
            "new_factions": [{"faction": "teutonic_order"}],
            "reserve_factions": [{"faction": "kurland"}],
            "custom_units": [{"type": "Kurland Musketeers"}],
            "reincarnation_rules": [{"faction": "kurland", "min_turn": 4, "settlement": "Riga_Province"}],
            "rearm_chains": {"Baltic Spearmen": ["Kurland Musketeers"]},
        }
        plan = generate_acceptance_test_plan(spec)
        self.assertTrue(plan["ok"])
        self.assertIn("Kurland Musketeers", plan["markdown"])
        self.assertTrue(any(s["id"] == "tag_switch_0" for s in plan["steps"]))

        good_log = (
            "10:00:00.100 [info] [M2EX-Mod-Factory] registered custom unit\n"
            "10:01:00.200 [info] [M2EX-Rebirth] Activated kurland at Riga_Province (player handed over)\n"
            "10:02:00.300 [info] [M2EX-Rearm] Converted unit to Kurland Musketeers (cost=300)\n"
        )
        ok_rep = analyze_system_log(good_log, spec)
        self.assertTrue(ok_rep["ok"])
        self.assertEqual(ok_rep["fatal_asserts"], [])

        bad_log = (
            "10:00:00.100 [core.assert] [fatal] ASSERT FAILED: src\\game\\UI\\faction_scrolls.cpp(1939): No win condition\n"
            "10:00:01.000 [core.assert] [error] DATA: src\\game\\data\\BuildingRegistry.cpp(59)\n"
        )
        bad_rep = analyze_system_log(bad_log, spec)
        self.assertFalse(bad_rep["ok"])
        self.assertEqual(len(bad_rep["fatal_asserts"]), 1)
        self.assertEqual(bad_rep["building_ownership_errors_count"], 1)

        playtest_log = (
            "10:00:00.100 [script.squirrel] [error] parameter 1 of 'get' has an invalid type\n"
            "10:00:00.200 [data.sound] [error] accent_types: wrong number of factions(24 vs 26 in factions_db\n"
            "10:00:00.300 [script.accessor] [warning] unit.armourLVL: refused - 1 is outside the range\n"
        )
        pt_rep = analyze_system_log(playtest_log, spec)
        self.assertFalse(pt_rep["ok"])
        self.assertEqual(len(pt_rep["squirrel_errors"]), 1)
        self.assertEqual(len(pt_rep["mod_data_errors"]), 1)
        self.assertEqual(len(pt_rep["accessor_warnings"]), 1)


if __name__ == "__main__":
    unittest.main()
