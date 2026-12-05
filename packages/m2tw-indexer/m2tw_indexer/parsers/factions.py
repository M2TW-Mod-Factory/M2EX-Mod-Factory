"""Parsers for Medieval II: Total War ``descr_sm_factions.txt`` and ``descr_beliefs.txt``."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

_KV_RE = re.compile(r"^(\S+)\s+(.+)$")
_RGB_RE = re.compile(r"red\s+(\d+)\s*,\s*green\s+(\d+)\s*,\s*blue\s+(\d+)", re.IGNORECASE)

_PATH_KEYS = {"symbol", "rebel_symbol", "loading_logo"}
_BOOL_TRUE = {"yes", "true"}
_BOOL_FALSE = {"no", "false"}


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _parse_rgb(val: str) -> dict[str, int] | str:
    m = _RGB_RE.search(val)
    if not m:
        return val
    return {"r": int(m.group(1)), "g": int(m.group(2)), "b": int(m.group(3))}


def _coerce_faction_value(key: str, val: str) -> Any:
    if key in _PATH_KEYS:
        return val.strip().replace("\\", "/")
    if key in ("primary_colour", "secondary_colour"):
        return _parse_rgb(val)
    low = val.lower()
    if low in _BOOL_TRUE:
        return True
    if low in _BOOL_FALSE:
        return False
    try:
        return int(val)
    except ValueError:
        return val


def parse_descr_sm_factions_text(text: str) -> dict[str, dict[str, Any]]:
    """Parse ``descr_sm_factions.txt`` into a dict keyed by lowercase faction name."""
    factions: dict[str, dict[str, Any]] = {}
    cur: dict[str, Any] | None = None

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line)
        if not line:
            continue
        m = _KV_RE.match(line)
        if not m:
            continue
        key, val = m.group(1).lower(), m.group(2).strip()
        if key == "faction":
            if cur and cur.get("faction"):
                factions[str(cur["faction"]).lower()] = cur
            cur = {"faction": val}
        elif cur is not None:
            cur[key] = _coerce_faction_value(key, val)

    if cur and cur.get("faction"):
        factions[str(cur["faction"]).lower()] = cur
    return factions


def parse_descr_sm_factions_file(path: Path) -> dict[str, dict[str, Any]]:
    """Read and parse a ``descr_sm_factions.txt`` file."""
    return parse_descr_sm_factions_text(path.read_text(encoding="utf-8", errors="replace"))


def parse_descr_beliefs_text(text: str) -> dict[str, dict[str, Any]]:
    """Parse ``descr_beliefs.txt`` into a dict keyed by lowercase belief tag."""
    tokens = [ln for raw in text.splitlines() if (ln := _strip_comment(raw))]
    beliefs: dict[str, dict[str, Any]] = {}
    for i in range(0, len(tokens), 5):
        chunk = tokens[i : i + 5]
        if len(chunk) < 5:
            break
        tag = chunk[0].strip()
        if not tag:
            continue
        beliefs[tag.lower()] = {
            "belief": tag,
            "order_pip": chunk[1].replace("\\", "/"),
            "unrest_pip": chunk[2].replace("\\", "/"),
            "order_tooltip": chunk[3],
            "unrest_tooltip": chunk[4],
        }
    return beliefs


def parse_descr_beliefs_file(path: Path) -> dict[str, dict[str, Any]]:
    """Read and parse a ``descr_beliefs.txt`` file."""
    return parse_descr_beliefs_text(path.read_text(encoding="utf-8", errors="replace"))
