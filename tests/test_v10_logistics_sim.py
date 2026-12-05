"""Unit tests for pure-Python provincial logistics, Royal Stockpile & Refit simulator."""

from __future__ import annotations

import unittest

from orchestrator.logistics_sim import (
    FactionLogistics,
    ProvinceState,
    Recipe,
    UnitInstance,
    allocate_royal_to_province,
    apply_king_death_penalty,
    attempt_unit_refit,
    step_faction_turn,
    trade_arms,
)


class TestLogisticsSimulator(unittest.TestCase):
    def test_production_tax_cap_and_neighbor_overflow_to_royal(self) -> None:
        faction = FactionLogistics("england")
        provs = {
            "london": ProvinceState(
                province_id="london",
                owner="england",
                cap=10.0,
                tax_share=0.2,
                transport_weight=1.0,
                neighbors=("york", "caen"),
                resources=("iron",),
                buildings={"blacksmith": 1},
                stock={"melee_l1": 8.0},
            ),
            "york": ProvinceState(
                province_id="york",
                owner="england",
                cap=10.0,
                transport_weight=3.0,
                stock={"melee_l1": 9.0},
            ),
            "caen": ProvinceState(
                province_id="caen",
                owner="england",
                cap=10.0,
                transport_weight=1.0,
                besieged=True,
                stock={"melee_l1": 0.0},
            ),
        }
        recipes = [Recipe("blacksmith", 1, {"iron": 1.0}, {"melee_l1": 10.0}, "iron")]
        wasted = step_faction_turn(faction, provs, recipes, natural_growth={"iron": 1.0})
        self.assertEqual(wasted, {})
        # Produced 10 melee_l1 -> 2 tax to royal, 8 net to london (8+8=16 -> cap 10, excess 6).
        # Only york is unbesieged neighbor (headroom 1.0), so york gets 1.0 and 5.0 overflows to royal.
        self.assertAlmostEqual(provs["london"].stock["melee_l1"], 10.0)
        self.assertAlmostEqual(provs["york"].stock["melee_l1"], 10.0)
        self.assertAlmostEqual(provs["caen"].stock["melee_l1"], 0.0)
        self.assertAlmostEqual(faction.royal_stockpile["melee_l1"], 7.0)

    def test_royal_allocation_authority_and_king_death_penalty(self) -> None:
        faction = FactionLogistics("england", royal_stockpile={"melee_l1": 100.0})
        prov = ProvinceState("york", "england", cap=80.0, stock={"melee_l1": 10.0})

        self.assertAlmostEqual(allocate_royal_to_province(faction, prov, "melee_l1", "other_general"), 0.0)
        self.assertAlmostEqual(allocate_royal_to_province(faction, prov, "melee_l1", "family_general"), 10.0)
        self.assertAlmostEqual(allocate_royal_to_province(faction, prov, "melee_l1", "heir"), 45.0)
        self.assertAlmostEqual(prov.stock["melee_l1"], 65.0)

        self.assertAlmostEqual(apply_king_death_penalty(prov, "natural"), 0.0)
        self.assertAlmostEqual(apply_king_death_penalty(prov, "victory"), 40.0)
        self.assertAlmostEqual(prov.stock["melee_l1"], 25.0)
        self.assertAlmostEqual(apply_king_death_penalty(prov, "defeat"), 25.0)
        self.assertAlmostEqual(prov.stock["melee_l1"], 0.0)

    def test_diplomacy_arms_trade_and_atomic_refit(self) -> None:
        seller = FactionLogistics("england", money=0.0, royal_stockpile={"firearm_l1": 10.0})
        buyer = FactionLogistics("france", money=250.0)
        traded = trade_arms(seller, buyer, "firearm_l1", qty=8.0, unit_price=50.0)
        self.assertAlmostEqual(traded, 5.0)
        self.assertAlmostEqual(seller.money, 250.0)
        self.assertAlmostEqual(buyer.royal_stockpile["firearm_l1"], 5.0)

        prov = ProvinceState("london", "england", cap=50.0, buildings={"barracks": 1}, stock={"melee_l1": 2.0})
        unit = UnitInstance("Spear Militia", experience=3, soldiers=75, soldiers_max=150)

        ok, code, _ = attempt_unit_refit(unit, "Sergeant Spearmen", 60, prov, False, {"melee_l1": 1.0})
        self.assertFalse(ok)
        self.assertEqual(code, "E201_NOT_IN_SETTLEMENT")
        self.assertAlmostEqual(prov.stock["melee_l1"], 2.0)

        ok, code, new_u = attempt_unit_refit(unit, "Sergeant Spearmen", 60, prov, True, {"melee_l1": 1.0}, "barracks")
        self.assertTrue(ok)
        self.assertEqual(code, "E000_OK")
        self.assertEqual(new_u.experience, 2)
        self.assertEqual(new_u.soldiers, 30)
        self.assertAlmostEqual(prov.stock["melee_l1"], 1.0)


if __name__ == "__main__":
    unittest.main()
