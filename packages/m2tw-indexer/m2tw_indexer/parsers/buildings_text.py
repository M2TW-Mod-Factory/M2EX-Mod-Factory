"""Atomic parser for `export_buildings.txt` (UTF-16LE/UTF-8) and 5-culture building icon matcher."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, Sequence

from m2tw_core.i18n import decode_m2tw_text, encode_m2tw_utf16le

BUILDING_CULTURES: tuple[str, ...] = (
    "eastern_european",
    "mesoamerican",
    "middle_eastern",
    "northern_european",
    "southern_european",
)

_KV_RE = re.compile(r"^\s*\{([^}]+)\}(.*)$")


def parse_export_buildings_text(raw_or_text: bytes | str) -> dict[str, str]:
    """Parse M2TW `export_buildings.txt` (`{key}value`) from UTF-16LE bytes or text."""
    text = decode_m2tw_text(bytes(raw_or_text)) if isinstance(raw_or_text, (bytes, bytearray)) else raw_or_text
    entries: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.lstrip()
        if not stripped or stripped.startswith("¬"):
            continue
        m = _KV_RE.match(line)
        if m:
            entries[m.group(1)] = m.group(2)
    return entries


def parse_export_buildings_file(path: Path) -> dict[str, str]:
    """Read and parse an `export_buildings.txt` file."""
    return parse_export_buildings_text(path.read_bytes())


def serialize_export_buildings_text(entries: dict[str, str]) -> bytes:
    """Serialize `{key: value}` mapping to strict M2TW UTF-16LE bytes with BOM and CRLF."""
    lines = ["¬ M2TW strings"]
    for key, value in entries.items():
        lines.append(f"{{{key}}}{value}")
    return encode_m2tw_utf16le("\n".join(lines))


def match_building_icon_paths(
    level_names: Iterable[str],
    available_paths: Iterable[str],
    *,
    cultures: Sequence[str] = BUILDING_CULTURES,
    include_constructed: bool = False,
) -> dict[str, dict[str, str]]:
    """Match EDB building level names to 5-culture `#<culture>_<level>.tga` UI icon paths."""
    lookup: dict[str, str] = {}
    for path in available_paths:
        norm = path.replace("\\", "/").strip()
        if norm:
            lookup[norm.lower()] = norm

    matched: dict[str, dict[str, str]] = {}
    for level in level_names:
        lvl_low = level.strip().lower()
        if not lvl_low:
            continue
        per_culture: dict[str, str] = {}
        for culture in cultures:
            base_cand = f"data/ui/{culture}/buildings/#{culture}_{lvl_low}.tga"
            if base_cand in lookup:
                per_culture[culture] = lookup[base_cand]
            if include_constructed:
                cons_cand = f"data/ui/{culture}/buildings/#{culture}_{lvl_low}_constructed.tga"
                if cons_cand in lookup:
                    per_culture[f"{culture}_constructed"] = lookup[cons_cand]
        if per_culture:
            matched[level] = per_culture
    return matched
