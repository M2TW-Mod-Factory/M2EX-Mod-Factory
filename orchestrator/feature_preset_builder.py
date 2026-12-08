"""Smart Feature Preset Builder & Cross-Table Validator for M2EX mod specs."""

from __future__ import annotations

import json
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb

VALID_EQUIP_GOODS_KEYS: frozenset[str] = frozenset({"supply", "melee", "armor", "firearm", "mount"})


def _load_base_factions_and_strat(
    cfg: FactoryConfig | None,
    base_mod_id: str,
    factions_override: dict[str, Any] | None,
    strat_override: dict[str, Any] | None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Load `descr_sm_factions` and `descr_strat` from overrides or `factory.db`."""
    factions_raw: dict[str, Any] = {}
    strat_raw: dict[str, Any] = {}

    need_factions = factions_override is None
    need_strat = strat_override is None

    if (need_factions or need_strat) and cfg is not None and fdb.db_path(cfg).is_file():
        conn = fdb.connect(cfg, readonly=True)
        try:
            rows = conn.execute(
                """
                SELECT r.kind, r.record_key, c.doc_json
                FROM mod_record_refs r
                JOIN config_records c ON r.record_sha256 = c.record_sha256
                WHERE r.mod_id = ? AND r.kind IN ('faction', 'descr_strat')
                """,
                (base_mod_id,),
            ).fetchall()
            for row in rows:
                kind = row["kind"]
                doc = json.loads(row["doc_json"])
                if kind == "faction" and need_factions:
                    factions_raw[str(row["record_key"]).lower()] = doc
                elif kind == "descr_strat" and need_strat and not strat_raw:
                    strat_raw = doc
        finally:
            conn.close()

    if factions_override is not None:
        if isinstance(factions_override.get("factions"), dict):
            factions_raw = dict(factions_override["factions"])
        else:
            factions_raw = dict(factions_override)

    if strat_override is not None:
        strat_raw = dict(strat_override)

    return factions_raw, strat_raw


def seed_feature_defaults_from_base(
    cfg: FactoryConfig | None,
    base_mod_id: str,
    enabled_features: dict[str, bool],
    *,
    factions_override: dict[str, Any] | None = None,
    strat_override: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Populate smart defaults for each enabled M2EX feature from base mod data."""
    factions_data, strat_data = _load_base_factions_and_strat(
        cfg,
        base_mod_id,
        factions_override,
        strat_override,
    )

    result: dict[str, Any] = {
        "features": {k: bool(v) for k, v in enabled_features.items()},
    }
    logistics: dict[str, Any] = {}

    if enabled_features.get("aor_ethnicity"):
        faction_ethnicity: dict[str, str] = {}
        for fname, fdoc in factions_data.items():
            if not isinstance(fdoc, dict):
                continue
            eth = str(fdoc.get("ethnicity") or fdoc.get("culture") or fname).strip()
            if eth:
                faction_ethnicity[str(fname)] = eth

        settlement_ethnicity: dict[str, dict[str, float]] = {}
        strat_factions = strat_data.get("factions") if isinstance(strat_data, dict) else None
        if isinstance(strat_factions, dict):
            for fname, sfac in strat_factions.items():
                if not isinstance(sfac, dict):
                    continue
                eth = (
                    faction_ethnicity.get(str(fname))
                    or faction_ethnicity.get(str(fname).lower())
                    or str(fname)
                )
                for sett in sfac.get("settlements") or []:
                    if isinstance(sett, dict):
                        sname = str(
                            sett.get("region") or sett.get("name") or sett.get("settlement") or ""
                        ).strip()
                    else:
                        sname = str(sett).strip()
                    if sname:
                        settlement_ethnicity[sname] = {eth: 1.0}

        logistics["faction_ethnicity"] = faction_ethnicity
        logistics["settlement_ethnicity"] = settlement_ethnicity
        logistics["aor_units"] = {}
        logistics["aor_to_standard_map"] = {}

    if enabled_features.get("hoi_logistics_refit"):
        logistics["base_cap"] = 250.0
        logistics["refit_chains"] = {}
        logistics["equip_gated_units"] = {}
        logistics["ai_auto_refit"] = True

    if enabled_features.get("vassal_tribute_rebellion"):
        logistics["vassal_tribute_ratio"] = 0.25
        logistics["decline_region_threshold"] = 4

    if logistics:
        result["logistics"] = logistics

    if enabled_features.get("reserve_tag_switch"):
        result["reincarnation_rules"] = []

    return result


def _collect_edu_unit_names(spec: dict[str, Any]) -> set[str]:
    """Collect all defined EDU / custom unit type names from `spec`."""
    names: set[str] = set()
    for unit_list in (
        (spec.get("edu") or {}).get("units") or [],
        spec.get("custom_units") or [],
    ):
        for unit in unit_list:
            if isinstance(unit, dict):
                utype = str(unit.get("type") or "").strip()
                if utype:
                    names.add(utype)
    return names


def validate_enabled_features(spec: dict[str, Any]) -> list[str]:
    """Validate dependencies and cross-table invariants for enabled `spec['features']`."""
    features = spec.get("features")
    if not isinstance(features, dict) or not any(features.values()):
        return []

    logistics = spec.get("logistics") if isinstance(spec.get("logistics"), dict) else {}

    def _cfg(key: str, default: Any = None) -> Any:
        if key in logistics and logistics[key] is not None:
            return logistics[key]
        return spec.get(key, default)

    errors: list[str] = []

    if features.get("aor_ethnicity"):
        fac_eth = _cfg("faction_ethnicity")
        if not isinstance(fac_eth, dict) or not fac_eth:
            errors.append("aor_ethnicity requires non-empty 'faction_ethnicity' mapping.")

        sett_eth = _cfg("settlement_ethnicity")
        if not isinstance(sett_eth, dict) or not sett_eth:
            errors.append("aor_ethnicity requires non-empty 'settlement_ethnicity' mapping.")
        else:
            for sname, shares in sett_eth.items():
                if not isinstance(shares, dict) or not shares:
                    errors.append(
                        f"aor_ethnicity settlement '{sname}' must map ethnicity keys to shares."
                    )
                    continue
                total = sum(float(v) for v in shares.values())
                if abs(total - 1.0) > 0.02:
                    errors.append(
                        f"aor_ethnicity settlement '{sname}' shares sum to {total:.4f} (expected 1.0 ± 0.02)."
                    )

        aor_units = _cfg("aor_units")
        if not isinstance(aor_units, dict) or not aor_units:
            errors.append("aor_ethnicity requires non-empty 'aor_units' mapping.")

        edu_names = _collect_edu_unit_names(spec)
        aor_to_std = _cfg("aor_to_standard_map") or {}
        if edu_names and isinstance(aor_to_std, dict):
            for aor_unit, target in aor_to_std.items():
                targets = target if isinstance(target, (list, tuple)) else [target]
                for tgt in targets:
                    if str(tgt) not in edu_names:
                        errors.append(
                            f"aor_ethnicity 'aor_to_standard_map' target '{tgt}' for '{aor_unit}' not found in EDU units."
                        )

    if features.get("hoi_logistics_refit"):
        refit_chains = _cfg("refit_chains")
        if not isinstance(refit_chains, dict) or not refit_chains:
            errors.append("hoi_logistics_refit requires non-empty 'refit_chains' mapping.")
        else:
            for src_unit, targets in refit_chains.items():
                tgt_list = targets if isinstance(targets, (list, tuple, set)) else [targets]
                if src_unit in tgt_list:
                    errors.append(
                        f"hoi_logistics_refit 'refit_chains' has a self-loop on '{src_unit}'."
                    )

        equip_gated = _cfg("equip_gated_units") or {}
        if isinstance(equip_gated, dict):
            for unit_name, req_map in equip_gated.items():
                if not isinstance(req_map, dict):
                    errors.append(
                        f"hoi_logistics_refit 'equip_gated_units' entry '{unit_name}' must be a dict."
                    )
                    continue
                bad_keys = sorted(k for k in req_map if k not in VALID_EQUIP_GOODS_KEYS)
                if bad_keys:
                    errors.append(
                        f"hoi_logistics_refit 'equip_gated_units' for '{unit_name}' has invalid goods keys: {bad_keys}."
                    )

    if features.get("reserve_tag_switch"):
        rules = spec.get("reincarnation_rules")
        if not isinstance(rules, list) or not rules:
            errors.append("reserve_tag_switch requires non-empty 'reincarnation_rules' list.")
        else:
            declared_factions = {
                str(f.get("faction") or "").strip()
                for f in list(spec.get("new_factions") or []) + list(spec.get("reserve_factions") or [])
                if isinstance(f, dict) and str(f.get("faction") or "").strip()
            }
            for idx, rule in enumerate(rules):
                if not isinstance(rule, dict):
                    errors.append(f"reincarnation_rules[{idx}] must be a dict.")
                    continue
                if not rule.get("faction") or not rule.get("settlement"):
                    errors.append(
                        f"reincarnation_rules[{idx}] must specify non-empty 'faction' and 'settlement'."
                    )
                elif declared_factions and str(rule["faction"]).strip() not in declared_factions:
                    errors.append(
                        f"reincarnation_rules[{idx}] target faction '{rule['faction']}' must be declared in 'reserve_factions' or 'new_factions'."
                    )

    if features.get("vassal_tribute_rebellion"):
        ratio = _cfg("vassal_tribute_ratio")
        if not isinstance(ratio, (int, float)) or isinstance(ratio, bool) or not (0 < float(ratio) <= 1.0):
            errors.append(
                f"vassal_tribute_rebellion requires 0 < vassal_tribute_ratio <= 1 (got {ratio!r})."
            )
        threshold = _cfg("decline_region_threshold")
        if (
            not isinstance(threshold, (int, float))
            or isinstance(threshold, bool)
            or float(threshold) < 1
        ):
            errors.append(
                f"vassal_tribute_rebellion requires decline_region_threshold >= 1 (got {threshold!r})."
            )

    return errors
