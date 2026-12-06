"""Structured parser and roundtrip serializer for M2TW ``export_descr_character_traits.txt``."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

_TRAIT_AFFECTS_RE = re.compile(
    r"^Affects\s+(\S+)\s+([+-]?\d+)\s+Chance\s+(\d+)\s*$",
    re.IGNORECASE,
)


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _to_num(val: str) -> int | float | str:
    s = val.strip()
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return s


def _split_list_tokens(val: str) -> list[str]:
    return [tok.strip() for tok in val.replace(",", " ").split() if tok.strip()]


def _ordered_keys(mapping: dict[str, Any], order: list[str] | None) -> list[str]:
    """Return keys in ``order`` followed by any remaining keys in ``mapping`` without duplicates."""
    seen: set[str] = set()
    result: list[str] = []
    for k in order or ():
        kl = str(k).lower()
        if kl in mapping and kl not in seen:
            seen.add(kl)
            result.append(kl)
        elif k in mapping and k not in seen:
            seen.add(k)
            result.append(k)
    for k in mapping:
        if k not in seen:
            seen.add(k)
            result.append(k)
    return result


def parse_character_traits_text(text: str) -> dict[str, Any]:
    """Parse ``export_descr_character_traits.txt`` into traits, levels, and triggers."""
    lines = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]

    traits: dict[str, dict[str, Any]] = {}
    traits_order: list[str] = []
    triggers: dict[str, dict[str, Any]] = {}
    triggers_order: list[str] = []

    cur_trait: dict[str, Any] | None = None
    cur_level: dict[str, Any] | None = None
    cur_trigger: dict[str, Any] | None = None
    in_condition = False

    def _finalize_level() -> None:
        nonlocal cur_level
        if cur_level is not None and cur_trait is not None:
            cur_trait["levels"].append(cur_level)
        cur_level = None

    def _finalize_trait() -> None:
        nonlocal cur_trait
        _finalize_level()
        if cur_trait is not None:
            key = str(cur_trait["trait"]).lower()
            traits[key] = cur_trait
            if key not in traits_order:
                traits_order.append(key)
        cur_trait = None

    def _finalize_trigger() -> None:
        nonlocal cur_trigger, in_condition
        if cur_trigger is not None:
            key = str(cur_trigger["trigger"]).lower()
            triggers[key] = cur_trigger
            if key not in triggers_order:
                triggers_order.append(key)
        cur_trigger = None
        in_condition = False

    for line in lines:
        parts = line.split(None, 1)
        klow = parts[0].lower()
        val = parts[1].strip() if len(parts) > 1 else ""

        if klow == "trait":
            _finalize_trigger()
            _finalize_trait()
            cur_trait = {
                "trait": val,
                "characters": [],
                "anti_traits": [],
                "no_going_back_level": None,
                "hidden": False,
                "levels": [],
            }
            continue

        if klow == "trigger":
            _finalize_trait()
            _finalize_trigger()
            cur_trigger = {
                "trigger": val,
                "when_to_test": "",
                "conditions": [],
                "affects": [],
            }
            continue

        if cur_trigger is not None:
            if klow == "whentotest":
                in_condition = False
                cur_trigger["when_to_test"] = val
            elif klow == "condition":
                in_condition = True
                if val:
                    cur_trigger["conditions"].append(val)
            elif klow == "affects":
                in_condition = False
                am = _TRAIT_AFFECTS_RE.match(line)
                if am:
                    cur_trigger["affects"].append({
                        "trait": am.group(1),
                        "points": int(am.group(2)),
                        "chance": int(am.group(3)),
                    })
            elif in_condition:
                cur_trigger["conditions"].append(line)
            continue

        if cur_trait is not None:
            if klow == "level":
                _finalize_level()
                cur_level = {
                    "level": val,
                    "description": "",
                    "effects_description": "",
                    "gain_message": "",
                    "lose_message": "",
                    "epithet": "",
                    "threshold": 0,
                    "effects": [],
                }
            elif cur_level is not None:
                if klow == "description":
                    cur_level["description"] = val
                elif klow == "effectsdescription":
                    cur_level["effects_description"] = val
                elif klow == "gainmessage":
                    cur_level["gain_message"] = val
                elif klow == "losemessage":
                    cur_level["lose_message"] = val
                elif klow == "epithet":
                    cur_level["epithet"] = val
                elif klow == "threshold":
                    cur_level["threshold"] = _to_num(val)
                elif klow == "effect":
                    eparts = val.split()
                    if len(eparts) >= 2:
                        cur_level["effects"].append({
                            "attribute": " ".join(eparts[:-1]),
                            "value": _to_num(eparts[-1]),
                        })
            else:
                if klow == "characters":
                    cur_trait["characters"].extend(_split_list_tokens(val))
                elif klow == "antitraits":
                    cur_trait["anti_traits"].extend(_split_list_tokens(val))
                elif klow == "nogoingbacklevel":
                    cur_trait["no_going_back_level"] = _to_num(val)
                elif klow == "hidden":
                    cur_trait["hidden"] = (
                        True if not val else val.lower() not in ("0", "false", "no")
                    )

    _finalize_trait()
    _finalize_trigger()
    return {
        "traits": traits,
        "traits_order": traits_order,
        "triggers": triggers,
        "triggers_order": triggers_order,
    }


def parse_character_traits_file(path: Path) -> dict[str, Any]:
    """Read and parse an ``export_descr_character_traits.txt`` file."""
    return parse_character_traits_text(path.read_text(encoding="utf-8-sig", errors="replace"))


def serialize_character_traits_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``export_descr_character_traits.txt`` dict back to valid M2TW text."""
    lines: list[str] = []
    traits = doc.get("traits") or {}
    for tkey in _ordered_keys(traits, doc.get("traits_order")):
        t = traits[tkey]
        lines.append(f"Trait {t.get('trait', tkey)}")
        if t.get("characters"):
            lines.append(f"    Characters {', '.join(str(c) for c in t['characters'])}")
        if t.get("anti_traits"):
            lines.append(f"    AntiTraits {', '.join(str(a) for a in t['anti_traits'])}")
        if t.get("no_going_back_level") is not None:
            lines.append(f"    NoGoingBackLevel {t['no_going_back_level']}")
        if t.get("hidden"):
            lines.append("    Hidden")
        for lvl in t.get("levels") or []:
            lines.append(f"    Level {lvl['level']}")
            if lvl.get("description"):
                lines.append(f"        Description {lvl['description']}")
            if lvl.get("effects_description"):
                lines.append(f"        EffectsDescription {lvl['effects_description']}")
            if lvl.get("gain_message"):
                lines.append(f"        GainMessage {lvl['gain_message']}")
            if lvl.get("lose_message"):
                lines.append(f"        LoseMessage {lvl['lose_message']}")
            if lvl.get("epithet"):
                lines.append(f"        Epithet {lvl['epithet']}")
            lines.append(f"        Threshold {lvl.get('threshold', 0)}")
            for eff in lvl.get("effects") or []:
                lines.append(f"        Effect {eff['attribute']} {eff['value']}")
        lines.append("")

    triggers = doc.get("triggers") or {}
    for trkey in _ordered_keys(triggers, doc.get("triggers_order")):
        tr = triggers[trkey]
        lines.append(f"Trigger {tr.get('trigger', trkey)}")
        if tr.get("when_to_test"):
            lines.append(f"    WhenToTest {tr['when_to_test']}")
        for idx, cond in enumerate(tr.get("conditions") or []):
            prefix = "    Condition " if idx == 0 else "              "
            lines.append(f"{prefix}{cond}")
        for aff in tr.get("affects") or []:
            lines.append(f"    Affects {aff['trait']} {int(aff['points'])} Chance {int(aff['chance'])}")
        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def serialize_character_traits_file(doc: dict[str, Any], path: Path) -> Path:
    """Serialize ``export_descr_character_traits.txt`` dict and write to ``path``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(serialize_character_traits_text(doc), encoding="utf-8")
    return path


def character_traits_to_json(doc: dict[str, Any], *, indent: int = 2) -> str:
    """Serialize parsed character traits document to deterministic JSON."""
    return json.dumps(doc, indent=indent, ensure_ascii=False)


def character_traits_from_json(raw: str) -> dict[str, Any]:
    """Load parsed character traits document from JSON."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object for character traits document")
    return data
