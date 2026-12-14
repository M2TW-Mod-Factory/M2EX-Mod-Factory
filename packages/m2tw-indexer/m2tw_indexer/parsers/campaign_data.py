"""Atomic parsers for M2TW / M2EX campaign, map, region, resource, climate, trait, and ancillary files."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

_UNIT_RE = re.compile(
    r"^unit\s+(.+?)\s+exp\s+(\d+)\s+armour\s+(\d+)\s+weapon_lvl\s+(\d+)\s*$",
    re.IGNORECASE,
)
_RESOURCE_LINE_RE = re.compile(r"^resource\s+([^,\s]+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*$", re.IGNORECASE)
_TRAIT_AFFECTS_RE = re.compile(r"^Affects\s+(\S+)\s+(-?\d+)\s+Chance\s+(\d+)\s*$", re.IGNORECASE)
_ACQUIRE_ANC_RE = re.compile(r"^AcquireAncillary\s+(\S+)\s+chance\s+(\d+)\s*$", re.IGNORECASE)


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


def _read_braced_lines(lines: list[str], idx: int) -> tuple[list[str], int]:
    """Read lines inside a ``{ ... }`` block starting at or before ``{``."""
    n = len(lines)
    while idx < n and "{" not in lines[idx]:
        idx += 1
    if idx >= n:
        return [], idx
    depth = lines[idx].count("{") - lines[idx].count("}")
    # Handle single-line `{ ... }`
    if depth == 0:
        inner_part = lines[idx].split("{", 1)[1].rsplit("}", 1)[0].strip()
        return ([inner_part] if inner_part else []), idx + 1
    idx += 1
    inner: list[str] = []
    while idx < n and depth > 0:
        line = lines[idx]
        depth += line.count("{") - line.count("}")
        if depth > 0:
            inner.append(line)
        idx += 1
    return inner, idx


# ---------------------------------------------------------------------------
# 1. descr_regions.txt
# ---------------------------------------------------------------------------


def _parse_religions_tokens(tokens: list[str]) -> dict[str, int]:
    religions: dict[str, int] = {}
    i = 0
    while i + 1 < len(tokens):
        key = tokens[i].strip()
        try:
            religions[key] = int(tokens[i + 1])
        except ValueError:
            break
        i += 2
    return religions


def parse_descr_regions_text(text: str) -> dict[str, Any]:
    """Parse ``descr_regions.txt`` into ``regions`` (keyed by lowercase region name) and ``regions_order``."""
    lines = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]
    regions: dict[str, dict[str, Any]] = {}
    regions_order: list[str] = []

    i = 0
    n = len(lines)
    while i + 8 <= n:
        region_name = lines[i].strip()
        settlement_name = lines[i + 1].strip()
        faction = lines[i + 2].strip()
        rebel_type = lines[i + 3].strip()

        rgb_parts = lines[i + 4].split()
        if len(rgb_parts) >= 3 and all(p.lstrip("-").isdigit() for p in rgb_parts[:3]):
            rgb = {"r": int(rgb_parts[0]), "g": int(rgb_parts[1]), "b": int(rgb_parts[2])}
        else:
            rgb = {"r": 0, "g": 0, "b": 0}

        res_raw = [r.strip() for r in lines[i + 5].split(",") if r.strip()]
        resources = [] if res_raw == ["none"] else res_raw

        triumph_val = int(lines[i + 6]) if lines[i + 6].lstrip("-").isdigit() else _to_num(lines[i + 6])
        farm_val = int(lines[i + 7]) if lines[i + 7].lstrip("-").isdigit() else _to_num(lines[i + 7])

        i += 8
        religions: dict[str, int] = {}
        if i < n and lines[i].lower().startswith("religions"):
            if "{" in lines[i] and "}" in lines[i]:
                inner_str = lines[i].split("{", 1)[1].rsplit("}", 1)[0]
                religions = _parse_religions_tokens(inner_str.split())
                i += 1
            else:
                inner_lines, i = _read_braced_lines(lines, i)
                tokens = " ".join(inner_lines).split()
                religions = _parse_religions_tokens(tokens)

        key = region_name.lower()
        regions[key] = {
            "region": region_name,
            "settlement": settlement_name,
            "faction": faction,
            "rebel_type": rebel_type,
            "rgb": rgb,
            "resources": resources,
            "triumph_value": triumph_val,
            "farm_level": farm_val,
            "religions": religions,
        }
        regions_order.append(key)

    return {"regions": regions, "regions_order": regions_order}


def parse_descr_regions_file(path: Path) -> dict[str, Any]:
    """Read and parse a ``descr_regions.txt`` file."""
    return parse_descr_regions_text(path.read_text(encoding="utf-8", errors="replace"))


# ---------------------------------------------------------------------------
# 2. descr_sm_resources.txt
# ---------------------------------------------------------------------------


def parse_descr_sm_resources_text(text: str) -> dict[str, Any]:
    """Parse ``descr_sm_resources.txt`` including ``has_mine`` and ``is_slave`` flags."""
    lines = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]
    mine_model = ""
    resources: dict[str, dict[str, Any]] = {}
    resources_order: list[str] = []
    cur: dict[str, Any] | None = None

    def _finalize() -> None:
        nonlocal cur
        if cur and cur.get("type"):
            key = str(cur["type"]).lower()
            resources[key] = cur
            if key not in resources_order:
                resources_order.append(key)
        cur = None

    for line in lines:
        parts = line.split(None, 1)
        key = parts[0].lower()
        val = parts[1].strip() if len(parts) > 1 else ""

        if key == "mine" and cur is None:
            mine_model = _norm_path(val)
            continue

        if key == "type":
            _finalize()
            cur = {
                "type": val,
                "trade_value": 0,
                "item": "",
                "icon": "",
                "localised_name": "",
                "has_mine": False,
                "is_slave": False,
                "props": {},
            }
            continue

        if cur is None:
            continue

        if key == "trade_value":
            cur["trade_value"] = int(val) if val.lstrip("-").isdigit() else _to_num(val)
        elif key == "item":
            cur["item"] = _norm_path(val)
        elif key == "icon":
            cur["icon"] = _norm_path(val)
        elif key == "localised_name":
            cur["localised_name"] = val
        elif key == "has_mine":
            cur["has_mine"] = True
        elif key == "is_slave":
            cur["is_slave"] = True
        else:
            cur["props"][key] = True if not val else _to_num(val)

    _finalize()
    return {
        "mine_model": mine_model,
        "resources": resources,
        "resources_order": resources_order,
    }


def parse_descr_sm_resources_file(path: Path) -> dict[str, Any]:
    """Read and parse a ``descr_sm_resources.txt`` file."""
    return parse_descr_sm_resources_text(path.read_text(encoding="utf-8", errors="replace"))


# ---------------------------------------------------------------------------
# 3. descr_climates.txt
# ---------------------------------------------------------------------------


def parse_descr_climates_text(text: str) -> dict[str, Any]:
    """Parse ``descr_climates.txt`` into ``climates_order`` and ``climates``."""
    lines = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]
    climates_order: list[str] = []
    climates: dict[str, dict[str, Any]] = {}

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        low = line.lower()

        if low == "climates" or low.startswith("climates "):
            inner, i = _read_braced_lines(lines, i)
            for item in inner:
                tok = item.strip()
                if tok and tok not in ("{", "}"):
                    climates_order.append(tok)
            continue

        if low.startswith("climate "):
            cname = line.split(None, 1)[1].strip()
            inner, i = _read_braced_lines(lines, i)
            c_doc: dict[str, Any] = {
                "climate": cname,
                "colour": {"r": 0, "g": 0, "b": 0},
                "heat": 0,
                "strategy": [],
                "battle_vegetation": {},
                "battle_winter_vegetation": {},
                "env_map": "",
                "props": {},
            }
            veg_section = "battle_vegetation"
            for il in inner:
                if not il or il in ("{", "}"):
                    continue
                parts = il.split()
                k = parts[0].lower()
                if k == "colour" and len(parts) >= 4:
                    c_doc["colour"] = {"r": int(parts[1]), "g": int(parts[2]), "b": int(parts[3])}
                elif k == "heat" and len(parts) >= 2:
                    c_doc["heat"] = int(parts[1]) if parts[1].lstrip("-").isdigit() else _to_num(parts[1])
                elif k == "strategy" and len(parts) >= 4:
                    c_doc["strategy"].append({
                        "season": parts[1],
                        "layer": parts[2],
                        "model": _norm_path(parts[3]),
                        "density": int(parts[4]) if len(parts) >= 5 and parts[4].lstrip("-").isdigit() else None,
                    })
                elif k == "battle_vegetation":
                    veg_section = "battle_vegetation"
                elif k == "battle_winter_vegetation":
                    veg_section = "battle_winter_vegetation"
                elif k == "env_map" and len(parts) >= 2:
                    c_doc["env_map"] = _norm_path(parts[1])
                elif len(parts) >= 2 and k in ("dense_forest", "dense_scrub", "sparse_tree", "canopy"):
                    c_doc[veg_section][k] = parts[1]
                elif len(parts) >= 2:
                    c_doc["props"][k] = il.split(None, 1)[1].strip()
            climates[cname.lower()] = c_doc
            continue

        i += 1

    return {"climates_order": climates_order, "climates": climates}


def parse_descr_climates_file(path: Path) -> dict[str, Any]:
    """Read and parse a ``descr_climates.txt`` file."""
    return parse_descr_climates_text(path.read_text(encoding="utf-8", errors="replace"))


# ---------------------------------------------------------------------------
# 4. descr_strat.txt
# ---------------------------------------------------------------------------


def _parse_character_header(val: str) -> dict[str, Any]:
    """Parse ``character <name>, <type>, [male|female], [leader|heir], age <N>, x <X>, y <Y>, ...``."""
    parts = [p.strip() for p in val.split(",") if p.strip()]
    char: dict[str, Any] = {
        "name": "",
        "sub_faction": "",
        "type": "",
        "gender": "",
        "is_leader": False,
        "is_heir": False,
        "age": None,
        "x": None,
        "y": None,
        "portrait": "",
        "label": "",
        "traits": [],
        "ancillaries": [],
        "army": [],
    }
    idx = 0
    if parts and parts[0].lower().startswith("sub_faction "):
        char["sub_faction"] = parts[0].split(None, 1)[1].strip()
        idx += 1
    if idx < len(parts):
        char["name"] = parts[idx]
        idx += 1
    if idx < len(parts):
        char["type"] = parts[idx]
        idx += 1
    for p in parts[idx:]:
        low = p.lower()
        if low in ("male", "female"):
            char["gender"] = low
        elif low == "leader":
            char["is_leader"] = True
        elif low == "heir":
            char["is_heir"] = True
        elif low.startswith("age "):
            tok = p.split(None, 1)[1].strip()
            if tok.lstrip("-").isdigit():
                char["age"] = int(tok)
        elif low.startswith("x "):
            tok = p.split(None, 1)[1].strip()
            if tok.lstrip("-").isdigit():
                char["x"] = int(tok)
        elif low.startswith("y "):
            tok = p.split(None, 1)[1].strip()
            if tok.lstrip("-").isdigit():
                char["y"] = int(tok)
        elif low.startswith("portrait "):
            char["portrait"] = p.split(None, 1)[1].strip()
        elif low.startswith("label "):
            char["label"] = p.split(None, 1)[1].strip()
    return char


def _parse_settlement_block(is_castle: bool, inner: list[str]) -> dict[str, Any]:
    s_doc: dict[str, Any] = {
        "is_castle": is_castle,
        "level": "",
        "region": "",
        "year_founded": 0,
        "population": 0,
        "plan_set": "",
        "faction_creator": "",
        "buildings": [],
        "props": {},
    }
    i = 0
    n = len(inner)
    while i < n:
        ln = inner[i]
        low = ln.lower()
        if not ln or ln in ("{", "}"):
            i += 1
            continue
        if low == "building" or low.startswith("building "):
            b_inner, i = _read_braced_lines(inner, i)
            for bl in b_inner:
                b_low = bl.lower()
                if b_low.startswith("type "):
                    parts = bl.split()[1:]
                    if len(parts) >= 2:
                        s_doc["buildings"].append({"type": parts[0], "level": parts[1]})
                    elif len(parts) == 1:
                        s_doc["buildings"].append({"type": parts[0], "level": ""})
            continue
        kv = ln.split(None, 1)
        if len(kv) == 2:
            k, v = kv[0].lower(), kv[1].strip()
            if k in ("level", "region", "plan_set", "faction_creator"):
                s_doc[k] = v
            elif k in ("year_founded", "population"):
                s_doc[k] = int(v) if v.lstrip("-").isdigit() else _to_num(v)
            else:
                s_doc["props"][k] = _to_num(v)
        i += 1
    return s_doc


def parse_descr_strat_text(text: str) -> dict[str, Any]:
    """Parse ``descr_strat.txt`` (factions, settlements, buildings, characters, armies, diplomacy)."""
    lines = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]

    doc: dict[str, Any] = {
        "campaign": "",
        "playable": [],
        "unlockable": [],
        "nonplayable": [],
        "start_date": "",
        "end_date": "",
        "timescale": 1.0,
        "options": {},
        "resources": [],
        "factions": {},
        "factions_order": [],
        "diplomacy": {
            "faction_standings": [],
            "faction_relationships": [],
            "core_attitudes": [],
        },
        "scripts": [],
    }

    i = 0
    n = len(lines)
    cur_faction: dict[str, Any] | None = None
    cur_char: dict[str, Any] | None = None
    in_army = False
    list_section: str | None = None

    def _finalize_char() -> None:
        nonlocal cur_char, in_army
        if cur_char is not None and cur_faction is not None:
            cur_faction["characters"].append(cur_char)
        cur_char = None
        in_army = False

    def _finalize_faction() -> None:
        nonlocal cur_faction
        _finalize_char()
        if cur_faction is not None and cur_faction.get("faction"):
            fkey = str(cur_faction["faction"]).lower()
            doc["factions"][fkey] = cur_faction
            if fkey not in doc["factions_order"]:
                doc["factions_order"].append(fkey)
        cur_faction = None

    while i < n:
        line = lines[i]
        low = line.lower()

        if list_section is not None:
            if low == "end":
                list_section = None
            else:
                doc[list_section].append(line.strip())
            i += 1
            continue

        if low in ("playable", "unlockable", "nonplayable"):
            list_section = low
            i += 1
            continue

        parts = line.split(None, 1)
        key = parts[0].lower()
        val = parts[1].strip() if len(parts) > 1 else ""

        if key == "campaign":
            doc["campaign"] = val
            i += 1
            continue
        if key == "start_date":
            doc["start_date"] = val
            i += 1
            continue
        if key == "end_date":
            doc["end_date"] = val
            i += 1
            continue
        if key == "timescale":
            doc["timescale"] = float(val) if val else 1.0
            i += 1
            continue

        rm = _RESOURCE_LINE_RE.match(line)
        if rm:
            doc["resources"].append({
                "type": rm.group(1),
                "x": int(rm.group(2)),
                "y": int(rm.group(3)),
            })
            i += 1
            continue

        if key == "faction":
            _finalize_faction()
            f_parts = [p.strip() for p in val.split(",", 1)]
            fname = f_parts[0]
            ai_pers = f_parts[1] if len(f_parts) > 1 else ""
            cur_faction = {
                "faction": fname,
                "ai_personality": ai_pers,
                "ai_label": "",
                "denari": 0,
                "denari_kings_purse": 0,
                "dead_until_resurrected": False,
                "settlements": [],
                "characters": [],
                "character_records": [],
                "relatives": [],
            }
            i += 1
            continue

        if key in ("faction_standings", "faction_relationships", "core_attitudes"):
            _finalize_faction()
            # Format: <keyword> <src_faction>, <value_or_rel> <target1>[, <target2>, ...]
            first_comma = val.find(",")
            if first_comma != -1:
                src = val[:first_comma].strip()
                rest = val[first_comma + 1 :].strip()
                r_parts = rest.split(None, 1)
                metric = r_parts[0].strip() if r_parts else ""
                targets_str = r_parts[1] if len(r_parts) > 1 else ""
                targets = [t.strip() for t in targets_str.split(",") if t.strip()]
                if key == "faction_relationships":
                    doc["diplomacy"]["faction_relationships"].append({
                        "faction": src,
                        "relationship": metric,
                        "targets": targets,
                    })
                elif key == "faction_standings":
                    doc["diplomacy"]["faction_standings"].append({
                        "faction": src,
                        "standing": _to_num(metric),
                        "targets": targets,
                    })
                else:
                    doc["diplomacy"]["core_attitudes"].append({
                        "faction": src,
                        "attitude": _to_num(metric),
                        "targets": targets,
                    })
            i += 1
            continue

        if key == "script":
            _finalize_faction()
            if val:
                doc["scripts"].append(_norm_path(val))
            i += 1
            continue

        if cur_faction is not None:
            if key == "ai_label":
                cur_faction["ai_label"] = val
            elif key == "denari":
                cur_faction["denari"] = int(val) if val.lstrip("-").isdigit() else _to_num(val)
            elif key == "denari_kings_purse":
                cur_faction["denari_kings_purse"] = int(val) if val.lstrip("-").isdigit() else _to_num(val)
            elif key == "dead_until_resurrected":
                cur_faction["dead_until_resurrected"] = True
            elif key == "settlement":
                _finalize_char()
                is_castle = val.lower().startswith("castle")
                s_inner, i = _read_braced_lines(lines, i)
                cur_faction["settlements"].append(_parse_settlement_block(is_castle, s_inner))
                continue
            elif key == "character":
                _finalize_char()
                cur_char = _parse_character_header(val)
            elif key == "traits" and cur_char is not None:
                for chunk in val.split(","):
                    c_parts = chunk.strip().split()
                    if len(c_parts) >= 2 and c_parts[-1].lstrip("-").isdigit():
                        cur_char["traits"].append({
                            "trait": " ".join(c_parts[:-1]),
                            "level": int(c_parts[-1]),
                        })
            elif key == "ancillaries" and cur_char is not None:
                cur_char["ancillaries"].extend(
                    [a.strip() for a in val.replace(",", " ").split() if a.strip()]
                )
            elif key == "army" and cur_char is not None:
                in_army = True
            elif key == "unit" and cur_char is not None and in_army:
                um = _UNIT_RE.match(line)
                if um:
                    cur_char["army"].append({
                        "unit": um.group(1).strip(),
                        "exp": int(um.group(2)),
                        "armour": int(um.group(3)),
                        "weapon_lvl": int(um.group(4)),
                    })
            elif key == "character_record":
                _finalize_char()
                cur_faction["character_records"].append(val)
            elif key == "relative":
                _finalize_char()
                cur_faction["relatives"].append(val)
            i += 1
            continue

        # Top-level campaign options
        doc["options"][key] = True if not val else _to_num(val)
        i += 1

    _finalize_faction()
    return doc


def parse_descr_strat_file(path: Path) -> dict[str, Any]:
    """Read and parse a ``descr_strat.txt`` file."""
    return parse_descr_strat_text(path.read_text(encoding="utf-8", errors="replace"))


# ---------------------------------------------------------------------------
# 5. export_descr_character_traits.txt
# ---------------------------------------------------------------------------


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
        key = parts[0]
        klow = key.lower()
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
                    cur_level["threshold"] = int(val) if val.lstrip("-").isdigit() else _to_num(val)
                elif klow == "effect":
                    eparts = val.split()
                    if len(eparts) >= 2:
                        cur_level["effects"].append({
                            "attribute": " ".join(eparts[:-1]),
                            "value": _to_num(eparts[-1]),
                        })
            else:
                if klow == "characters":
                    cur_trait["characters"].extend(
                        [c.strip() for c in val.replace(",", " ").split() if c.strip()]
                    )
                elif klow == "antitraits":
                    cur_trait["anti_traits"].extend(
                        [a.strip() for a in val.replace(",", " ").split() if a.strip()]
                    )
                elif klow == "nogoingbacklevel":
                    cur_trait["no_going_back_level"] = int(val) if val.lstrip("-").isdigit() else _to_num(val)
                elif klow == "hidden":
                    cur_trait["hidden"] = True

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
    return parse_character_traits_text(path.read_text(encoding="utf-8", errors="replace"))


# ---------------------------------------------------------------------------
# 6. export_descr_ancillaries.txt
# ---------------------------------------------------------------------------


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
                cur_anc["unique"] = True
            elif klow == "image":
                cur_anc["image"] = _norm_path(val)
            elif klow == "excludecultures":
                cur_anc["exclude_cultures"].extend(
                    [c.strip() for c in val.replace(",", " ").split() if c.strip()]
                )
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
    return parse_ancillaries_text(path.read_text(encoding="utf-8", errors="replace"))
