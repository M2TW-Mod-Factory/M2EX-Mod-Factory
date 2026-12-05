"""Parser, balance validator, and lossless {{param}} template compiler for M2TW scripts."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

_BLOCK_PAIRS: dict[str, str] = {
    "monitor_event": "end_monitor",
    "monitor_conditions": "end_monitor",
    "if": "end_if",
    "while": "end_while",
    "add_events": "end_add_events",
    "spawn_army": "end",
}

_CLOSE_TO_OPEN: dict[str, tuple[str, ...]] = {
    "end_monitor": ("monitor_event", "monitor_conditions"),
    "end_if": ("if",),
    "end_while": ("while",),
    "end_add_events": ("add_events",),
    "end": ("spawn_army",),
}

_PARAM_RE = re.compile(r"\{\{([a-zA-Z0-9_]+)\}\}")
_NUM_RE = re.compile(r"^-?\d+(?:\.\d+)?$")

# Command-specific regexes operating on code_part (before any ';' comment).
_RE_FACTION_CMD = re.compile(
    r"^(\s*(?:faction|freeze_faction_ai|unfreeze_faction_ai)\s+)([A-Za-z0-9_]+)\b",
    re.IGNORECASE,
)
_RE_REGION_CMD = re.compile(
    r"^(\s*region\s+)([A-Za-z0-9_]+)\b",
    re.IGNORECASE,
)
_RE_SETTLEMENT_CMD = re.compile(
    r"^(\s*(?:e_select_settlement|settlement_flash_start|settlement_flash_stop)\s+)([A-Za-z0-9_]+)\b",
    re.IGNORECASE,
)
_RE_UNIT_CMD = re.compile(
    r"^(\s*unit\s+)(.+?)(\s+exp\s+(-?\d+)\s+armour\s+(-?\d+)\s+weapon_lvl\s+(-?\d+))\s*$",
    re.IGNORECASE,
)
_RE_SET_COUNTER = re.compile(
    r"^(\s*(?:set_counter|inc_counter)\s+[A-Za-z0-9_]+\s+)(-?\d+(?:\.\d+)?)\b",
    re.IGNORECASE,
)
_RE_WAIT_CMD = re.compile(
    r"^(\s*(?:wait|campaign_wait|zoom_strat_camera)\s+)(-?\d+(?:\.\d+)?)\b",
    re.IGNORECASE,
)
_RE_CAMERA_XY = re.compile(
    r"^(\s*(?:snap_strat_camera|move_strat_camera)\s+)(-?\d+(?:\.\d+)?)(\s*,\s*)(-?\d+(?:\.\d+)?)\b",
    re.IGNORECASE,
)
_RE_DATE_CMD = re.compile(
    r"^(\s*date\s+)(-?\d+)(?:(\s+)(-?\d+))?\b",
    re.IGNORECASE,
)
_RE_COMPARE_NUM = re.compile(
    r"(\b(?:I_CompareCounter|I_EventCounter|I_TurnNumber|EventCounter)\b(?:\s+[A-Za-z0-9_]+)?\s*(?:==|!=|>=|<=|=|>|<)\s*)(-?\d+(?:\.\d+)?)\b",
    re.IGNORECASE,
)
_RE_CHAR_NUMS = re.compile(
    r"\b(age|x|y)\s+(-?\d+)\b",
    re.IGNORECASE,
)
_RE_CHAR_NEAR_TILE = re.compile(
    r"^(\s*(?:if\s+|and\s+)?I_CharacterTypeNearTile\s+)([A-Za-z0-9_]+)(\s+[A-Za-z0-9_]+\s*,\s*)(-?\d+)(\s+)(-?\d+)(\s*,\s*)(-?\d+)\b",
    re.IGNORECASE,
)
_RE_SETTLEMENT_OWNER = re.compile(
    r"(\bI_SettlementOwner\s+)([A-Za-z0-9_]+)(\s*=\s*)([A-Za-z0-9_]+)\b",
    re.IGNORECASE,
)
_RE_HISTORIC_EVENT = re.compile(
    r"^(\s*historic_event\s+)([A-Za-z0-9_]+)\b",
    re.IGNORECASE,
)
_RE_MOVIE_CMD = re.compile(
    r"^(\s*movie\s+)(\S+)",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class _Span:
    start: int
    end: int
    prefix: str
    kind: str
    value: str


def _split_line_ending(raw_line: str) -> tuple[str, str]:
    if raw_line.endswith("\r\n"):
        return raw_line[:-2], "\r\n"
    if raw_line.endswith("\n") or raw_line.endswith("\r"):
        return raw_line[:-1], raw_line[-1]
    return raw_line, ""


def _split_code_and_comment(line: str) -> tuple[str, str]:
    """Split a line into ``(code_part, comment_part)`` respecting double quotes."""
    in_quotes = False
    for idx, ch in enumerate(line):
        if ch == '"':
            in_quotes = not in_quotes
        elif ch == ";" and not in_quotes:
            return line[:idx], line[idx:]
    return line, ""


def validate_m2tw_script_balance(text: str) -> dict[str, Any]:
    """Validate structural block balance (`monitor_event`/`end_monitor`, `if`/`end_if`, etc.)."""
    stack: list[tuple[str, int]] = []
    errors: list[str] = []
    warnings: list[str] = []
    counts: dict[str, int] = {
        "script": 0,
        "end_script": 0,
        "monitor_open": 0,
        "end_monitor": 0,
        "if": 0,
        "end_if": 0,
        "while": 0,
        "end_while": 0,
        "add_events": 0,
        "end_add_events": 0,
        "spawn_army": 0,
        "end": 0,
    }

    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        code, _comment = _split_code_and_comment(raw_line)
        stripped = code.strip()
        if not stripped:
            continue
        tok = stripped.split(None, 1)[0].lower()

        if tok == "script":
            counts["script"] += 1
        elif tok == "end_script":
            counts["end_script"] += 1
        elif tok in _BLOCK_PAIRS:
            if tok in ("monitor_event", "monitor_conditions"):
                counts["monitor_open"] += 1
            else:
                counts[tok] += 1
            stack.append((tok, lineno))
        elif tok in _CLOSE_TO_OPEN:
            counts[tok] += 1
            expected_opens = _CLOSE_TO_OPEN[tok]
            if not stack:
                errors.append(f"Line {lineno}: unexpected '{tok}' with no matching open block")
            elif stack[-1][0] not in expected_opens:
                open_tok, open_line = stack.pop()
                errors.append(
                    f"Line {lineno}: '{tok}' closes '{open_tok}' opened at line {open_line}"
                )
            else:
                stack.pop()

    for open_tok, open_line in stack:
        errors.append(f"Line {open_line}: unclosed '{open_tok}' (missing '{_BLOCK_PAIRS[open_tok]}')")

    if counts["script"] != counts["end_script"]:
        warnings.append(
            f"script/end_script count mismatch: script={counts['script']}, end_script={counts['end_script']}"
        )

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "counts": counts,
    }


def _collect_line_spans(code: str) -> list[_Span]:
    """Identify non-overlapping parameterizable literal spans in a code line."""
    spans: list[_Span] = []

    def _add(start: int, end: int, prefix: str, kind: str) -> None:
        if start >= end:
            return
        for s in spans:
            if not (end <= s.start or start >= s.end):
                return
        spans.append(_Span(start=start, end=end, prefix=prefix, kind=kind, value=code[start:end]))

    m = _RE_FACTION_CMD.match(code)
    if m:
        _add(m.start(2), m.end(2), "faction", "faction")

    m = _RE_REGION_CMD.match(code)
    if m:
        _add(m.start(2), m.end(2), "settlement", "settlement")

    m = _RE_SETTLEMENT_CMD.match(code)
    if m:
        _add(m.start(2), m.end(2), "settlement", "settlement")

    m = _RE_UNIT_CMD.match(code)
    if m:
        unit_name = m.group(2).strip()
        if unit_name:
            u_start = m.start(2)
            u_end = u_start + len(m.group(2).rstrip())
            _add(u_start, u_end, "unit", "unit")
        _add(m.start(4), m.end(4), "unit_exp", "number")
        _add(m.start(5), m.end(5), "unit_armour", "number")
        _add(m.start(6), m.end(6), "unit_weapon", "number")

    m = _RE_SET_COUNTER.match(code)
    if m:
        _add(m.start(2), m.end(2), "counter_val", "number")

    m = _RE_WAIT_CMD.match(code)
    if m:
        _add(m.start(2), m.end(2), "wait", "number")

    m = _RE_CAMERA_XY.match(code)
    if m:
        _add(m.start(2), m.end(2), "coord_x", "number")
        _add(m.start(4), m.end(4), "coord_y", "number")

    m = _RE_DATE_CMD.match(code)
    if m:
        _add(m.start(2), m.end(2), "date", "number")
        if m.group(4) is not None:
            _add(m.start(4), m.end(4), "date", "number")

    m = _RE_CHAR_NEAR_TILE.match(code)
    if m:
        _add(m.start(2), m.end(2), "faction", "faction")
        _add(m.start(4), m.end(4), "radius", "number")
        _add(m.start(6), m.end(6), "coord_x", "number")
        _add(m.start(8), m.end(8), "coord_y", "number")

    for cm in _RE_SETTLEMENT_OWNER.finditer(code):
        _add(cm.start(2), cm.end(2), "settlement", "settlement")
        _add(cm.start(4), cm.end(4), "faction", "faction")

    for cm in _RE_COMPARE_NUM.finditer(code):
        _add(cm.start(2), cm.end(2), "threshold", "number")

    for cm in _RE_CHAR_NUMS.finditer(code):
        tag = cm.group(1).lower()
        p_prefix = "coord_x" if tag == "x" else ("coord_y" if tag == "y" else "age")
        _add(cm.start(2), cm.end(2), p_prefix, "number")

    m = _RE_HISTORIC_EVENT.match(code)
    if m:
        _add(m.start(2), m.end(2), "event", "event")

    m = _RE_MOVIE_CMD.match(code)
    if m:
        _add(m.start(2), m.end(2), "movie", "movie")

    spans.sort(key=lambda s: s.start)
    return spans


def extract_script_template(text: str) -> tuple[str, dict[str, str], dict[str, dict[str, Any]]]:
    """Extract a lossless ``{{param}}`` template, ``params`` dict, and ``param_meta`` from M2TW script text."""
    counters: dict[str, int] = {}
    params: dict[str, str] = {}
    param_meta: dict[str, dict[str, Any]] = {}
    out_lines: list[str] = []

    for lineno, raw_line in enumerate(text.splitlines(keepends=True), start=1):
        body, eol = _split_line_ending(raw_line)
        code, comment = _split_code_and_comment(body)
        if not code.strip():
            out_lines.append(raw_line)
            continue

        spans = _collect_line_spans(code)
        if not spans:
            out_lines.append(raw_line)
            continue

        cmd = code.strip().split(None, 1)[0].lower()
        assigned: list[tuple[int, int, str]] = []
        for sp in spans:
            idx = counters.get(sp.prefix, 0) + 1
            counters[sp.prefix] = idx
            pname = f"{sp.prefix}_{idx}"
            params[pname] = sp.value
            param_meta[pname] = {
                "kind": sp.kind,
                "line": lineno,
                "command": cmd,
                "original": sp.value,
            }
            assigned.append((sp.start, sp.end, pname))

        # Apply right-to-left so earlier offsets stay exact.
        new_code = code
        for start, end, pname in reversed(assigned):
            new_code = f"{new_code[:start]}{{{{{pname}}}}}{new_code[end:]}"

        out_lines.append(f"{new_code}{comment}{eol}")

    return "".join(out_lines), params, param_meta


def compile_m2tw_script(template: str, params: dict[str, Any]) -> str:
    """Render a parameterized M2TW script ``template`` with ``params``."""

    def _replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in params:
            raise KeyError(f"Missing required script parameter: {key!r}")
        return str(params[key])

    return _PARAM_RE.sub(_replace, template)


def parse_m2tw_script(text: str, *, parameterize: bool = True) -> dict[str, Any]:
    """Parse an M2TW script into structural blocks, literals, balance report, and lossless template."""
    counters: list[str] = []
    comments: list[dict[str, Any]] = []
    monitors: list[dict[str, Any]] = []
    monitor_stack: list[dict[str, Any]] = []

    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        code, comment = _split_code_and_comment(raw_line)
        if comment:
            comments.append(
                {
                    "line": lineno,
                    "text": comment,
                    "inline": bool(code.strip()),
                }
            )
        stripped = code.strip()
        if not stripped:
            continue

        parts = stripped.split(None, 2)
        tok = parts[0].lower()

        if tok == "declare_counter" and len(parts) >= 2:
            counters.append(parts[1])
        elif tok in ("monitor_event", "monitor_conditions"):
            event = parts[1] if tok == "monitor_event" and len(parts) >= 2 else ""
            condition = parts[2] if tok == "monitor_event" and len(parts) >= 3 else (
                stripped[len(parts[0]) :].strip() if tok == "monitor_conditions" else ""
            )
            monitor_stack.append(
                {
                    "kind": tok,
                    "event": event,
                    "condition": condition,
                    "start_line": lineno,
                    "end_line": lineno,
                    "body_line_count": 0,
                    "if_count": 0,
                    "while_count": 0,
                }
            )
        elif tok == "end_monitor":
            if monitor_stack:
                blk = monitor_stack.pop()
                blk["end_line"] = lineno
                blk["body_line_count"] = max(0, lineno - blk["start_line"] - 1)
                monitors.append(blk)
        elif monitor_stack:
            if tok == "if":
                monitor_stack[-1]["if_count"] += 1
            elif tok == "while":
                monitor_stack[-1]["while_count"] += 1

    balance = validate_m2tw_script_balance(text)
    if parameterize:
        template, params, param_meta = extract_script_template(text)
    else:
        template, params, param_meta = text, {}, {}

    literals: dict[str, list[str]] = {
        "numbers": [],
        "factions": [],
        "settlements": [],
        "units": [],
    }
    for pname, meta in param_meta.items():
        val = params[pname]
        kind = meta["kind"]
        if kind == "number":
            literals["numbers"].append(val)
        elif kind == "faction" and val not in literals["factions"]:
            literals["factions"].append(val)
        elif kind == "settlement" and val not in literals["settlements"]:
            literals["settlements"].append(val)
        elif kind == "unit" and val not in literals["units"]:
            literals["units"].append(val)

    return {
        "counters": counters,
        "monitors": monitors,
        "comments": comments,
        "literals": literals,
        "balance": balance,
        "template": template,
        "params": params,
        "param_meta": param_meta,
    }


def parse_m2tw_script_file(path: str | Path, *, parameterize: bool = True) -> dict[str, Any]:
    """Read and parse an M2TW script file from disk."""
    raw = Path(path).read_bytes()
    text = raw.decode("utf-8", errors="replace")
    return parse_m2tw_script(text, parameterize=parameterize)
