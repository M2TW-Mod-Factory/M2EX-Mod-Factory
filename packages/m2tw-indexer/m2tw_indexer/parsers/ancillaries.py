"""Structured parser and roundtrip serializer for M2TW ``export_descr_ancillaries.txt``."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

_ACQUIRE_ANC_RE = re.compile(
    r"^AcquireAncillary\s+(\S+)\s+chance\s+(\d+)\s*$",
    re.IGNORECASE,
)


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _norm_path(val: str) -> str:
    return val.strip().replace("\\", "/")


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


def parse_ancillaries_text(text: str) -> dict[str, Any]:
    """Parse ``export_descr_ancillaries.txt`` into ancillaries, effects, and triggers."""
    lines = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]

    ancillaries: dict[str, dict[str, Any]] = {}
    ancillaries_order: list[str] = []
    triggers: dict[str, dict[str, Any]] = {}
    triggers_order: list[str] = []

    cur_anc: dict[str, Any] | None = None
    cur_trigger: dict[str, Any] | None = None
    in_condition = False

    def _finalize_anc() -> None:
        nonlocal cur_anc
        if cur_anc is not None:
            key = str(cur_anc["ancillary"]).lower()
            ancillaries[key] = cur_anc
            if key not in ancillaries_order:
                ancillaries_order.append(key)
        cur_anc = None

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

        if klow == "ancillary":
            _finalize_trigger()
            _finalize_anc()
            cur_anc = {
                "ancillary": val,
                "type": "",
                "transferable": False,
                "unique": False,
                "image": "",
                "exclude_cultures": [],
                "description": "",
                "effects_description": "",
                "effects": [],
            }
            continue

        if klow == "trigger":
            _finalize_anc()
            _finalize_trigger()
            cur_trigger = {
                "trigger": val,
                "when_to_test": "",
                "conditions": [],
                "acquire": [],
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
            elif klow == "acquireancillary":
                in_condition = False
                qm = _ACQUIRE_ANC_RE.match(line)
                if qm:
                    cur_trigger["acquire"].append({
                        "ancillary": qm.group(1),
                        "chance": int(qm.group(2)),
                    })
            elif in_condition:
                cur_trigger["conditions"].append(line)
            continue

        if cur_anc is not None:
            if klow == "type":
                cur_anc["type"] = val
            elif klow == "transferable":
                cur_anc["transferable"] = val.lower() in ("1", "true", "yes")
            elif klow == "unique":
                cur_anc["unique"] = (
                    True if not val else val.lower() not in ("0", "false", "no")
                )
            elif klow == "image":
                cur_anc["image"] = _norm_path(val)
            elif klow == "excludecultures":
                cur_anc["exclude_cultures"].extend(_split_list_tokens(val))
            elif klow == "description":
                cur_anc["description"] = val
            elif klow == "effectsdescription":
                cur_anc["effects_description"] = val
            elif klow == "effect":
                eparts = val.split()
                if len(eparts) >= 2:
                    cur_anc["effects"].append({
                        "attribute": " ".join(eparts[:-1]),
                        "value": _to_num(eparts[-1]),
                    })

    _finalize_anc()
    _finalize_trigger()
    return {
        "ancillaries": ancillaries,
        "ancillaries_order": ancillaries_order,
        "triggers": triggers,
        "triggers_order": triggers_order,
    }


def parse_ancillaries_file(path: Path) -> dict[str, Any]:
    """Read and parse an ``export_descr_ancillaries.txt`` file."""
    return parse_ancillaries_text(path.read_text(encoding="utf-8-sig", errors="replace"))


def serialize_ancillaries_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``export_descr_ancillaries.txt`` dict back to valid M2TW text."""
    lines: list[str] = []
    ancillaries = doc.get("ancillaries") or {}
    for akey in _ordered_keys(ancillaries, doc.get("ancillaries_order")):
        a = ancillaries[akey]
        lines.append(f"Ancillary {a.get('ancillary', akey)}")
        if a.get("type"):
            lines.append(f"    Type {a['type']}")
        lines.append(f"    Transferable {1 if a.get('transferable') else 0}")
        if a.get("unique"):
            lines.append("    Unique")
        if a.get("image"):
            lines.append(f"    Image {a['image']}")
        if a.get("exclude_cultures"):
            lines.append(f"    ExcludeCultures {', '.join(str(c) for c in a['exclude_cultures'])}")
        if a.get("description"):
            lines.append(f"    Description {a['description']}")
        if a.get("effects_description"):
            lines.append(f"    EffectsDescription {a['effects_description']}")
        for eff in a.get("effects") or []:
            lines.append(f"    Effect {eff['attribute']} {eff['value']}")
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
        for acq in tr.get("acquire") or []:
            lines.append(f"    AcquireAncillary {acq['ancillary']} chance {int(acq['chance'])}")
        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def serialize_ancillaries_file(doc: dict[str, Any], path: Path) -> Path:
    """Serialize ``export_descr_ancillaries.txt`` dict and write to ``path``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(serialize_ancillaries_text(doc), encoding="utf-8")
    return path


def ancillaries_to_json(doc: dict[str, Any], *, indent: int = 2) -> str:
    """Serialize parsed ancillaries document to deterministic JSON."""
    return json.dumps(doc, indent=indent, ensure_ascii=False)


def ancillaries_from_json(raw: str) -> dict[str, Any]:
    """Load parsed ancillaries document from JSON."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object for ancillaries document")
    return data
