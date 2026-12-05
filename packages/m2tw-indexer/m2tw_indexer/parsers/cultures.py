"""Parser for Medieval II: Total War ``descr_cultures.txt``."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _normalize_asset_path(val: str) -> str:
    return val.strip().replace("\\", "/")


def _split_cas_and_tag(val: str) -> tuple[str, str]:
    """Split ``<path.cas>[, <battle_tag>]`` into normalized path and optional tag."""
    parts = [p.strip() for p in val.split(",", 1)]
    cas_path = _normalize_asset_path(parts[0]) if parts else ""
    tag = parts[1].strip() if len(parts) > 1 else ""
    return cas_path, tag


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


def _parse_settlements_block(block_lines: list[str]) -> dict[str, dict[str, str]]:
    """Parse nested settlement-level blocks inside a culture's ``{ ... }`` section."""
    settlements: dict[str, dict[str, str]] = {}
    i = 0
    n = len(block_lines)
    while i < n:
        line = block_lines[i]
        if not line or line in ("{", "}"):
            i += 1
            continue
        if i + 1 < n and "{" in block_lines[i + 1]:
            level_name = line.strip().lower()
            inner, i = _read_braced_lines(block_lines, i + 1)
            entry: dict[str, str] = {}
            for il in inner:
                if not il or il in ("{", "}"):
                    continue
                kv = il.split(None, 1)
                if len(kv) != 2:
                    continue
                k, v = kv[0].lower(), kv[1].strip()
                if k == "normal":
                    cas_path, battle_tag = _split_cas_and_tag(v)
                    entry["normal"] = cas_path
                    if battle_tag:
                        entry["battle_tag"] = battle_tag
                elif k == "card":
                    entry["card"] = _normalize_asset_path(v)
                else:
                    entry[k] = v
            if level_name:
                settlements[level_name] = entry
            continue
        i += 1
    return settlements


def _append_unique_cas(cas_paths: list[str], seen: set[str], path_str: str) -> None:
    norm = _normalize_asset_path(path_str)
    if norm and norm.lower().endswith(".cas") and norm.lower() not in seen:
        seen.add(norm.lower())
        cas_paths.append(norm)


def parse_descr_cultures_full(text: str) -> dict[str, Any]:
    """Parse ``descr_cultures.txt`` into global icons and an ordered dict of arbitrary cultures."""
    raw_lines = [_strip_comment(ln) for ln in text.splitlines()]
    lines = [ln for ln in raw_lines if ln]

    globals_doc: dict[str, str] = {}
    cultures: dict[str, dict[str, Any]] = {}
    cultures_order: list[str] = []

    i = 0
    n = len(lines)
    cur: dict[str, Any] | None = None
    seen_cas: set[str] = set()

    def _finalize_cur() -> None:
        nonlocal cur
        if cur and cur.get("culture"):
            key = str(cur["culture"]).lower()
            cultures[key] = cur
            if key not in cultures_order:
                cultures_order.append(key)
        cur = None

    while i < n:
        line = lines[i]
        kv = line.split(None, 1)
        key = kv[0].lower()
        val = kv[1].strip() if len(kv) > 1 else ""

        if key == "culture":
            _finalize_cur()
            seen_cas = set()
            cur = {
                "culture": val,
                "portrait_mapping": "",
                "rebel_standard_index": None,
                "settlements": {},
                "structures": {},
                "ports": [],
                "agents": {},
                "cas_paths": [],
                "props": {},
            }
            i += 1
            continue

        if cur is None:
            if val:
                globals_doc[key] = _normalize_asset_path(val)
            i += 1
            continue

        if line == "{":
            inner, i = _read_braced_lines(lines, i)
            settlements = _parse_settlements_block(inner)
            cur["settlements"].update(settlements)
            for s_doc in settlements.values():
                _append_unique_cas(cur["cas_paths"], seen_cas, s_doc.get("normal", ""))
            continue

        if key == "portrait_mapping":
            cur["portrait_mapping"] = val
        elif key == "rebel_standard_index":
            try:
                cur["rebel_standard_index"] = int(val)
            except ValueError:
                cur["rebel_standard_index"] = val
        elif key in ("fort", "fort_wall", "fishing_village", "watchtower"):
            cas_path, battle_tag = _split_cas_and_tag(val)
            struct_entry: dict[str, str] = {"model": cas_path}
            if battle_tag:
                struct_entry["battle_tag"] = battle_tag
            cur["structures"][key] = struct_entry
            _append_unique_cas(cur["cas_paths"], seen_cas, cas_path)
        elif key in ("port_land", "port_sea"):
            cas_path, battle_tag = _split_cas_and_tag(val)
            port_entry: dict[str, str] = {"type": key, "model": cas_path}
            if battle_tag:
                port_entry["battle_tag"] = battle_tag
            cur["ports"].append(port_entry)
            _append_unique_cas(cur["cas_paths"], seen_cas, cas_path)
        elif key.endswith("_cost"):
            try:
                cur["props"][key] = int(val)
            except ValueError:
                cur["props"][key] = val
        elif val:
            tokens = val.split()
            if len(tokens) >= 4 and any(t.lower().endswith(".tga") for t in tokens[:3]):
                agent_entry: dict[str, Any] = {
                    "card": _normalize_asset_path(tokens[0]),
                    "info_card": _normalize_asset_path(tokens[1]),
                    "icon": _normalize_asset_path(tokens[2]),
                }
                if len(tokens) >= 4:
                    try:
                        agent_entry["cost"] = int(tokens[3])
                    except ValueError:
                        agent_entry["cost"] = tokens[3]
                if len(tokens) > 4:
                    agent_entry["extra"] = tokens[4:]
                cur["agents"][key] = agent_entry
            else:
                cur["props"][key] = val
        i += 1

    _finalize_cur()
    return {
        "globals": globals_doc,
        "cultures_order": cultures_order,
        "cultures": cultures,
    }


def parse_descr_cultures_text(text: str) -> dict[str, dict[str, Any]]:
    """Parse ``descr_cultures.txt`` into a dict keyed by lowercase culture name."""
    return parse_descr_cultures_full(text)["cultures"]


def parse_descr_cultures_file(path: Path) -> dict[str, dict[str, Any]]:
    """Read and parse a ``descr_cultures.txt`` file."""
    return parse_descr_cultures_text(path.read_text(encoding="utf-8", errors="replace"))
