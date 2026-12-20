"""Pure read-only gate verifying unit cards, unit info images, and `export_units.txt` keys."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from m2tw_core.contracts import resolve_case_insensitive
from m2tw_indexer.parsers.edu import parse_edu_text

_TEXT_KEY_RE = re.compile(r"^\s*\{([^}]+)\}", re.MULTILINE)


def _decode_m2tw_text(raw: bytes) -> str:
    if raw.startswith(b"\xff\xfe"):
        return raw[2:].decode("utf-16-le", errors="ignore")
    if raw.startswith(b"\xfe\xff"):
        return raw[2:].decode("utf-16-be", errors="ignore")
    return raw.decode("utf-8", errors="ignore")


def collect_mod_units(mod_dir: Path | str) -> list[dict[str, Any]]:
    """Collect unit records from both `data/export_descr_unit.txt` and `data/custom_units/*.txt`."""
    root = Path(mod_dir).resolve()
    collected: list[dict[str, Any]] = []
    seen: set[str] = set()

    def _ingest(text: str) -> None:
        for u in parse_edu_text(text):
            dkey = str(u.get("dictionary") or "").strip()
            if not dkey or dkey in seen:
                continue
            seen.add(dkey)
            collected.append(u)

    edu_path = resolve_case_insensitive(root, "data/export_descr_unit.txt")
    if edu_path is not None and edu_path.is_file():
        _ingest(edu_path.read_text(encoding="latin-1", errors="ignore"))

    custom_dir = resolve_case_insensitive(root, "data/custom_units")
    if custom_dir is not None and custom_dir.is_dir():
        for txt_file in sorted(custom_dir.glob("*.txt")):
            if txt_file.is_file():
                _ingest(txt_file.read_text(encoding="latin-1", errors="ignore"))

    return collected


def check_missing_unit_cards_and_texts(mod_dir: Path | str) -> dict[str, Any]:
    """Read-only gate: verify every unit in EDU and `custom_units/*.txt` has cards, info TGA, and text keys."""
    root = Path(mod_dir).resolve()
    units = collect_mod_units(root)
    if not units:
        return {
            "checked_units": 0,
            "missing_unit_cards": [],
            "missing_unit_info": [],
            "missing_unit_texts": [],
            "missing_count": 0,
            "ok": True,
        }

    text_keys: set[str] = set()
    txt_path = resolve_case_insensitive(root, "data/text/export_units.txt")
    if txt_path is not None and txt_path.is_file():
        txt_content = _decode_m2tw_text(txt_path.read_bytes())
        text_keys = {m.group(1).strip() for m in _TEXT_KEY_RE.finditer(txt_content)}

    missing_cards: list[dict[str, str]] = []
    missing_info: list[dict[str, str]] = []
    missing_texts: list[dict[str, Any]] = []

    for u in units:
        utype = str(u.get("type") or "")
        dkey = str(u.get("dictionary") or "").strip()
        if not dkey:
            continue
        factions = [str(f).strip() for f in (u.get("ownership") or []) if str(f).strip()]
        for fid in factions:
            card_rel = f"data/ui/units/{fid}/#{dkey}.tga"
            if resolve_case_insensitive(root, card_rel) is None:
                missing_cards.append(
                    {
                        "unit_type": utype,
                        "dictionary": dkey,
                        "faction": fid,
                        "expected_path": card_rel,
                    }
                )
            info_rel = f"data/ui/unit_info/{fid}/{dkey}_info.tga"
            if resolve_case_insensitive(root, info_rel) is None:
                missing_info.append(
                    {
                        "unit_type": utype,
                        "dictionary": dkey,
                        "faction": fid,
                        "expected_path": info_rel,
                    }
                )

        required_text_keys = [dkey, f"{dkey}_descr", f"{dkey}_descr_short"]
        missing_k = [k for k in required_text_keys if k not in text_keys]
        if missing_k:
            missing_texts.append(
                {
                    "unit_type": utype,
                    "dictionary": dkey,
                    "missing_keys": missing_k,
                }
            )

    missing_count = len(missing_cards) + len(missing_info) + len(missing_texts)
    return {
        "checked_units": len(units),
        "missing_unit_cards": missing_cards,
        "missing_unit_info": missing_info,
        "missing_unit_texts": missing_texts,
        "missing_count": missing_count,
        "ok": missing_count == 0,
    }
