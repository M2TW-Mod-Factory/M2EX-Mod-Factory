"""Runtime-aware mod limits & M2EX relaxation auditor (`vanilla` vs `m2ex`)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from m2tw_core.contracts import DiagnosticIssue, DiagnosticReport, normalize_rel_path
from m2tw_core.engine_limits import (
    DEFAULT_M2EX_VERSION,
    SUPPORTED_RUNTIMES,
    load_engine_limits,
)

_CAPS_FEATURE_DEFAULTS: dict[str, str] = {
    "trade_fleet_source": "capability",
    "default_recruitment_slots": "0",
    "resource_role_source": "data_only",
    "convert_culture": "enabled",
    "building_dismantle": "timed",
    "building_downgrade": "enabled",
    "building_sidegrade": "enabled",
    "armour_upgrade_gating": "universal",
}


def _parse_kv_file(path: Path) -> dict[str, Any]:
    """Parse a simple `key value` M2EX config file (ignoring `;` comments)."""
    out: dict[str, Any] = {}
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        cleaned = raw.split(";", 1)[0].strip()
        if not cleaned or cleaned in ("{", "}"):
            continue
        parts = cleaned.split(None, 1)
        if len(parts) != 2:
            continue
        k, v = parts[0].strip(), parts[1].strip()
        v_low = v.lower()
        if v_low == "true":
            out[k] = True
        elif v_low == "false":
            out[k] = False
        else:
            try:
                out[k] = int(v)
            except ValueError:
                try:
                    out[k] = float(v)
                except ValueError:
                    out[k] = v
    return out


def _count_value(val: Any) -> int:
    if val is None:
        return 0
    if isinstance(val, bool):
        return int(val)
    if isinstance(val, (int, float)):
        return int(val)
    if isinstance(val, (list, tuple, set, dict)):
        return len(val)
    return 0


def _collect_from_mod_dir(root: Path) -> dict[str, Any]:
    """Extract limit-relevant counts and M2EX config keys from an assembled mod directory."""
    data_dir = root / "data"
    spec: dict[str, Any] = {
        "target_path": str(root),
        "ex_files": [],
        "descr_ex": {},
        "descr_caps_ex": {},
        "features": [],
    }
    if not data_dir.is_dir():
        return spec

    # Count cultures from descr_cultures.txt (or fallback to descr_sm_factions.txt)
    cultures_path = data_dir / "descr_cultures.txt"
    if cultures_path.is_file():
        txt = cultures_path.read_text(encoding="utf-8", errors="replace")
        found = re.findall(r"^\s*culture\s+(\S+)", txt, re.M | re.I)
        spec["cultures"] = len(set(c.lower() for c in found))

    factions_path = data_dir / "descr_sm_factions.txt"
    if factions_path.is_file():
        txt = factions_path.read_text(encoding="utf-8", errors="replace")
        facs = re.findall(r"^\s*faction\s+([^,\r\n]+)", txt, re.M | re.I)
        spec["factions"] = len(facs)
        if not spec.get("cultures"):
            cults = re.findall(r"^\s*culture\s+(\S+)", txt, re.M | re.I)
            spec["cultures"] = len(set(c.lower() for c in cults))

    for rel_file in ("descr_religions.txt", "descr_beliefs.txt"):
        rp = data_dir / rel_file
        if rp.is_file():
            txt = rp.read_text(encoding="utf-8", errors="replace")
            rels = re.findall(r"^\s*(?:religion|belief)\s+(\S+)", txt, re.M | re.I)
            key = "religions" if rel_file == "descr_religions.txt" else "beliefs"
            spec[key] = len(rels)

    edu_path = data_dir / "export_descr_unit.txt"
    if edu_path.is_file():
        txt = edu_path.read_text(encoding="utf-8", errors="replace")
        spec["edu_unit_types"] = len(re.findall(r"^\s*type\s+[^\r\n]+", txt, re.M | re.I))

    ex_files: list[str] = []
    for p in sorted(data_dir.iterdir()):
        if not p.is_file():
            continue
        low = p.name.lower()
        if low.endswith("_ex.txt") or low.endswith("_ex.xml"):
            ex_files.append(f"data/{p.name}")
    spec["ex_files"] = ex_files

    descr_ex_path = data_dir / "descr_ex.txt"
    if descr_ex_path.is_file():
        spec["descr_ex"] = _parse_kv_file(descr_ex_path)

    descr_caps_ex_path = data_dir / "descr_caps_ex.txt"
    if descr_caps_ex_path.is_file():
        spec["descr_caps_ex"] = _parse_kv_file(descr_caps_ex_path)

    return spec


def _normalize_spec(mod_spec: dict[str, Any] | Path | str) -> dict[str, Any]:
    if isinstance(mod_spec, (Path, str)):
        root = Path(mod_spec).resolve()
        if not root.is_dir():
            raise FileNotFoundError(f"Mod directory does not exist: {root}")
        return _collect_from_mod_dir(root)
    return dict(mod_spec)


def _collect_m2ex_markers(
    spec: dict[str, Any],
    descr_ex: dict[str, Any],
    descr_caps_ex: dict[str, Any],
    ex_files: list[str],
    features: list[str],
) -> list[tuple[str, str]]:
    """Collect M2EX-only files, features, and config keys present in a mod spec."""
    markers: list[tuple[str, str]] = []
    for ef in ex_files:
        low = ef.lower()
        if low.endswith("_ex.txt") or low.endswith("_ex.xml") or "descr_skeleton_ex" in low:
            markers.append((ef, f"M2EX-only extension file '{ef}'"))
    for feat in features:
        f_low = feat.lower()
        if f_low == "descr_skeleton_ex" or f_low.endswith("_ex") or f_low.endswith("_ex.txt") or f_low in _CAPS_FEATURE_DEFAULTS:
            markers.append(("mod_spec", f"M2EX-only feature '{feat}'"))

    if descr_ex:
        markers.append(("data/descr_ex.txt", "M2EX-only config 'descr_ex.txt'"))
    if descr_caps_ex:
        markers.append(("data/descr_caps_ex.txt", "M2EX-only config 'descr_caps_ex.txt'"))

    armour_gating = spec.get("armour_upgrade_gating") or descr_caps_ex.get("armour_upgrade_gating")
    if isinstance(armour_gating, str) and armour_gating.lower() == "universal":
        markers.append(("data/descr_caps_ex.txt", "M2EX universal armour_upgrade_gating"))

    etw_ship_flags = spec.get("etw_ship_flags") if spec.get("etw_ship_flags") is not None else descr_ex.get("etw_ship_flags")
    if isinstance(etw_ship_flags, bool) and etw_ship_flags:
        markers.append(("data/descr_ex.txt", "M2EX etw_ship_flags enabled"))
    elif isinstance(etw_ship_flags, (int, float)) and etw_ship_flags > 0:
        markers.append(("data/descr_ex.txt", f"M2EX etw_ship_flags={etw_ship_flags}"))

    road_wagon_model = _count_value(spec.get("road_wagon_model"))
    if road_wagon_model > 0:
        markers.append(("data/descr_ex.txt", f"M2EX road_wagon_model={road_wagon_model}"))

    for cap_key in _CAPS_FEATURE_DEFAULTS:
        if cap_key != "armour_upgrade_gating" and spec.get(cap_key) is not None:
            markers.append(("data/descr_caps_ex.txt", f"M2EX capability '{cap_key}={spec[cap_key]}'"))

    return markers


def _extract_spec_metrics(spec: dict[str, Any]) -> dict[str, Any]:
    """Normalize counts, extension configs, and M2EX markers from a mod spec."""
    descr_ex = dict(spec.get("descr_ex") or {})
    descr_caps_ex = dict(spec.get("descr_caps_ex") or {})
    ex_files = [normalize_rel_path(str(x)) for x in (spec.get("ex_files") or []) if str(x).strip()]
    features = [str(f).strip() for f in (spec.get("features") or []) if str(f).strip()]
    return {
        "spec": spec,
        "cultures": _count_value(spec.get("cultures")),
        "factions": _count_value(spec.get("factions")),
        "religions": max(_count_value(spec.get("religions")), _count_value(spec.get("beliefs"))),
        "units_per_army": _count_value(spec.get("units_per_army")),
        "edu_unit_types": max(
            _count_value(spec.get("edu_unit_types")),
            _count_value(spec.get("edu_units")),
            _count_value(spec.get("unit_types")),
        ),
        "edb_building_trees": _count_value(spec.get("edb_building_trees")),
        "edb_levels_per_tree": _count_value(spec.get("edb_levels_per_tree")),
        "edb_hidden_resources": _count_value(spec.get("edb_hidden_resources")),
        "regions": _count_value(spec.get("regions")),
        "descr_ex": descr_ex,
        "descr_caps_ex": descr_caps_ex,
        "features": features,
        "armour_gating": spec.get("armour_upgrade_gating") or descr_caps_ex.get("armour_upgrade_gating"),
        "etw_ship_flags": spec.get("etw_ship_flags") if spec.get("etw_ship_flags") is not None else descr_ex.get("etw_ship_flags"),
        "road_wagon_model": _count_value(spec.get("road_wagon_model")),
        "blood_pool_limit": spec.get("blood_pool_limit") if spec.get("blood_pool_limit") is not None else descr_ex.get("blood_pool_limit"),
        "max_battle_teams": spec.get("max_battle_teams") if spec.get("max_battle_teams") is not None else descr_caps_ex.get("max_battle_teams"),
        "max_players_per_team": spec.get("max_players_per_team") if spec.get("max_players_per_team") is not None else descr_caps_ex.get("max_players_per_team"),
        "m2ex_only_markers": _collect_m2ex_markers(spec, descr_ex, descr_caps_ex, ex_files, features),
    }


def _audit_vanilla_limits(metrics: dict[str, Any], limits: dict[str, Any]) -> list[DiagnosticIssue]:
    """Check mod metrics and M2EX-only markers against Vanilla M2TW engine caps."""
    issues: list[DiagnosticIssue] = []
    vanilla_cap_rules = (
        ("cultures", 7, "limits.vanilla_culture_cap", "data/descr_cultures.txt", "Culture count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce cultures to <= 7 or target M2EX runtime."),
        ("factions", 31, "limits.vanilla_faction_cap", "data/descr_sm_factions.txt", "Faction count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce factions to <= 31 or target M2EX runtime with `max_factions`."),
        ("religions", 6, "limits.vanilla_religion_cap", "data/descr_religions.txt", "Religion/belief count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce religions/beliefs to <= 6 or target M2EX runtime."),
        ("edu_unit_types", 500, "limits.vanilla_edu_unit_cap", "data/export_descr_unit.txt", "EDU unit type count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce unit types to <= 500 or target M2EX runtime."),
        ("edb_building_trees", 128, "limits.vanilla_edb_trees_cap", "data/export_descr_buildings.txt", "EDB building trees count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce EDB building trees to <= {cap} or target M2EX runtime."),
        ("edb_levels_per_tree", 9, "limits.vanilla_edb_levels_cap", "data/export_descr_buildings.txt", "EDB levels per tree count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce EDB levels per tree to <= {cap} or target M2EX runtime."),
        ("edb_hidden_resources", 64, "limits.vanilla_hidden_resources_cap", "data/export_descr_buildings.txt", "EDB hidden resources count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce EDB hidden resources to <= {cap} or target M2EX runtime."),
        ("regions", 199, "limits.vanilla_regions_cap", "data/world/maps/base/descr_regions.txt", "Regions count {val} exceeds Vanilla M2TW cap ({cap}).", "Reduce Regions to <= {cap} or target M2EX runtime."),
        ("units_per_army", 20, "limits.vanilla_army_unit_cap", "mod_spec", "Units per army ({val}) exceeds Vanilla M2TW cap ({cap}).", "Set units_per_army <= 20 or target M2EX (20/40 or 40/40)."),
    )
    for key, default_cap, rule_id, src, msg_tpl, fix_tpl in vanilla_cap_rules:
        cap = int((limits.get(key) or {}).get("vanilla", {}).get("max", default_cap))
        val = int(metrics[key])
        if val > cap:
            issues.append(
                DiagnosticIssue(
                    rule_id=rule_id,
                    severity="error",
                    source_file=src,
                    line_number=None,
                    message=msg_tpl.format(val=val, cap=cap),
                    suggested_fix=fix_tpl.format(cap=cap),
                )
            )

    markers = list(metrics["m2ex_only_markers"])
    vanilla_blood_default = int((limits.get("blood_pool_limit") or {}).get("vanilla", {}).get("default", 192))
    for key, threshold, src, label in (
        ("blood_pool_limit", vanilla_blood_default, "data/descr_ex.txt", "blood_pool_limit"),
        ("max_battle_teams", 2, "data/descr_caps_ex.txt", "max_battle_teams"),
        ("max_players_per_team", 4, "data/descr_caps_ex.txt", "max_players_per_team"),
    ):
        val = metrics[key]
        if isinstance(val, (int, float)) and val > threshold:
            markers.append((src, f"{label}={val} > vanilla {threshold}"))

    seen_msgs: set[str] = set()
    for src_file, desc in markers:
        if desc in seen_msgs:
            continue
        seen_msgs.add(desc)
        issues.append(
            DiagnosticIssue(
                rule_id="limits.vanilla_m2ex_feature_unsupported",
                severity="error",
                source_file=src_file,
                line_number=None,
                message=f"{desc} is not supported on Vanilla M2TW runtime.",
                suggested_fix="Remove M2EX-only extensions or set target_runtime='m2ex'.",
            )
        )
    return issues


def _audit_m2ex_caps_and_factions(metrics: dict[str, Any]) -> list[DiagnosticIssue]:
    """Validate M2EX `max_factions` and `descr_caps_ex.txt` capability keys."""
    issues: list[DiagnosticIssue] = []
    spec = metrics["spec"]
    descr_ex = metrics["descr_ex"]
    descr_caps_ex = metrics["descr_caps_ex"]
    factions_count = int(metrics["factions"])

    if factions_count > 31:
        cfg_max = descr_ex.get("max_factions")
        if cfg_max is None:
            issues.append(
                DiagnosticIssue(
                    rule_id="limits.m2ex_missing_max_factions",
                    severity="warning",
                    source_file="data/descr_ex.txt",
                    line_number=None,
                    message=f"Mod defines {factions_count} factions (>31) but `max_factions` is missing in descr_ex.txt.",
                    suggested_fix=f"Set `max_factions {factions_count}` in data/descr_ex.txt.",
                )
            )
        elif isinstance(cfg_max, (int, float)) and int(cfg_max) < factions_count:
            issues.append(
                DiagnosticIssue(
                    rule_id="limits.m2ex_max_factions_too_low",
                    severity="warning",
                    source_file="data/descr_ex.txt",
                    line_number=None,
                    message=f"`max_factions` ({int(cfg_max)}) in descr_ex.txt is lower than faction count ({factions_count}).",
                    suggested_fix=f"Raise `max_factions` to at least {factions_count} in data/descr_ex.txt.",
                )
            )

    requested_caps: set[str] = set()
    if spec.get("uses_trade_fleet"):
        requested_caps.add("trade_fleet_source")
    for cap_key in _CAPS_FEATURE_DEFAULTS:
        if spec.get(cap_key) is not None or cap_key in metrics["features"]:
            requested_caps.add(cap_key)
    for cap_key in sorted(requested_caps):
        if cap_key not in descr_caps_ex:
            default_val = _CAPS_FEATURE_DEFAULTS[cap_key]
            issues.append(
                DiagnosticIssue(
                    rule_id="limits.m2ex_missing_caps_key",
                    severity="warning",
                    source_file="data/descr_caps_ex.txt",
                    line_number=None,
                    message=f"M2EX capability `{cap_key}` is used/requested but missing from descr_caps_ex.txt.",
                    suggested_fix=f"Add `{cap_key} {default_val}` to data/descr_caps_ex.txt.",
                )
            )

    if not descr_caps_ex and not requested_caps:
        issues.append(
            DiagnosticIssue(
                rule_id="limits.m2ex_recommended_caps_ex",
                severity="info",
                source_file="data/descr_caps_ex.txt",
                line_number=None,
                message="No descr_caps_ex.txt settings supplied; M2EX defaults (e.g. `trade_fleet_source capability`) will apply.",
                suggested_fix="Include explicit descr_caps_ex.txt settings if overriding M2EX defaults.",
            )
        )
    return issues


def _audit_m2ex_limits(
    metrics: dict[str, Any],
    limits_doc: dict[str, Any],
    m2ex_version: str | None,
) -> list[DiagnosticIssue]:
    """Check mod metrics and M2EX config keys against M2EX runtime ceilings."""
    issues: list[DiagnosticIssue] = []
    manifest_ver = str(limits_doc.get("m2ex_version") or DEFAULT_M2EX_VERSION)
    if m2ex_version and m2ex_version != manifest_ver:
        issues.append(
            DiagnosticIssue(
                rule_id="limits.m2ex_version_mismatch",
                severity="info",
                source_file="m2ex_version.json",
                line_number=None,
                message=f"Target M2EX version '{m2ex_version}' differs from manifest baseline '{manifest_ver}'.",
                suggested_fix="Verify engine_limits.json matches your target M2EX build.",
            )
        )

    issues.extend(_audit_m2ex_caps_and_factions(metrics))

    if int(metrics["units_per_army"]) > 40:
        issues.append(
            DiagnosticIssue(
                rule_id="limits.m2ex_army_unit_cap_exceeded",
                severity="warning",
                source_file="mod_spec",
                line_number=None,
                message=f"Units per army ({int(metrics['units_per_army'])}) exceeds M2EX 40/40 cap (40).",
                suggested_fix="Use 20/20, 20/40, or 40/40 mode (max 40 units per army).",
            )
        )

    armour_gating = metrics["armour_gating"]
    armour_levels = _count_value(metrics["spec"].get("armour_upgrade_levels"))
    if isinstance(armour_gating, str) and armour_gating.lower() == "universal" and armour_levels > 3:
        issues.append(
            DiagnosticIssue(
                rule_id="limits.m2ex_armour_upgrade_cap",
                severity="warning",
                source_file="data/descr_caps_ex.txt",
                line_number=None,
                message=f"Universal armour_upgrade_gating supports max 3 levels (got {armour_levels}).",
                suggested_fix="Limit universal armour upgrade levels to <= 3.",
            )
        )

    etw_ship_flags = metrics["etw_ship_flags"]
    if isinstance(etw_ship_flags, (int, float)) and not isinstance(etw_ship_flags, bool) and etw_ship_flags > 16:
        issues.append(
            DiagnosticIssue(
                rule_id="limits.m2ex_etw_ship_flags_cap",
                severity="warning",
                source_file="data/descr_ex.txt",
                line_number=None,
                message=f"etw_ship_flags ({int(etw_ship_flags)}) exceeds M2EX max (16).",
                suggested_fix="Keep etw_ship_flags <= 16.",
            )
        )

    if int(metrics["road_wagon_model"]) > 4:
        issues.append(
            DiagnosticIssue(
                rule_id="limits.m2ex_road_wagon_cap",
                severity="warning",
                source_file="data/descr_ex.txt",
                line_number=None,
                message=f"road_wagon_model ({int(metrics['road_wagon_model'])}) exceeds M2EX max (4).",
                suggested_fix="Keep road_wagon_model <= 4.",
            )
        )

    blood_pool_limit = metrics["blood_pool_limit"]
    if isinstance(blood_pool_limit, (int, float)) and blood_pool_limit > 2048:
        issues.append(
            DiagnosticIssue(
                rule_id="limits.m2ex_blood_pool_cap",
                severity="warning",
                source_file="data/descr_ex.txt",
                line_number=None,
                message=f"blood_pool_limit ({int(blood_pool_limit)}) exceeds M2EX max (2048).",
                suggested_fix="Set blood_pool_limit <= 2048 in data/descr_ex.txt.",
            )
        )

    for key, lo, hi, rule_id in (
        ("max_battle_teams", 2, 8, "limits.m2ex_battle_teams_range"),
        ("max_players_per_team", 1, 7, "limits.m2ex_players_per_team_range"),
    ):
        val = metrics[key]
        if isinstance(val, (int, float)) and not (lo <= int(val) <= hi):
            issues.append(
                DiagnosticIssue(
                    rule_id=rule_id,
                    severity="warning",
                    source_file="data/descr_caps_ex.txt",
                    line_number=None,
                    message=f"{key} ({int(val)}) is outside M2EX range {lo}-{hi}.",
                    suggested_fix=f"Set {key} between {lo} and {hi} in data/descr_caps_ex.txt.",
                )
            )
    return issues


def audit_mod_limits(
    mod_spec: dict[str, Any] | Path | str,
    target_runtime: str = "vanilla",
    m2ex_version: str | None = None,
    *,
    limits_manifest_path: Path | str | None = None,
) -> DiagnosticReport:
    """Audit a mod spec dict or mod directory against Vanilla M2TW or M2EX engine limits."""
    rt = target_runtime.strip().lower()
    if rt not in SUPPORTED_RUNTIMES:
        raise ValueError(f"Unsupported target_runtime {target_runtime!r}; expected one of {SUPPORTED_RUNTIMES}")

    spec = _normalize_spec(mod_spec)
    limits_doc = load_engine_limits(limits_manifest_path)
    limits = limits_doc.get("limits") or {}
    target_path = str(spec.get("target_path") or spec.get("mod_id") or "<mod_spec>")
    metrics = _extract_spec_metrics(spec)

    if rt == "vanilla":
        issues = _audit_vanilla_limits(metrics, limits)
    else:
        issues = _audit_m2ex_limits(metrics, limits_doc, m2ex_version)

    has_error = any(i.severity == "error" for i in issues)
    return DiagnosticReport(target_path=target_path, is_valid=not has_error, issues=issues)
