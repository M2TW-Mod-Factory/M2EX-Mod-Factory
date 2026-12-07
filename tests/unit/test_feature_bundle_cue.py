"""Unit tests for feature-gated CUE contracts in schema/engines/m2ex/features_bundle.cue."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = REPO_ROOT / "schema" / "engines" / "m2ex"


def _run_cue_vet(payload: dict, tmp_path: Path, name: str = "sample.json") -> subprocess.CompletedProcess[str]:
    sample_path = tmp_path / name
    sample_path.write_text(json.dumps(payload), encoding="utf-8")
    return subprocess.run(
        ["cue", "vet", "-d", "#FeatureGatedModSpec", "./schema/engines/m2ex/", str(sample_path)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_cue_vet_m2ex_package_passes() -> None:
    res = subprocess.run(
        ["cue", "vet", "./schema/engines/m2ex/"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, f"cue vet failed:\n{res.stderr}"


def test_no_features_and_disabled_features_pass(tmp_path: Path) -> None:
    res_empty = _run_cue_vet({"schema_version": "m2ex.mod_spec.v2"}, tmp_path, "no_features.json")
    assert res_empty.returncode == 0, res_empty.stderr

    res_disabled = _run_cue_vet(
        {
            "schema_version": "m2ex.mod_spec.v2",
            "features": {
                "aor_ethnicity": False,
                "hoi_logistics_refit": False,
                "reserve_tag_switch": False,
                "vassal_tribute_rebellion": False,
            },
        },
        tmp_path,
        "all_disabled.json",
    )
    assert res_disabled.returncode == 0, res_disabled.stderr


def test_all_features_enabled_valid_passes(tmp_path: Path) -> None:
    payload = {
        "schema_version": "m2ex.mod_spec.v2",
        "features": {
            "aor_ethnicity": True,
            "hoi_logistics_refit": True,
            "reserve_tag_switch": True,
            "vassal_tribute_rebellion": True,
        },
        "logistics": {
            "faction_ethnicity": {"england": "anglo_saxon"},
            "settlement_ethnicity": {"anglo_saxon": 0.75},
            "aor_units": {"London": ["Feudal Knights"]},
            "aor_to_standard_map": {"AoR Feudal Knights": "Feudal Knights"},
            "refit_chains": {"Mailed Knights": ["Feudal Knights"]},
            "equip_gated_units": {
                "Feudal Knights": {
                    "supply": 10,
                    "melee": 5,
                    "armor": 5,
                    "mount": 1,
                }
            },
            "vassal_tribute_ratio": 0.25,
            "decline_region_threshold": 3,
        },
        "reincarnation_rules": [
            {
                "faction": "mongols",
                "settlement": "Sarai",
                "min_turn": 40,
            }
        ],
    }
    res = _run_cue_vet(payload, tmp_path, "all_enabled_valid.json")
    assert res.returncode == 0, res.stderr


def test_aor_ethnicity_without_settlement_ethnicity_fails(tmp_path: Path) -> None:
    payload = {
        "features": {"aor_ethnicity": True},
        "logistics": {
            "faction_ethnicity": {"england": "anglo_saxon"},
            "aor_units": {"London": ["Feudal Knights"]},
            "aor_to_standard_map": {},
        },
    }
    res = _run_cue_vet(payload, tmp_path, "missing_settlement_ethnicity.json")
    assert res.returncode != 0
    assert "settlement_ethnicity" in res.stderr


def test_aor_ethnicity_empty_settlement_ethnicity_fails(tmp_path: Path) -> None:
    payload = {
        "features": {"aor_ethnicity": True},
        "logistics": {
            "faction_ethnicity": {"england": "anglo_saxon"},
            "settlement_ethnicity": {},
            "aor_units": {"London": ["Feudal Knights"]},
            "aor_to_standard_map": {},
        },
    }
    res = _run_cue_vet(payload, tmp_path, "empty_settlement_ethnicity.json")
    assert res.returncode != 0
    assert "settlement_ethnicity" in res.stderr


def test_hoi_logistics_refit_rejects_unknown_goods_key(tmp_path: Path) -> None:
    payload = {
        "features": {"hoi_logistics_refit": True},
        "logistics": {
            "refit_chains": {"Peasants": ["Spearmen"]},
            "equip_gated_units": {
                "Spearmen": {"supply": 2, "laser_rifle": 1},
            },
        },
    }
    res = _run_cue_vet(payload, tmp_path, "invalid_goods_key.json")
    assert res.returncode != 0
    assert "laser_rifle" in res.stderr


def test_reserve_tag_switch_requires_non_empty_reincarnation_rules(tmp_path: Path) -> None:
    payload = {
        "features": {"reserve_tag_switch": True},
        "reincarnation_rules": [],
    }
    res = _run_cue_vet(payload, tmp_path, "empty_reincarnation_rules.json")
    assert res.returncode != 0
    assert "reincarnation_rules" in res.stderr


@pytest.mark.parametrize(
    "bad_logistics",
    [
        {"vassal_tribute_ratio": 0, "decline_region_threshold": 2},
        {"vassal_tribute_ratio": 1.5, "decline_region_threshold": 2},
        {"vassal_tribute_ratio": 0.2, "decline_region_threshold": 0},
    ],
)
def test_vassal_tribute_rebellion_bounds(tmp_path: Path, bad_logistics: dict) -> None:
    payload = {
        "features": {"vassal_tribute_rebellion": True},
        "logistics": bad_logistics,
    }
    res = _run_cue_vet(payload, tmp_path, "bad_vassal.json")
    assert res.returncode != 0
