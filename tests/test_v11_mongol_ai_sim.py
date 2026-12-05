"""Unit tests for Mongol dual-path event & AI .nut planner simulator."""

from __future__ import annotations

import unittest

from orchestrator.mongol_ai_sim import AiArmySummary, FortNode, MongolState, plan_ai_actions


class TestMongolAndAiSimulator(unittest.TestCase):
    def test_mongol_westernize_unlocks_buildings(self) -> None:
        m = MongolState()
        route = m.on_conquer_faction("russia", "Moscow", ("Moscow", "Novgorod"), choice="westernize")
        self.assertEqual(route, "westernize")
        self.assertTrue(m.can_construct_building())
        self.assertEqual(m.step_vassal_tribute({"Moscow": {"melee_l1": 10.0}}), {})

    def test_mongol_vassal_tribute_and_resurrection_on_decline(self) -> None:
        m = MongolState(tribute_output_ratio=0.5, decline_region_threshold=3)
        m.on_conquer_faction("hungary", "Budapest", ("Budapest", "Bran"), choice="vassal")
        self.assertFalse(m.can_construct_building())

        gained = m.step_vassal_tribute({"Budapest": {"war_horse": 6.0}, "Bran": {"melee_l1": 4.0}})
        self.assertAlmostEqual(gained["war_horse"], 3.0)
        self.assertAlmostEqual(gained["melee_l1"], 2.0)

        self.assertEqual(m.check_decline_resurrection(mongol_region_count=5), [])
        revived = m.check_decline_resurrection(mongol_region_count=2)
        self.assertEqual([(r.faction_id, r.capital_province_id) for r in revived], [("hungary", "Budapest")])
        # Once resurrected, no further tribute is extracted.
        self.assertEqual(m.step_vassal_tribute({"Budapest": {"war_horse": 6.0}}), {})

    def test_ai_planner_refits_merges_and_prioritizes_forts(self) -> None:
        armies = [
            AiArmySummary("a1", "London", 10, in_settlement=True, has_refit_candidate=True),
            AiArmySummary("a2", "York", 8, in_settlement=False),
            AiArmySummary("a3", "York", 5, in_settlement=False),
        ]
        forts = [
            FortNode("York", 10, 20, priority=4),
            FortNode("Nottingham", 12, 22, priority=9),
            FortNode("Paris", 30, 40, priority=10),
        ]
        plan = plan_ai_actions(armies, forts, occupied_fort_regions={"York"}, owned_regions={"London", "York", "Nottingham"})
        self.assertEqual(plan["refits"], ["a1"])
        self.assertEqual(plan["merges"], [("a3", "a2")])
        self.assertEqual([f.region for f in plan["fort_targets"]], ["Nottingham"])


if __name__ == "__main__":
    unittest.main()
