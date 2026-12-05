"""Canonical Vanilla M2TW vs. M2EX engine limits and relaxation registry."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "m2ex-engine-limits/v1"
DEFAULT_M2EX_VERSION = "1.5.3.0"
DEFAULT_M2EX_RELEASE = "REX/M2EX HD Hotfix #1"

VERIFICATION_SOURCES = ("verified_in_local_ex", "documented_m2ex_release")
SUPPORTED_RUNTIMES = ("vanilla", "m2ex")


def _entry(
    *,
    category: str,
    vanilla: Any,
    m2ex: Any,
    verification_source: str,
    config_file: str | None = None,
    config_key: str | None = None,
    local_ex_value: Any = None,
    notes: str = "",
) -> dict[str, Any]:
    if verification_source not in VERIFICATION_SOURCES:
        raise ValueError(f"Unsupported verification_source: {verification_source}")
    return {
        "category": category,
        "vanilla": vanilla,
        "m2ex": m2ex,
        "verification_source": verification_source,
        "config_file": config_file,
        "config_key": config_key,
        "local_ex_value": local_ex_value,
        "notes": notes,
    }


DEFAULT_ENGINE_LIMITS: dict[str, Any] = {
    "schema": SCHEMA_VERSION,
    "m2ex_version": DEFAULT_M2EX_VERSION,
    "official_release": DEFAULT_M2EX_RELEASE,
    "limits": {
        "cultures": _entry(
            category="campaign",
            vanilla={"max": 7, "base_count": 5, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/descr_cultures.txt",
            notes="Vanilla M2TW has 5 base cultures and a hardcoded cap of 7; M2EX removes the cap.",
        ),
        "factions": _entry(
            category="campaign",
            vanilla={"max": 31, "hardcoded": True},
            m2ex={"max": None, "uncapped": True, "recommended_practical_max": 65},
            verification_source="verified_in_local_ex",
            config_file="data/descr_ex.txt",
            config_key="max_factions",
            local_ex_value=31,
            notes="Controlled via `max_factions` in `data/descr_ex.txt` (local default 31).",
        ),
        "religions": _entry(
            category="campaign",
            vanilla={"max": 6, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/descr_religions.txt",
            notes="Vanilla caps religions/beliefs at 6; M2EX uncapped (catholic/islam hardcoded mechanics remain).",
        ),
        "beliefs": _entry(
            category="campaign",
            vanilla={"max": 6, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/descr_beliefs.txt",
            notes="Alias/companion to `religions` for belief definitions in `descr_beliefs.txt`.",
        ),
        "units_per_army": _entry(
            category="army",
            vanilla={"max": 20, "modes": ["20/20"]},
            m2ex={"max": 40, "modes": ["20/20", "20/40", "40/40"]},
            verification_source="documented_m2ex_release",
            notes="REX/M2EX HD supports 20/20, 20/40, and 40/40 strat/battle unit limits.",
        ),
        "edu_unit_types": _entry(
            category="units",
            vanilla={"max": 500, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/export_descr_unit.txt",
            notes="Vanilla M2TW enforces a hardcoded 500-unit ceiling in export_descr_unit.txt; M2EX removes the cap.",
        ),
        "edb_building_trees": _entry(
            category="buildings",
            vanilla={"max": 128, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/export_descr_buildings.txt",
            notes="Vanilla M2TW caps building trees at 128 in export_descr_buildings.txt; M2EX expands/removes the cap.",
        ),
        "edb_levels_per_tree": _entry(
            category="buildings",
            vanilla={"max": 9, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/export_descr_buildings.txt",
            notes="Vanilla M2TW caps building levels per tree at 9; M2EX expands/removes the cap.",
        ),
        "edb_hidden_resources": _entry(
            category="buildings",
            vanilla={"max": 64, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/export_descr_buildings.txt",
            notes="Vanilla M2TW caps hidden_resources at 64; M2EX expands/removes the cap.",
        ),
        "regions": _entry(
            category="campaign",
            vanilla={"max": 199, "map_max_px": 510, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/world/maps/base/descr_regions.txt",
            notes="Vanilla M2TW caps total regions around 199 (map_regions <= 510x510 px); M2EX removes the cap.",
        ),
        "trait_levels": _entry(
            category="characters",
            vanilla={"max": 9, "max_affects_per_trigger": 10, "max_ancillaries": 8, "hardcoded": True},
            m2ex={"max": None, "uncapped": True},
            verification_source="documented_m2ex_release",
            config_file="data/export_descr_character_traits.txt",
            notes="Vanilla caps trait levels at 9, trigger affects at 10, ancillaries at 8; M2EX removes trait/trigger caps.",
        ),
        "armour_upgrade_gating": _entry(
            category="units",
            vanilla={"mode": "per_unit"},
            m2ex={"mode": "universal", "max_levels": 3, "allowed_modes": ["per_unit", "universal"]},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="armour_upgrade_gating",
            local_ex_value="universal",
            notes="M2EX supports universal armour upgrade gating up to 3 levels in `descr_caps_ex.txt`.",
        ),
        "trade_fleet_source": _entry(
            category="campaign",
            vanilla={"supported": False},
            m2ex={"supported": True, "default": "capability"},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="trade_fleet_source",
            local_ex_value="capability",
            notes="Verified in local `descr_caps_ex.txt`.",
        ),
        "default_recruitment_slots": _entry(
            category="settlement",
            vanilla={"supported": False, "hardcoded": True},
            m2ex={"supported": True, "default": 0},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="default_recruitment_slots",
            local_ex_value=0,
            notes="Verified in local `descr_caps_ex.txt` (`0` uses vanilla settlement-level defaults).",
        ),
        "resource_role_source": _entry(
            category="campaign",
            vanilla={"supported": False},
            m2ex={"supported": True, "default": "data_only"},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="resource_role_source",
            local_ex_value="data_only",
            notes="Verified in local `descr_caps_ex.txt`.",
        ),
        "convert_culture": _entry(
            category="buildings",
            vanilla={"supported": False},
            m2ex={"supported": True, "default": "enabled", "companion_key": "convert_culture_cost_factor"},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="convert_culture",
            local_ex_value="enabled",
            notes="Verified in local `descr_caps_ex.txt`.",
        ),
        "building_dismantle": _entry(
            category="buildings",
            vanilla={"supported": False},
            m2ex={"supported": True, "default": "timed"},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="building_dismantle",
            local_ex_value="timed",
            notes="Verified in local `descr_caps_ex.txt`.",
        ),
        "building_downgrade": _entry(
            category="buildings",
            vanilla={"supported": False},
            m2ex={"supported": True, "default": "enabled", "companion_key": "downgrade_cost_factor"},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="building_downgrade",
            local_ex_value="enabled",
            notes="Verified in local `descr_caps_ex.txt`.",
        ),
        "building_sidegrade": _entry(
            category="buildings",
            vanilla={"supported": False},
            m2ex={"supported": True, "default": "enabled", "companion_key": "sidegrade_cost_factor"},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="building_sidegrade",
            local_ex_value="enabled",
            notes="Verified in local `descr_caps_ex.txt`.",
        ),
        "descr_skeleton_ex.txt": _entry(
            category="animations",
            vanilla={"supported": False},
            m2ex={"supported": True},
            verification_source="documented_m2ex_release",
            config_file="data/descr_skeleton_ex.txt",
            notes="M2EX-only extended skeleton definitions file.",
        ),
        "etw_ship_flags": _entry(
            category="naval",
            vanilla={"supported": False, "max": 0},
            m2ex={"supported": True, "max": 16},
            verification_source="verified_in_local_ex",
            config_file="data/descr_ex.txt",
            config_key="etw_ship_flags",
            local_ex_value=False,
            notes="Present in local `descr_ex.txt`; supports up to 16 ship flags when enabled.",
        ),
        "road_wagon_model": _entry(
            category="campaign",
            vanilla={"supported": False, "max": 0},
            m2ex={"supported": True, "max": 4},
            verification_source="documented_m2ex_release",
            config_file="data/descr_ex.txt",
            notes="M2EX supports up to 4 road wagon models (companion `road_wagon_shadows` in `descr_ex.txt`).",
        ),
        "blood_pool_limit": _entry(
            category="battle",
            vanilla={"default": 192, "hardcoded": True},
            m2ex={"default": 192, "max": 2048},
            verification_source="verified_in_local_ex",
            config_file="data/descr_ex.txt",
            config_key="blood_pool_limit",
            local_ex_value=192,
            notes="Verified in local `descr_ex.txt` (default 192, M2EX max 2048).",
        ),
        "max_battle_teams": _entry(
            category="battle",
            vanilla={"min": 2, "max": 2, "hardcoded": True},
            m2ex={"min": 2, "max": 8, "default": 4},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="max_battle_teams",
            local_ex_value=4,
            notes="Verified in local `descr_caps_ex.txt` (range 2-8).",
        ),
        "max_players_per_team": _entry(
            category="battle",
            vanilla={"min": 1, "max": 4, "hardcoded": True},
            m2ex={"min": 1, "max": 7, "default": 7},
            verification_source="verified_in_local_ex",
            config_file="data/descr_caps_ex.txt",
            config_key="max_players_per_team",
            local_ex_value=7,
            notes="Verified in local `descr_caps_ex.txt` (range 1-7).",
        ),
    },
}


def default_manifest_path(data_vault: Path | str | None = None) -> Path:
    """Resolve the canonical `engine_limits.json` path inside `m2ex-data-vault/manifests/`."""
    if data_vault is not None:
        return Path(data_vault) / "manifests" / "engine_limits.json"
    from m2tw_core.config import FactoryConfig

    return FactoryConfig.load().data_vault / "manifests" / "engine_limits.json"


def load_engine_limits(manifest_path: Path | str | None = None) -> dict[str, Any]:
    """Load engine limits from `engine_limits.json` if present, else return `DEFAULT_ENGINE_LIMITS`."""
    path = Path(manifest_path) if manifest_path is not None else default_manifest_path()
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return json.loads(json.dumps(DEFAULT_ENGINE_LIMITS))


def write_engine_limits_manifest(
    manifest_path: Path | str | None = None,
    limits_data: dict[str, Any] | None = None,
) -> Path:
    """Write `engine_limits.json` to disk and return its path."""
    path = Path(manifest_path) if manifest_path is not None else default_manifest_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = limits_data or DEFAULT_ENGINE_LIMITS
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def get_limit(
    key: str,
    *,
    runtime: str | None = None,
    limits_data: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Look up a limit entry by key, optionally projecting `runtime` ('vanilla' | 'm2ex')."""
    data = limits_data or load_engine_limits()
    limits = data.get("limits") or {}
    if key not in limits:
        raise KeyError(f"Unknown engine limit key: {key!r}")
    entry = dict(limits[key])
    if runtime is not None:
        rt = runtime.strip().lower()
        if rt not in SUPPORTED_RUNTIMES:
            raise ValueError(f"Unsupported runtime {runtime!r}; expected one of {SUPPORTED_RUNTIMES}")
        return {
            "key": key,
            "runtime": rt,
            "value": entry.get(rt),
            "verification_source": entry.get("verification_source"),
            "config_file": entry.get("config_file"),
            "config_key": entry.get("config_key"),
            "notes": entry.get("notes", ""),
        }
    return entry


def list_limits(
    *,
    verification_source: str | None = None,
    category: str | None = None,
    limits_data: dict[str, Any] | None = None,
) -> dict[str, dict[str, Any]]:
    """Return all limit entries, optionally filtered by `verification_source` or `category`."""
    if verification_source is not None and verification_source not in VERIFICATION_SOURCES:
        raise ValueError(f"Unsupported verification_source: {verification_source!r}")
    data = limits_data or load_engine_limits()
    limits = data.get("limits") or {}
    out: dict[str, dict[str, Any]] = {}
    for k, v in limits.items():
        if verification_source is not None and v.get("verification_source") != verification_source:
            continue
        if category is not None and v.get("category") != category:
            continue
        out[k] = v
    return out
