"""Atomic UTF-16LE `export_units.txt` missing-key filler."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from m2tw_core.contracts import resolve_case_insensitive

_TEXT_KEY_RE = re.compile(r"^\s*\{([^}]+)\}", re.MULTILINE)


def _decode_m2tw_text(raw: bytes) -> str:
    if raw.startswith(b"\xff\xfe"):
        return raw[2:].decode("utf-16-le", errors="ignore")
    if raw.startswith(b"\xfe\xff"):
        return raw[2:].decode("utf-16-be", errors="ignore")
    return raw.decode("utf-8", errors="ignore")


def fill_missing_unit_texts(
    mod_dir: Path | str,
    units: list[dict[str, Any]],
) -> list[str]:
    """Append missing `{dict}`, `{dict}_descr`, `{dict}_descr_short` keys in UTF-16LE BOM + CRLF."""
    root = Path(mod_dir).resolve()
    txt_path = resolve_case_insensitive(root, "data/text/export_units.txt")
    if txt_path is not None and txt_path.is_file():
        existing = _decode_m2tw_text(txt_path.read_bytes())
    else:
        txt_path = root / "data/text/export_units.txt"
        existing = ""

    text_keys = {m.group(1).strip() for m in _TEXT_KEY_RE.finditer(existing)}
    appended_lines: list[str] = []
    added_keys: list[str] = []

    for u in units:
        utype = str(u.get("type") or "").strip()
        dkey = str(u.get("dictionary") or "").strip()
        if not dkey:
            continue
        display_name = utype or dkey.replace("_", " ")
        defaults = [
            (dkey, display_name),
            (f"{dkey}_descr", f"{display_name} - Auto-generated unit description."),
            (f"{dkey}_descr_short", display_name),
        ]
        for key, val in defaults:
            if key not in text_keys:
                appended_lines.append(f"{{{key}}}\t{val}\r\n")
                text_keys.add(key)
                added_keys.append(key)

    if appended_lines:
        body = existing.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\r\n")
        if body and not body.endswith("\r\n"):
            body += "\r\n"
        body += "".join(appended_lines)
        txt_path.parent.mkdir(parents=True, exist_ok=True)
        txt_path.write_bytes(b"\xff\xfe" + body.encode("utf-16-le"))

    return added_keys
