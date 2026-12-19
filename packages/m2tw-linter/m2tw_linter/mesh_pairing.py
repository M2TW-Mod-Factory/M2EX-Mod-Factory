"""Declarative mesh/attachment pairing rules and composition-time validation gate.

Enforces companion-part invariants during unit assembly (e.g., sword -> scabbard,
bow -> quiver, crossbow -> bolts, firearm -> holster/pouch/ramrod, mounted -> stirrup/saddle).
Pure module: zero disk I/O or global mutable state.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable


@dataclass(frozen=True)
class PairingRule:
    rule_id: str
    description: str
    trigger_keywords: tuple[str, ...]
    required_keywords: tuple[str, ...]
    severity: str = "warning"
    require_mounted: bool = False


DEFAULT_PAIRING_RULES: tuple[PairingRule, ...] = (
    PairingRule(
        rule_id="sword_requires_scabbard",
        description="Units carrying a sword/saber/dao should be paired with a scabbard/sheath.",
        trigger_keywords=("sword", "saber", "sabre", "dao", "estoc", "falchion", "scimitar", "katana"),
        required_keywords=("scabbard", "sheath", "fodero", "nozhn", "saya"),
        severity="warning",
    ),
    PairingRule(
        rule_id="bow_requires_quiver",
        description="Units carrying a bow should be paired with a quiver/arrows.",
        trigger_keywords=("longbow", "shortbow", "compbow", "recurve", "bow", "luk"),
        required_keywords=("quiver", "arrow", "kolchan", "saya_arrow"),
        severity="warning",
    ),
    PairingRule(
        rule_id="crossbow_requires_bolts",
        description="Units carrying a crossbow/arbalest should be paired with bolts or a quiver.",
        trigger_keywords=("crossbow", "arbalest", "xbow"),
        required_keywords=("bolt", "quarrel", "quiver", "kolchan"),
        severity="warning",
    ),
    PairingRule(
        rule_id="firearm_requires_kit",
        description="Units carrying a firearm should be paired with a holster, pouch, bandolier, horn, or ramrod.",
        trigger_keywords=("musket", "arquebus", "pistol", "handgun", "matchlock", "flintlock"),
        required_keywords=("holster", "pouch", "bandolier", "ramrod", "horn", "flask", "sumka"),
        severity="warning",
    ),
    PairingRule(
        rule_id="mounted_requires_tack",
        description="Mounted units should include stirrup, saddle, bridle, or harness tack.",
        trigger_keywords=(),
        required_keywords=("stirrup", "saddle", "harness", "bridle", "barding", "sedlo", "strem"),
        severity="error",
        require_mounted=True,
    ),
)


def _normalize_tokens(submesh_names: Iterable[str]) -> list[str]:
    return [str(n or "").strip().lower() for n in submesh_names if str(n or "").strip()]


def _first_match(tokens: list[str], keywords: tuple[str, ...]) -> str | None:
    for tok in tokens:
        for kw in keywords:
            if kw in tok:
                return tok
    return None


def check_unit_pairing(
    submesh_names: Iterable[str],
    *,
    is_mounted: bool = False,
    strict: bool = False,
    rules: tuple[PairingRule, ...] = DEFAULT_PAIRING_RULES,
) -> dict[str, Any]:
    """Validate companion-part pairing rules for an assembled unit's submesh/slot list.

    When ``strict=True``, every warning-level rule violation is promoted to an error.
    """
    tokens = _normalize_tokens(submesh_names)
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    matched_rules: list[str] = []
    missing_pairs: list[dict[str, Any]] = []

    for rule in rules:
        triggered_by: str | None = None
        if rule.require_mounted:
            if not is_mounted:
                continue
            triggered_by = "mounted"
        else:
            triggered_by = _first_match(tokens, rule.trigger_keywords)
            if triggered_by is None:
                continue

        matched_rules.append(rule.rule_id)
        if _first_match(tokens, rule.required_keywords) is not None:
            continue

        sev = "error" if (strict or rule.severity == "error") else "warning"
        finding = {
            "rule_id": rule.rule_id,
            "severity": sev,
            "triggered_by": triggered_by,
            "required_any_of": list(rule.required_keywords),
            "message": f"{rule.description} (triggered by '{triggered_by}')",
        }
        missing_pairs.append(finding)
        if sev == "error":
            errors.append(finding)
        else:
            warnings.append(finding)

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "matched_rules": matched_rules,
        "missing_pairs": missing_pairs,
    }


def suggest_missing_pair_slots(
    submesh_names: Iterable[str],
    *,
    is_mounted: bool = False,
    rules: tuple[PairingRule, ...] = DEFAULT_PAIRING_RULES,
) -> list[dict[str, Any]]:
    """Return companion slot suggestions that should be attached during composition."""
    report = check_unit_pairing(submesh_names, is_mounted=is_mounted, strict=False, rules=rules)
    return [
        {
            "rule_id": item["rule_id"],
            "triggered_by": item["triggered_by"],
            "suggested_slot_keywords": item["required_any_of"],
            "required": item["severity"] == "error",
        }
        for item in report["missing_pairs"]
    ]
