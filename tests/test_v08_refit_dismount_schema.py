"""Unit tests for M2EX Refit/Dismount spec & CUE/JSON Schema gate (docs/15)."""

from __future__ import annotations

import unittest

import orchestrator  # noqa: F401
from m2tw_core.schema_check import validate_refit_dismount_spec


def _valid_spec() -> dict:
    return {
        "schema_version": 1,
        "engine": "m2ex",
        "dismount": {"allow_outside_settlement": True, "exp_delta": 0},
        "refit": {"requires_settlement": True, "exp_delta": -1},
        "dismount_pairs": {
            "Feudal Knights": "Dismounted Feudal Knights",
            "Dismounted Feudal Knights": "Feudal Knights",
        },
        "refit_chains": {
            "Peasants": ["Town Militia", "Peasant Archers"],
            "Spear Militia": ["Sergeant Spearmen"],
        },
        "error_codes": {
            "OK": "E000",
            "NO_SCROLL": "E101",
            "NOT_IN_SETTLEMENT": "E201",
        },
    }


class TestRefitDismountSchema(unittest.TestCase):
    def test_valid_spec_passes(self) -> None:
        edus = {
            "Feudal Knights",
            "Dismounted Feudal Knights",
            "Peasants",
            "Town Militia",
            "Peasant Archers",
            "Spear Militia",
            "Sergeant Spearmen",
        }
        self.assertEqual(validate_refit_dismount_spec(_valid_spec(), edu_names=edus), [])

    def test_rejects_self_loop_and_asymmetry(self) -> None:
        spec = _valid_spec()
        spec["dismount_pairs"]["Peasants"] = "Peasants"
        spec["dismount_pairs"]["Dismounted Feudal Knights"] = "English Knights"
        spec["refit_chains"]["Peasants"] = ["Peasants", "Town Militia"]
        rules = {i.rule for i in validate_refit_dismount_spec(spec)}
        self.assertIn("refit.self_loop", rules)
        self.assertIn("refit.asymmetric_pair", rules)

    def test_rejects_unknown_edu_and_duplicate_error_code(self) -> None:
        spec = _valid_spec()
        spec["error_codes"]["DUP"] = "E101"
        issues = validate_refit_dismount_spec(spec, edu_names={"Peasants"})
        rules = {i.rule for i in issues}
        self.assertIn("refit.unknown_edu", rules)
        self.assertIn("refit.duplicate_error_code", rules)

    def test_rejects_invalid_error_code_format_and_non_city_refit(self) -> None:
        spec = _valid_spec()
        spec["refit"]["requires_settlement"] = False
        spec["error_codes"]["BAD"] = "ERR_1"
        issues = validate_refit_dismount_spec(spec)
        rules = {i.rule for i in issues}
        self.assertIn("const", rules)
        self.assertIn("pattern", rules)


if __name__ == "__main__":
    unittest.main()
