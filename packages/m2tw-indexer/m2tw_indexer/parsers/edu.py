"""Parser for Medieval II `export_descr_unit.txt` (EDU) including full combat, weapon, mount, and cost stats."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any


def _split_csv(val: str) -> list[str]:
    return [x.strip() for x in val.split(",") if x.strip()] if val else []


def _to_int(val: str, default: int = 0) -> int:
    try:
        return int(float(val.strip()))
    except Exception:
        return default


def parse_edu_text(text: str) -> list[dict[str, Any]]:
    """Parse export_descr_unit.txt into rich structured unit dictionaries."""
    units: list[dict[str, Any]] = []
    blocks = re.split(r"(?=^type\s+)", text, flags=re.M)
    for blk in blocks:
        tm = re.search(r"^type\s+([^\r\n;]+)", blk, re.M)
        if not tm:
            continue

        def _val(key: str) -> str:
            m = re.search(rf"^{key}\s+([^\r\n;]+)", blk, re.M)
            return m.group(1).strip() if m else ""

        soldier_parts = _split_csv(_val("soldier"))
        soldier_model = soldier_parts[0] if soldier_parts else ""
        soldier_count = _to_int(soldier_parts[1], 0) if len(soldier_parts) > 1 else 0

        armour_models = _split_csv(_val("armour_ug_models"))
        if soldier_model and soldier_model not in armour_models:
            armour_models.insert(0, soldier_model)

        ownership = _split_csv(_val("ownership"))
        attributes = _split_csv(_val("attributes"))

        # stat_pri: attack, charge, missile_type, range, ammo, weapon_type, tech_type, damage_type, sound, ...
        pri = _split_csv(_val("stat_pri"))
        sec = _split_csv(_val("stat_sec"))
        arm = _split_csv(_val("stat_pri_armour"))
        men = _split_csv(_val("stat_mental"))
        cost = _split_csv(_val("stat_cost"))
        health = _split_csv(_val("stat_health"))

        stats = {
            "soldier_count": soldier_count,
            "hp": _to_int(health[0], 1) if health else 1,
            "mount_hp": _to_int(health[1], 0) if len(health) > 1 else 0,
            "pri_attack": _to_int(pri[0]) if len(pri) > 0 else 0,
            "pri_charge": _to_int(pri[1]) if len(pri) > 1 else 0,
            "pri_missile": pri[2] if len(pri) > 2 else "no",
            "pri_range": _to_int(pri[3]) if len(pri) > 3 else 0,
            "pri_ammo": _to_int(pri[4]) if len(pri) > 4 else 0,
            "pri_weapon_type": pri[5] if len(pri) > 5 else "melee",
            "pri_tech_type": pri[6] if len(pri) > 6 else "simple",
            "pri_attr": _split_csv(_val("stat_pri_attr")),
            "sec_attack": _to_int(sec[0]) if len(sec) > 0 else 0,
            "sec_charge": _to_int(sec[1]) if len(sec) > 1 else 0,
            "sec_missile": sec[2] if len(sec) > 2 else "no",
            "sec_range": _to_int(sec[3]) if len(sec) > 3 else 0,
            "sec_ammo": _to_int(sec[4]) if len(sec) > 4 else 0,
            "sec_weapon_type": sec[5] if len(sec) > 5 else "no",
            "sec_attr": _split_csv(_val("stat_sec_attr")),
            "armour": _to_int(arm[0]) if len(arm) > 0 else 0,
            "defence_skill": _to_int(arm[1]) if len(arm) > 1 else 0,
            "shield": _to_int(arm[2]) if len(arm) > 2 else 0,
            "morale": _to_int(men[0]) if len(men) > 0 else 0,
            "discipline": men[1] if len(men) > 1 else "normal",
            "training": men[2] if len(men) > 2 else "trained",
            "recruit_turns": _to_int(cost[0], 1) if len(cost) > 0 else 1,
            "recruit_cost": _to_int(cost[1], 0) if len(cost) > 1 else 0,
            "upkeep": _to_int(cost[2], 0) if len(cost) > 2 else 0,
            "mount": _val("mount"),
            "mount_effect": _val("mount_effect"),
            "attributes": attributes,
        }

        units.append({
            "type": tm.group(1).strip(),
            "dictionary": _val("dictionary"),
            "category": _val("category"),
            "class": _val("class"),
            "soldier_model": soldier_model,
            "armour_models": armour_models,
            "mount": stats["mount"],
            "ownership": ownership,
            "stats": stats,
            "raw_block": blk.strip(),
        })
    return units


def parse_edu_file(path: Path) -> list[dict[str, Any]]:
    """Read and parse an export_descr_unit.txt file."""
    return parse_edu_text(path.read_text(encoding="latin-1", errors="ignore"))
