"""Atomic parsers for M2TW UTF-16LE/UTF-8 localization texts (`export_units.txt`, `names.txt`, `export_vnvs.txt`)."""

from __future__ import annotations

import re
from pathlib import Path

from m2tw_core.i18n import decode_m2tw_text, encode_m2tw_utf16le

_KV_RE = re.compile(r"^\s*\{([^}]+)\}(.*)$")


def parse_m2tw_kv_text(raw_or_text: bytes | str) -> dict[str, str]:
    """Parse M2TW `{key}value` localization text from UTF-16LE bytes or decoded text."""
    text = (
        decode_m2tw_text(bytes(raw_or_text))
        if isinstance(raw_or_text, (bytes, bytearray))
        else raw_or_text
    )
    entries: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.lstrip()
        if not stripped or stripped.startswith("¬"):
            continue
        match = _KV_RE.match(line)
        if match:
            entries[match.group(1)] = match.group(2)
    return entries


def parse_export_units_text(raw_or_text: bytes | str) -> dict[str, str]:
    """Parse `data/text/export_units.txt` (`{key}value` blocks)."""
    return parse_m2tw_kv_text(raw_or_text)


def parse_export_units_file(path: Path) -> dict[str, str]:
    """Read and parse an `export_units.txt` file."""
    return parse_export_units_text(path.read_bytes())


def group_unit_texts(entries: dict[str, str]) -> dict[str, dict[str, str]]:
    """Group flat `export_units.txt` entries into `{unit_dict_key: {name, descr, descr_short}}`."""
    grouped: dict[str, dict[str, str]] = {}
    for key, value in entries.items():
        if key.endswith("_descr_short"):
            base = key[: -len("_descr_short")]
            field = "descr_short"
        elif key.endswith("_descr"):
            base = key[: -len("_descr")]
            field = "descr"
        else:
            base = key
            field = "name"
        bucket = grouped.setdefault(base, {})
        bucket[field] = value
    return grouped


def parse_names_text(raw_or_text: bytes | str) -> dict[str, str]:
    """Parse `data/text/names.txt` (`{key}value` blocks)."""
    return parse_m2tw_kv_text(raw_or_text)


def parse_names_file(path: Path) -> dict[str, str]:
    """Read and parse a `names.txt` file."""
    return parse_names_text(path.read_bytes())


def parse_export_vnvs_text(raw_or_text: bytes | str) -> dict[str, str]:
    """Parse `data/text/export_vnvs.txt` (`{key}value` blocks)."""
    return parse_m2tw_kv_text(raw_or_text)


def parse_export_vnvs_file(path: Path) -> dict[str, str]:
    """Read and parse an `export_vnvs.txt` file."""
    return parse_export_vnvs_text(path.read_bytes())


def serialize_m2tw_kv_text(
    entries: dict[str, str],
    *,
    header: str = "¬ M2TW strings",
) -> bytes:
    """Serialize `{key: value}` mapping to strict M2TW UTF-16LE bytes with BOM and CRLF."""
    lines = [header] if header else []
    for key, value in entries.items():
        lines.append(f"{{{key}}}{value}")
    return encode_m2tw_utf16le("\n".join(lines))
