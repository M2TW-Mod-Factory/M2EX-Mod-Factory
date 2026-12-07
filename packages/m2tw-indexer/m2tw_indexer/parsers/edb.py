"""Parser and structured JSON <-> text generator for `export_descr_buildings.txt` (EDB)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

_RECRUIT_RE = re.compile(
    r'^recruit_pool\s+"([^"]+)"\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)(?:\s+(requires\s+.+))?$',
    re.IGNORECASE,
)


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _parse_level_header(line: str) -> tuple[str, str, str]:
    """Parse `<level_name> <settlement_type> [requires ...]`."""
    req_idx = line.lower().find(" requires ")
    if req_idx != -1:
        head = line[:req_idx].strip()
        req = line[req_idx + 1 :].strip()
    else:
        head = line.strip()
        req = ""
    parts = head.split(None, 1)
    lvl_name = parts[0] if parts else ""
    settle_type = parts[1].strip() if len(parts) > 1 else "city"
    return lvl_name, settle_type, req


def _read_braced_lines(lines: list[str], idx: int) -> tuple[list[str], int]:
    """Read lines inside a `{ ... }` block starting at or before the opening `{`."""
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


def _parse_level_block(header: str, block_lines: list[str]) -> dict[str, Any]:
    """Parse a single building level `{ ... }` block."""
    lvl_name, settle_type, req = _parse_level_header(header)
    lvl_doc: dict[str, Any] = {
        "name": lvl_name,
        "settlement_type": settle_type,
        "requires": req,
        "recruit_pools": [],
        "capabilities": [],
        "faction_capabilities": [],
        "upgrades": [],
        "props": {},
    }
    bi = 0
    bn = len(block_lines)
    while bi < bn:
        ll = block_lines[bi]
        ll_low = ll.lower()
        if ll in ("{", "}") or not ll:
            bi += 1
            continue
        if ll_low == "capability" or ll_low.startswith("capability "):
            inner, bi = _read_braced_lines(block_lines, bi)
            for cl in inner:
                if not cl or cl in ("{", "}"):
                    continue
                rm = _RECRUIT_RE.match(cl)
                if rm:
                    lvl_doc["recruit_pools"].append({
                        "unit": rm.group(1),
                        "initial": float(rm.group(2)),
                        "rate": float(rm.group(3)),
                        "max": float(rm.group(4)),
                        "exp": int(float(rm.group(5))),
                        "requires": rm.group(6) or "",
                    })
                else:
                    lvl_doc["capabilities"].append(cl)
            continue
        if ll_low == "faction_capability" or ll_low.startswith("faction_capability "):
            inner, bi = _read_braced_lines(block_lines, bi)
            for fl in inner:
                if fl and fl not in ("{", "}"):
                    lvl_doc["faction_capabilities"].append(fl)
            continue
        if ll_low == "upgrades" or ll_low.startswith("upgrades "):
            inner, bi = _read_braced_lines(block_lines, bi)
            for ul in inner:
                if ul and ul not in ("{", "}"):
                    lvl_doc["upgrades"].append(ul)
            continue
        kv = ll.split(None, 1)
        if len(kv) == 2:
            k, v = kv[0].lower(), kv[1].strip()
            lvl_doc["props"][k] = int(v) if v.isdigit() else v
        bi += 1
    return lvl_doc


def _parse_building_block(b_name: str, block_lines: list[str]) -> dict[str, Any]:
    """Parse the body of a `building <name> { ... }` block."""
    b_doc: dict[str, Any] = {
        "building": b_name,
        "convert_to": "",
        "religion": "",
        "levels_order": [],
        "levels": {},
        "plugins": [],
        "has_plugins": False,
    }
    bi = 0
    bn = len(block_lines)
    while bi < bn:
        bl = block_lines[bi]
        low = bl.lower()
        if not bl or bl in ("{", "}"):
            bi += 1
            continue
        if low.startswith("convert_to "):
            b_doc["convert_to"] = bl.split(None, 1)[1].strip()
            bi += 1
            continue
        if low.startswith("religion "):
            b_doc["religion"] = bl.split(None, 1)[1].strip()
            bi += 1
            continue
        if low.startswith("levels "):
            b_doc["levels_order"] = bl.split()[1:]
            inner_levels, bi = _read_braced_lines(block_lines, bi + 1)
            li = 0
            ln = len(inner_levels)
            while li < ln:
                header = inner_levels[li]
                if not header or header in ("{", "}"):
                    li += 1
                    continue
                if li + 1 < ln and inner_levels[li + 1] == "{":
                    lvl_lines, li = _read_braced_lines(inner_levels, li + 1)
                    lvl_doc = _parse_level_block(header, lvl_lines)
                    if lvl_doc["name"]:
                        b_doc["levels"][lvl_doc["name"]] = lvl_doc
                    continue
                li += 1
            continue
        if low == "plugins" or low.startswith("plugins "):
            b_doc["has_plugins"] = True
            inner_plugins, bi = _read_braced_lines(block_lines, bi)
            b_doc["plugins"] = [pl for pl in inner_plugins if pl and pl not in ("{", "}")]
            continue
        bi += 1
    return b_doc


def parse_edb_full(text: str) -> dict[str, Any]:
    """Parse full `export_descr_buildings.txt` including `hidden_resources` and building order."""
    lines = text.splitlines()
    hidden_resources: list[str] = []
    buildings: dict[str, dict[str, Any]] = {}
    buildings_order: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        s = _strip_comment(lines[i])
        low = s.lower()
        if low.startswith("hidden_resources"):
            parts = s.split()[1:]
            hidden_resources.extend(parts)
            i += 1
            continue
        if not low.startswith("building "):
            i += 1
            continue
        b_name = s.split(None, 1)[1].strip()
        raw_block, i = _read_braced_lines([_strip_comment(ln) for ln in lines], i + 1)
        b_doc = _parse_building_block(b_name, raw_block)
        bkey = b_name.lower()
        buildings[bkey] = b_doc
        buildings_order.append(bkey)

    return {
        "hidden_resources": hidden_resources,
        "buildings_order": buildings_order,
        "buildings": buildings,
    }


def parse_edb_text(text: str) -> dict[str, dict[str, Any]]:
    """Parse `export_descr_buildings.txt` into a dict keyed by lowercase building chain name."""
    return parse_edb_full(text)["buildings"]


def merge_unit_recruits_into_edb(
    buildings: dict[str, dict[str, Any]],
    unit_recruits: list[dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    """Inject structured unit recruitment entries into matching EDB building levels."""
    for rec in unit_recruits:
        bkey = str(rec.get("building") or "").strip().lower()
        lkey = str(rec.get("level") or "").strip()
        b_doc = buildings.get(bkey)
        if not b_doc:
            continue
        lvl = b_doc.get("levels", {}).get(lkey)
        if not lvl:
            continue
        factions = rec.get("factions") or []
        req = rec.get("requires") or (f"requires factions {{ {', '.join(factions)}, }}" if factions else "")
        pool_entry = {
            "unit": str(rec["unit"]),
            "initial": rec.get("initial", 1),
            "rate": rec.get("rate", 0.25),
            "max": rec.get("max", 2),
            "exp": rec.get("exp", 0),
            "requires": req,
        }
        pools = lvl.setdefault("recruit_pools", [])
        if not any(p["unit"] == pool_entry["unit"] and p["requires"] == pool_entry["requires"] for p in pools):
            pools.append(pool_entry)
    return buildings


def serialize_edb_building(b_doc: dict[str, Any]) -> str:
    """Render a structured building dict back into valid `export_descr_buildings.txt` text."""
    lines = [f"building {b_doc['building']}", "{"]
    if b_doc.get("convert_to"):
        lines.append(f"    convert_to {b_doc['convert_to']}")
    if b_doc.get("religion"):
        lines.append(f"    religion {b_doc['religion']}")
    order = b_doc.get("levels_order") or list((b_doc.get("levels") or {}).keys())
    lines.append(f"    levels {' '.join(order)}")
    lines.append("    {")
    for lname in order:
        lvl = (b_doc.get("levels") or {}).get(lname)
        if not lvl:
            continue
        req = f" {lvl['requires']}" if lvl.get("requires") else ""
        lines.append(f"        {lname} {lvl.get('settlement_type', 'city')}{req}")
        lines.append("        {")
        props = dict(lvl.get("props") or {})
        if "convert_to" in props:
            lines.append(f"            convert_to {props.pop('convert_to')}")
        lines.append("            capability")
        lines.append("            {")
        for rp in lvl.get("recruit_pools") or []:
            r_req = f"  {rp['requires']}" if rp.get("requires") else ""
            lines.append(
                f"                recruit_pool \"{rp['unit']}\"  {rp['initial']}   {rp['rate']}   {rp['max']}  {rp['exp']}{r_req}"
            )
        for cap in lvl.get("capabilities") or []:
            lines.append(f"                {cap}")
        lines.append("            }")
        if lvl.get("faction_capabilities"):
            lines.append("            faction_capability")
            lines.append("            {")
            for fcap in lvl["faction_capabilities"]:
                lines.append(f"                {fcap}")
            lines.append("            }")
        prop_order = [
            "material",
            "destroy_on_conquest",
            "downgrade_on_conquest",
            "construction",
            "cost",
            "settlement_min",
        ]
        seen_props: set[str] = set()
        for pk in prop_order:
            if pk in props:
                seen_props.add(pk)
                lines.append(f"            {pk} {props[pk]}")
        for pk, pv in props.items():
            if pk not in seen_props:
                lines.append(f"            {pk} {pv}")
        if lvl.get("upgrades"):
            lines.append("            upgrades")
            lines.append("            {")
            for u in lvl["upgrades"]:
                lines.append(f"                {u}")
            lines.append("            }")
        lines.append("        }")
    lines.append("    }")
    if b_doc.get("has_plugins") or b_doc.get("plugins"):
        lines.append("    plugins")
        lines.append("    {")
        for pl in b_doc.get("plugins") or []:
            lines.append(f"        {pl}")
        lines.append("    }")
    lines.append("}")
    return "\n".join(lines) + "\n"


def serialize_edb_file(edb_doc: dict[str, Any]) -> str:
    """Render a full parsed EDB document (`hidden_resources` + all buildings) back to text."""
    parts: list[str] = []
    hidden = edb_doc.get("hidden_resources") or []
    if hidden:
        parts.append(f"hidden_resources {' '.join(hidden)}\n")
    buildings = edb_doc.get("buildings") or {}
    order = edb_doc.get("buildings_order") or list(buildings.keys())
    for bkey in order:
        b_doc = buildings.get(bkey)
        if b_doc:
            parts.append(serialize_edb_building(b_doc))
    return "\n".join(parts)


def parse_edb_file(path: Path) -> dict[str, dict[str, Any]]:
    """Read and parse an `export_descr_buildings.txt` file."""
    return parse_edb_text(path.read_text(encoding="utf-8", errors="replace"))


def parse_edb_full_file(path: Path) -> dict[str, Any]:
    """Read and parse a full `export_descr_buildings.txt` file."""
    return parse_edb_full(path.read_text(encoding="utf-8", errors="replace"))
