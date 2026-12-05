"""Parser for Medieval II: Total War ``descr_mount.txt``."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

_KV_RE = re.compile(r"^(\S+)\s+(.+)$")


def _coerce_mount_value(val: str) -> Any:
    """Coerce numeric or comma-separated numeric values while preserving strings."""
    parts = [p.strip() for p in val.split(",")]
    if len(parts) > 1:
        nums: list[float] = []
        for p in parts:
            try:
                nums.append(float(p))
            except ValueError:
                return val
        return nums
    try:
        if "." in val or "e" in val.lower():
            return float(val)
        return int(val)
    except ValueError:
        return val


def parse_descr_mount_text(text: str) -> dict[str, dict[str, Any]]:
    """Parse ``descr_mount.txt`` into a dict keyed by lowercase mount ``type``."""
    entries: dict[str, dict[str, Any]] = {}
    cur: dict[str, Any] | None = None
    for raw_line in text.splitlines():
        line = raw_line.split(";")[0].strip()
        if not line:
            continue
        m = _KV_RE.match(line)
        if not m:
            continue
        key, val = m.group(1).lower(), m.group(2).strip()
        if key == "type":
            if cur and cur.get("type"):
                entries[str(cur["type"]).lower()] = cur
            cur = {"type": val}
        elif cur is not None:
            cur[key] = _coerce_mount_value(val)
    if cur and cur.get("type"):
        entries[str(cur["type"]).lower()] = cur
    return entries


def parse_descr_mount_file(path: Path) -> dict[str, dict[str, Any]]:
    """Read and parse a ``descr_mount.txt`` file."""
    return parse_descr_mount_text(path.read_text(encoding="utf-8", errors="replace"))
