"""Atomic structured parser for M2TW `descr_sounds*.txt` and `export_descr_sounds*.txt`.

Extracts:
- `DEFAULT:` modifier presets and global audio settings
- `include` / `source` directives and `accent` -> faction mappings
- `BANK:` sound banks, selector contexts, `event ... end` blocks, and sample modifiers
- Normalized `audio_refs` (`<folder>/<sample>`) for cross-referencing audio assets
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

_EVENT_FLAG_MODIFIERS = frozenset({
    "3d",
    "1d",
    "streamed",
    "looped",
    "ducking",
    "ignore_pause",
})

_EVENT_VALUE_MODIFIERS = frozenset({
    "mindist",
    "maxdist",
    "minpitch",
    "maxpitch",
    "priority",
    "volume",
    "rndvolume",
    "probability",
    "distancepriority",
    "fadein",
    "fadeout",
    "delay",
    "randomdelay",
    "probradius",
    "pan",
    "effect_level",
    "dry_level",
    "wet_level",
    "pref",
})

_ALL_MODIFIER_KEYS = _EVENT_FLAG_MODIFIERS | _EVENT_VALUE_MODIFIERS

_SELECTOR_KEYS = frozenset({
    "accent",
    "class",
    "vocal",
    "unit",
    "weapon",
    "weapon_type",
    "hit",
    "type",
    "mode",
    "action",
    "season",
    "climates",
    "terrain",
    "level",
    "faction",
    "factions",
    "religion",
    "culture",
    "attitude",
    "condition",
    "event_type",
})


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _normalize_asset_path(val: str) -> str:
    return val.strip().replace("\\", "/")


def _coerce_scalar(raw: str) -> Any:
    s = raw.strip()
    if not s:
        return ""
    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    num_s = s[:-1] if (low.endswith("f") and len(s) > 1 and s[-2].isdigit()) else s
    try:
        if "." not in num_s and "e" not in num_s.lower():
            return int(num_s)
        return float(num_s)
    except ValueError:
        return s


def _parse_modifiers(tokens: list[str]) -> dict[str, Any]:
    """Parse M2TW sound modifier tokens into a structured dict."""
    mods: dict[str, Any] = {}
    i = 0
    while i < len(tokens):
        key = tokens[i].lower()
        if key in _EVENT_FLAG_MODIFIERS:
            mods[key] = True
            i += 1
        elif key in _EVENT_VALUE_MODIFIERS and i + 1 < len(tokens):
            mods[key] = _coerce_scalar(tokens[i + 1])
            i += 2
        else:
            mods.setdefault("extra", []).append(tokens[i])
            i += 1
    return mods


def _parse_sample_line(line: str, current_folder: str | None) -> dict[str, Any]:
    """Parse a sample entry inside an `event ... end` block."""
    tokens = line.split()
    mod_start = len(tokens)
    for idx in range(1, len(tokens)):
        if tokens[idx].lower() in _ALL_MODIFIER_KEYS:
            mod_start = idx
            break
    sample_name = " ".join(tokens[:mod_start])
    modifiers = _parse_modifiers(tokens[mod_start:]) if mod_start < len(tokens) else {}

    clean_sample = _normalize_asset_path(sample_name)
    if current_folder and "/" not in clean_sample:
        audio_ref = f"{current_folder.rstrip('/')}/{clean_sample}"
    else:
        audio_ref = clean_sample

    return {
        "sample": sample_name,
        "folder": current_folder,
        "audio_ref": audio_ref,
        "modifiers": modifiers,
    }


def _parse_event_header(rest: str, current_bank: str | None, context: dict[str, str]) -> dict[str, Any]:
    """Parse an `event [name] [modifiers...]` header line."""
    tokens = rest.split() if rest else []
    name: str | None = None
    mod_tokens = tokens
    if tokens and tokens[0].lower() not in _ALL_MODIFIER_KEYS:
        name = tokens[0]
        mod_tokens = tokens[1:]

    return {
        "name": name,
        "bank": current_bank,
        "context": dict(context),
        "modifiers": _parse_modifiers(mod_tokens),
        "folders": [],
        "samples": [],
    }


def parse_sounds_text(text: str, *, source_name: str | None = None) -> dict[str, Any]:
    """Parse `descr_sounds*.txt` or `export_descr_sounds*.txt` text into banks, events, and audio refs."""
    defaults: list[dict[str, Any]] = []
    globals_map: dict[str, Any] = {}
    includes: list[str] = []
    sources: list[str] = []
    accents: dict[str, list[str]] = {}
    banks: dict[str, dict[str, Any]] = {}
    events: list[dict[str, Any]] = []
    audio_refs: list[str] = []
    seen_refs: set[str] = set()

    current_bank: str | None = None
    current_accent: str | None = None
    context: dict[str, str] = {}
    current_event: dict[str, Any] | None = None
    current_folder: str | None = None

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line)
        if not line:
            continue

        parts = line.split(None, 1)
        head = parts[0]
        head_low = head.lower()
        rest = parts[1].strip() if len(parts) > 1 else ""

        if current_event is not None:
            if head_low == "end":
                events.append(current_event)
                if current_bank is not None:
                    banks[current_bank]["events"].append(current_event)
                    banks[current_bank]["event_count"] += 1
                current_event = None
                current_folder = None
            elif head_low == "folder" and rest:
                current_folder = _normalize_asset_path(rest)
                if current_folder not in current_event["folders"]:
                    current_event["folders"].append(current_folder)
            else:
                sample = _parse_sample_line(line, current_folder)
                current_event["samples"].append(sample)
                ref = sample["audio_ref"]
                if ref not in seen_refs:
                    seen_refs.add(ref)
                    audio_refs.append(ref)
            continue

        if head_low == "default:":
            if rest:
                defaults.append(_parse_modifiers(rest.split()))
            continue

        if head_low == "include" and rest:
            includes.append(_normalize_asset_path(rest))
            continue

        if head_low == "source" and rest:
            sources.append(_normalize_asset_path(rest))
            continue

        if head_low == "bank:" and rest:
            current_bank = rest.split()[0]
            context.clear()
            banks.setdefault(current_bank, {"name": current_bank, "event_count": 0, "events": []})
            continue

        if head_low == "event":
            current_event = _parse_event_header(rest, current_bank, context)
            current_folder = None
            continue

        if current_bank is None and head_low == "accent" and rest:
            current_accent = rest.split()[0]
            accents.setdefault(current_accent, [])
            continue

        if current_bank is None and current_accent is not None and head_low == "factions" and rest:
            facs = [f.strip() for f in rest.split(",") if f.strip()]
            accents[current_accent].extend(facs)
            continue

        if current_bank is not None and head_low in _SELECTOR_KEYS:
            context[head_low] = rest
            continue

        if current_bank is None and rest:
            vals = [_coerce_scalar(tok) for tok in rest.split()]
            globals_map[head] = vals[0] if len(vals) == 1 else vals

    return {
        "present": True,
        "source_name": source_name,
        "defaults": defaults,
        "globals": globals_map,
        "includes": includes,
        "sources": sources,
        "accents": accents,
        "banks": banks,
        "events": events,
        "audio_refs": audio_refs,
        "bank_count": len(banks),
        "event_count": len(events),
        "audio_ref_count": len(audio_refs),
    }


def parse_sounds_file(path: Path | str) -> dict[str, Any]:
    """Parse a `descr_sounds*.txt` or `export_descr_sounds*.txt` file from disk."""
    p = Path(path)
    if not p.is_file():
        return {
            "present": False,
            "source_name": p.name,
            "defaults": [],
            "globals": {},
            "includes": [],
            "sources": [],
            "accents": {},
            "banks": {},
            "events": [],
            "audio_refs": [],
            "bank_count": 0,
            "event_count": 0,
            "audio_ref_count": 0,
        }
    text = p.read_text(encoding="utf-8", errors="replace")
    return parse_sounds_text(text, source_name=p.name)
