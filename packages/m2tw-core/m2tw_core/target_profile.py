"""Declarative TargetProfile definitions for Vanilla M2TW 1.5 and M2EX 1.5.3.0."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from m2tw_core.engine_limits import (
    DEFAULT_M2EX_VERSION,
    load_engine_limits,
)

SUPPORTED_PROFILE_IDS: tuple[str, ...] = ("vanilla_1.5", "m2ex_1.5.3.0")

_PROFILE_ALIASES: dict[str, str] = {
    "vanilla": "vanilla_1.5",
    "vanilla_1.5": "vanilla_1.5",
    "m2ex": "m2ex_1.5.3.0",
    "m2ex_1.5.3.0": "m2ex_1.5.3.0",
}

_M2EX_EX_SCHEMAS: tuple[str, ...] = (
    "descr_ex.txt",
    "descr_caps_ex.txt",
    "descr_skeleton_ex.txt",
    "descr_water_ex.txt",
    "descr_water_effects_ex.txt",
    "descr_strategy_lighting_ex.txt",
    "descr_campaign_ai_db_ex.xml",
)


@dataclass(frozen=True)
class TargetProfile:
    """Read-only engine target specification consumed by linters, auditors, and compilers."""

    profile_id: str
    runtime: str
    engine_version: str
    supports_squirrel: bool
    supports_ex_configs: bool
    max_cultures: int | None
    max_factions: int | None
    max_religions: int | None
    max_units_per_army: int
    max_edu_unit_types: int | None
    max_edb_building_trees: int | None
    max_edb_levels_per_tree: int | None
    max_edb_hidden_resources: int | None
    max_regions: int | None
    max_battle_teams: int
    max_players_per_team: int
    max_blood_pool_limit: int
    short_hash_len: int = 12
    max_rel_path_len: int = 200
    ex_schemas: tuple[str, ...] = ()
    limits: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable dictionary representation of this profile."""
        data = asdict(self)
        data["ex_schemas"] = list(self.ex_schemas)
        return data


def list_target_profiles() -> tuple[str, ...]:
    """Return canonical supported target profile identifiers."""
    return SUPPORTED_PROFILE_IDS


def _extract_runtime_limits(limits_doc: dict[str, Any], runtime: str) -> dict[str, Any]:
    raw_limits = limits_doc.get("limits") or {}
    projected: dict[str, Any] = {}
    for key, entry in raw_limits.items():
        if isinstance(entry, dict) and runtime in entry:
            projected[key] = entry[runtime]
    return projected


def _max_from(projected: dict[str, Any], key: str, default: int | None) -> int | None:
    entry = projected.get(key)
    if isinstance(entry, dict) and "max" in entry:
        val = entry["max"]
        return int(val) if val is not None else None
    return default


def _build_profile(canonical_id: str, limits_doc: dict[str, Any], overrides: dict[str, Any] | None = None) -> TargetProfile:
    is_m2ex = canonical_id == "m2ex_1.5.3.0"
    runtime = "m2ex" if is_m2ex else "vanilla"
    projected = _extract_runtime_limits(limits_doc, runtime)
    ov = overrides or {}

    base: dict[str, Any] = {
        "profile_id": canonical_id,
        "runtime": runtime,
        "engine_version": str(limits_doc.get("m2ex_version") or DEFAULT_M2EX_VERSION) if is_m2ex else "1.5",
        "supports_squirrel": is_m2ex,
        "supports_ex_configs": is_m2ex,
        "max_cultures": _max_from(projected, "cultures", None if is_m2ex else 7),
        "max_factions": _max_from(projected, "factions", None if is_m2ex else 31),
        "max_religions": _max_from(projected, "religions", None if is_m2ex else 6),
        "max_units_per_army": int(_max_from(projected, "units_per_army", 40 if is_m2ex else 20) or (40 if is_m2ex else 20)),
        "max_edu_unit_types": _max_from(projected, "edu_unit_types", None if is_m2ex else 500),
        "max_edb_building_trees": _max_from(projected, "edb_building_trees", None if is_m2ex else 128),
        "max_edb_levels_per_tree": _max_from(projected, "edb_levels_per_tree", None if is_m2ex else 9),
        "max_edb_hidden_resources": _max_from(projected, "edb_hidden_resources", None if is_m2ex else 64),
        "max_regions": _max_from(projected, "regions", None if is_m2ex else 199),
        "max_battle_teams": int(_max_from(projected, "max_battle_teams", 8 if is_m2ex else 2) or (8 if is_m2ex else 2)),
        "max_players_per_team": int(_max_from(projected, "max_players_per_team", 7 if is_m2ex else 4) or (7 if is_m2ex else 4)),
        "max_blood_pool_limit": int(_max_from(projected, "blood_pool_limit", 2048 if is_m2ex else 192) or (2048 if is_m2ex else 192)),
        "short_hash_len": 12,
        "max_rel_path_len": 200,
        "ex_schemas": _M2EX_EX_SCHEMAS if is_m2ex else (),
        "limits": projected,
    }
    for key, val in ov.items():
        if key in base:
            base[key] = tuple(val) if key == "ex_schemas" and isinstance(val, list) else val
    return TargetProfile(**base)


def load_target_profile(
    profile_id: str = "m2ex_1.5.3.0",
    *,
    profiles_dir: Path | str | None = None,
    limits_manifest_path: Path | str | None = None,
) -> TargetProfile:
    """Load a declarative ``TargetProfile`` for ``vanilla_1.5`` or ``m2ex_1.5.3.0``."""
    raw_id = str(profile_id or "").strip().lower()
    canonical = _PROFILE_ALIASES.get(raw_id)
    if canonical is None:
        raise ValueError(
            f"Unsupported target profile {profile_id!r}; expected one of {SUPPORTED_PROFILE_IDS}"
        )

    overrides: dict[str, Any] | None = None
    if profiles_dir is not None:
        json_path = Path(profiles_dir) / f"{canonical}.json"
        if json_path.is_file():
            overrides = json.loads(json_path.read_text(encoding="utf-8"))

    limits_doc = load_engine_limits(limits_manifest_path)
    return _build_profile(canonical, limits_doc, overrides=overrides)
