"""Unit tests for M2EX Logistics & Mongol/AI schemas (docs/14, blueprint 07)."""

from __future__ import annotations

import unittest

import orchestrator  # noqa: F401
from m2tw_core.schema_check import validate_logistics_spec, validate_mongol_and_ai_spec


def _valid_logistics() -> dict:
    return {
        "schema_version": 1,
        "engine": "m2ex",
        "resources": {"iron": {"engine_resource": "iron", "base_growth": 1}},
        "goods": {"melee_l1": {"category": "melee", "tier": 1, "trade_value": 50}},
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


def _valid_mongol_ai() -> dict:
    return {
        "schema_version": 1,
        "engine": "m2ex",
        "ai_behavior": {
            "refit_rotation": True,
            "merge_armies": True,
            "flank_or_assault": True,
            "fort_nodes": [{"region": "London_Province", "x": 100, "y": 150, "priority": 8}],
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


class TestLogisticsAndMongolSchemas(unittest.TestCase):
    def test_valid_specs_pass(self) -> None:
        self.assertEqual(validate_logistics_spec(_valid_logistics()), [])
        self.assertEqual(validate_mongol_and_ai_spec(_valid_mongol_ai()), [])

    def test_logistics_rejects_bad_authority_and_unknown_good(self) -> None:
        doc = _valid_logistics()
        doc["royal_stockpile"]["authority"]["heir"] = 0.2
        doc["royal_stockpile"]["authority"]["family_general"] = 0.8
        doc["recipes"][0]["outputs"] = {"unknown_gun": 1}
        rules = {i.rule for i in validate_logistics_spec(doc)}
        self.assertIn("logistics.authority_order", rules)
        self.assertIn("logistics.unknown_good", rules)

    def test_mongol_ai_rejects_duplicate_fort_coords(self) -> None:
        doc = _valid_mongol_ai()
        doc["ai_behavior"]["fort_nodes"].append({"region": "Other", "x": 100, "y": 150})
        rules = {i.rule for i in validate_mongol_and_ai_spec(doc)}
        self.assertIn("mongol_ai.duplicate_fort", rules)


if __name__ == "__main__":
    unittest.main()
