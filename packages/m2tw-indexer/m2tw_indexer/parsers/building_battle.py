"""Parser for Medieval II: Total War ``descr_building_battle.txt``."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

_CAS_REF_RE = re.compile(r"([^\s,;\"']+\.cas)\b", re.IGNORECASE)


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _normalize_path(val: str) -> str:
    return val.strip().replace("\\", "/")


def _read_braced_lines(lines: list[str], idx: int) -> tuple[list[str], int]:
    """Read lines inside a ``{ ... }`` block starting at or before ``{``."""
    n = len(lines)
    while idx < n and "{" not in lines[idx]:
        idx += 1
    if idx >= n:
        return [], idx
    depth = lines[idx].count("{") - lines[idx].count("}")
    idx += 1
    inner: list[str] = []
    while idx < n and depth > 0:
        line = lines[idx]
        depth += line.count("{") - line.count("}")
        if depth > 0:
            inner.append(line)
        idx += 1
    return inner, idx


def _append_unique(items: list[str], seen: set[str], value: str, *, case_insensitive: bool = True) -> None:
    if not value:
        return
    key = value.lower() if case_insensitive else value
    if key not in seen:
        seen.add(key)
        items.append(value)


def _extract_cas_refs(text: str) -> list[str]:
    return [_normalize_path(m.group(1)) for m in _CAS_REF_RE.finditer(text)]


def _parse_stat_cats(block_lines: list[str]) -> dict[str, dict[str, Any]]:
    stat_cats: dict[str, dict[str, Any]] = {}
    i = 0
    n = len(block_lines)
    while i < n:
        line = block_lines[i]
        if not line or line in ("{", "}"):
            i += 1
            continue
        if i + 1 < n and "{" in block_lines[i + 1]:
            cat_name = line.strip().lower()
            inner, i = _read_braced_lines(block_lines, i + 1)
            cat_doc: dict[str, Any] = {}
            for il in inner:
                kv = il.split(None, 1)
                if len(kv) == 2:
                    k, v = kv[0].lower(), kv[1].strip()
                    cat_doc[k] = int(v) if v.isdigit() else v
            if cat_name:
                stat_cats[cat_name] = cat_doc
            continue
        i += 1
    return stat_cats


def _parse_sub_kv_block(block_lines: list[str]) -> dict[str, Any]:
    doc: dict[str, Any] = {"cas_paths": []}
    seen_cas: set[str] = set()
    for line in block_lines:
        if not line or line in ("{", "}"):
            continue
        for cas_ref in _extract_cas_refs(line):
            _append_unique(doc["cas_paths"], seen_cas, cas_ref)
        kv = line.split(None, 1)
        if len(kv) == 2:
            k, v = kv[0].lower(), kv[1].strip()
            doc[k] = int(v) if v.isdigit() else (_normalize_path(v) if ".cas" in v.lower() else v)
        else:
            doc[line.lower()] = True
    return doc


def _parse_building_battle_block(name: str, block_lines: list[str]) -> dict[str, Any]:
    doc: dict[str, Any] = {
        "building": name,
        "stat_cat": "",
        "localised_name": "",
        "levels": [],
        "cultures": {},
        "items": [],
        "cas_paths": [],
        "props": {},
    }
    seen_items: set[str] = set()
    seen_cas: set[str] = set()

    i = 0
    n = len(block_lines)
    while i < n:
        line = block_lines[i]
        if not line or line in ("{", "}"):
            i += 1
            continue

        for cas_ref in _extract_cas_refs(line):
            _append_unique(doc["cas_paths"], seen_cas, cas_ref)

        low = line.lower()
        if (low == "level" or low.startswith("level ")) and i + 1 < n and "{" in block_lines[i + 1]:
            inner, i = _read_braced_lines(block_lines, i + 1)
            lvl_doc = _parse_sub_kv_block(inner)
            doc["levels"].append(lvl_doc)
            if isinstance(lvl_doc.get("item"), str):
                _append_unique(doc["items"], seen_items, lvl_doc["item"])
            for cas_ref in lvl_doc.get("cas_paths", []):
                _append_unique(doc["cas_paths"], seen_cas, cas_ref)
            continue

        if low.startswith("culture ") and i + 1 < n and "{" in block_lines[i + 1]:
            culture_name = line.split(None, 1)[1].strip().lower()
            inner, i = _read_braced_lines(block_lines, i + 1)
            c_doc = _parse_sub_kv_block(inner)
            if culture_name:
                doc["cultures"][culture_name] = c_doc
            for cas_ref in c_doc.get("cas_paths", []):
                _append_unique(doc["cas_paths"], seen_cas, cas_ref)
            continue

        kv = line.split(None, 1)
        if len(kv) == 2:
            k, v = kv[0].lower(), kv[1].strip()
            if k == "stat_cat":
                doc["stat_cat"] = v
            elif k == "localised_name":
                doc["localised_name"] = v
            elif k == "item":
                norm_v = _normalize_path(v) if ".cas" in v.lower() else v
                _append_unique(doc["items"], seen_items, norm_v)
            elif k == "culture":
                parts = v.split(None, 1)
                if len(parts) == 2:
                    c_name = parts[0].strip().lower()
                    c_val = _normalize_path(parts[1])
                    c_entry = doc["cultures"].setdefault(c_name, {"cas_paths": []})
                    if c_val.lower().endswith(".cas"):
                        c_cas = c_entry.setdefault("cas_paths", [])
                        if c_val.lower() not in {x.lower() for x in c_cas}:
                            c_cas.append(c_val)
                    else:
                        c_entry["model"] = c_val
            else:
                doc["props"][k] = int(v) if v.isdigit() else (_normalize_path(v) if ".cas" in v.lower() else v)
        i += 1

    return doc


def parse_descr_building_battle_full(text: str) -> dict[str, Any]:
    """Parse ``descr_building_battle.txt`` into ``stat_cats`` and ``buildings``."""
    lines = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]
    stat_cats: dict[str, dict[str, Any]] = {}
    buildings: dict[str, dict[str, Any]] = {}
    buildings_order: list[str] = []

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if line in ("{", "}"):
            i += 1
            continue
        if i + 1 < n and "{" in lines[i + 1]:
            name = line.strip()
            inner, i = _read_braced_lines(lines, i + 1)
            if name.lower() == "stat_cats":
                stat_cats.update(_parse_stat_cats(inner))
            elif name.lower() != "spot_items":
                bkey = name.lower()
                buildings[bkey] = _parse_building_battle_block(name, inner)
                if bkey not in buildings_order:
                    buildings_order.append(bkey)
            continue
        i += 1

    return {
        "stat_cats": stat_cats,
        "buildings_order": buildings_order,
        "buildings": buildings,
    }


def parse_descr_building_battle_text(text: str) -> dict[str, dict[str, Any]]:
    """Parse ``descr_building_battle.txt`` into a dict keyed by lowercase building name."""
    return parse_descr_building_battle_full(text)["buildings"]


def parse_descr_building_battle_file(path: Path) -> dict[str, dict[str, Any]]:
    """Read and parse a ``descr_building_battle.txt`` file."""
    return parse_descr_building_battle_text(path.read_text(encoding="utf-8", errors="replace"))
