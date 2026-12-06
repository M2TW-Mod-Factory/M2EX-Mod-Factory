"""Transpiler from legacy M2TW `campaign_script.txt` DSL to M2EX Squirrel (`script/modules/*.nut`)."""

from __future__ import annotations

import json
import re
from typing import Any


_RE_DECLARE_COUNTER = re.compile(r"^declare_counter\s+([A-Za-z0-9_]+)\b", re.IGNORECASE)
_RE_SET_COUNTER = re.compile(r"^set_counter\s+([A-Za-z0-9_]+)\s+(-?\d+)\b", re.IGNORECASE)
_RE_INC_COUNTER = re.compile(r"^inc_counter\s+([A-Za-z0-9_]+)\s+(-?\d+)\b", re.IGNORECASE)
_RE_ADD_MONEY = re.compile(r"^add_money\s+([A-Za-z0-9_]+)\s+(-?\d+)\b", re.IGNORECASE)
_RE_COMPARE_COUNTER = re.compile(r"^I_CompareCounter\s+([A-Za-z0-9_]+)\s*(==|!=|>=|<=|=|>|<)\s*(-?\d+)\b", re.IGNORECASE)
_RE_TURN_NUMBER = re.compile(r"^I_TurnNumber\s*(==|!=|>=|<=|=|>|<)\s*(-?\d+)\b", re.IGNORECASE)
_RE_SETTLEMENT_OWNER = re.compile(r"^I_SettlementOwner\s+([A-Za-z0-9_]+)\s*=\s*([A-Za-z0-9_]+)\b", re.IGNORECASE)
_RE_IS_AI = re.compile(r"^I_IsFactionAIControlled\s+([A-Za-z0-9_]+)\b", re.IGNORECASE)
_RE_FACTION_TYPE = re.compile(r"^FactionType\s+([A-Za-z0-9_]+)\b", re.IGNORECASE)
_RE_UNIT = re.compile(r"^unit\s+(.+?)\s+exp\s+(-?\d+)\s+armour\s+(-?\d+)\s+weapon_lvl\s+(-?\d+)\b", re.IGNORECASE)
_RE_XY = re.compile(r"\bx\s+(-?\d+)\s*,\s*y\s+(-?\d+)\b", re.IGNORECASE)
_RE_CHAR_NAME = re.compile(r"^character\s+([^,]+)", re.IGNORECASE)
_RE_FACTION_LINE = re.compile(r"^faction\s+([A-Za-z0-9_]+)", re.IGNORECASE)


def render_empty_campaign_script_stub() -> str:
    """Return a minimal `campaign_script.txt` stub that disables all legacy M2TW script monitors."""
    return "script\nend_script\n"


def _sq_op(op: str) -> str:
    return "==" if op == "=" else op


def _transpile_condition(expr: str) -> tuple[str, bool]:
    """Translate a single M2TW `if`/`and` condition into Squirrel; returns (sq_expr, supported)."""
    s = expr.strip()
    neg = False
    if s.lower().startswith("not "):
        neg = True
        s = s[4:].strip()

    out = ""
    ok = True
    if m := _RE_COMPARE_COUNTER.match(s):
        name, op, val = m.group(1), _sq_op(m.group(2)), m.group(3)
        out = f'_getCounter({json.dumps(name)}) {op} {val}'
    elif m := _RE_TURN_NUMBER.match(s):
        op, val = _sq_op(m.group(1)), m.group(2)
        out = f"(camp != null && camp.turnNumber {op} {val})"
    elif m := _RE_SETTLEMENT_OWNER.match(s):
        sett, fac = m.group(1), m.group(2)
        out = f'_isSettlementOwner(camp, {json.dumps(sett)}, {json.dumps(fac)})'
    elif m := _RE_IS_AI.match(s):
        fac = m.group(1)
        out = f'_isFactionAI(camp, {json.dumps(fac)})'
    elif m := _RE_FACTION_TYPE.match(s):
        fac = m.group(1)
        out = f'(("faction" in e) && e.faction != null && e.faction.name == {json.dumps(fac)})'
    else:
        ok = False
        out = f"false /* TODO(manual): {s} */"

    if neg and ok:
        out = f"!({out})"
    return out, ok


def _emit_spawn_army(lines: list[str], indent: str) -> list[str]:
    """Convert a `spawn_army ... end` block into `fac.spawnArmy` + `army.createUnit`."""
    faction = "slave"
    gen_name = "Captain"
    x, y = 0, 0
    units: list[tuple[str, int, int, int]] = []

    for ln in lines:
        if m := _RE_FACTION_LINE.match(ln):
            faction = m.group(1)
        elif ln.lower().startswith("character "):
            if mc := _RE_CHAR_NAME.match(ln):
                gen_name = mc.group(1).strip()
            if mxy := _RE_XY.search(ln):
                x, y = int(mxy.group(1)), int(mxy.group(2))
        elif mu := _RE_UNIT.match(ln):
            units.append((mu.group(1).strip(), int(mu.group(2)), int(mu.group(3)), int(mu.group(4))))

    out: list[str] = [
        f"{indent}if (camp != null) {{",
        f"{indent}    local _fac = camp.factionByName({json.dumps(faction)})",
        f"{indent}    if (_fac != null && _fac.valid) {{",
    ]
    if units:
        lead_type, lead_exp, lead_arm, lead_wpn = units[0]
        out.extend([
            f"{indent}        local _leadIdx = ::units.indexOf({json.dumps(lead_type)})",
            f"{indent}        if (_leadIdx < 0) _leadIdx = 0",
            f'{indent}        local _army = _fac.spawnArmy({json.dumps(gen_name)}, "", 7, "", "", {x}, {y}, 30, false, 0, _leadIdx, {lead_exp}, {lead_wpn}, {lead_arm}, -1)',
            f"{indent}        if (_army != null) {{",
        ])
        for u_type, u_exp, u_arm, u_wpn in units[1:]:
            out.append(f"{indent}            _army.createUnit({json.dumps(u_type)}, {u_exp}, {u_arm}, {u_wpn}, -1)")
        out.append(f"{indent}        }}")
    out.extend([
        f"{indent}    }}",
        f"{indent}}}",
    ])
    return out


def transpile_campaign_script(text: str, *, module_name: str = "migrated_campaign") -> dict[str, Any]:
    """Transpile legacy M2TW `campaign_script.txt` text into M2EX Squirrel `.nut` source + audit report."""
    counters: list[str] = []
    seen_counters: set[str] = set()
    monitors: list[dict[str, Any]] = []
    todo_lines: list[str] = []

    raw_lines = text.splitlines()
    i = 0
    while i < len(raw_lines):
        code = raw_lines[i].split(";", 1)[0].strip()
        i += 1
        if not code or code.lower() in ("script", "end_script"):
            continue
        if m := _RE_DECLARE_COUNTER.match(code):
            cname = m.group(1)
            if cname not in seen_counters:
                seen_counters.add(cname)
                counters.append(cname)
            continue
        if code.lower().startswith("monitor_event "):
            rest = code[len("monitor_event "):].strip()
            parts = rest.split(None, 1)
            ev_name = parts[0]
            cond_inline = parts[1].strip() if len(parts) > 1 else ""
            body: list[str] = []
            depth = 1
            while i < len(raw_lines) and depth > 0:
                inner = raw_lines[i].split(";", 1)[0].strip()
                i += 1
                if not inner:
                    continue
                low = inner.lower()
                if low.startswith("monitor_event ") or low.startswith("monitor_conditions "):
                    depth += 1
                elif low == "end_monitor":
                    depth -= 1
                    if depth == 0:
                        break
                body.append(inner)
            monitors.append({"event": ev_name, "inline_cond": cond_inline, "body": body})

    nut: list[str] = [
        f"// Transpiled from legacy M2TW campaign_script.txt ({module_name}) by M2EX-Mod-Factory",
        "local counters = {",
    ]
    for c in counters:
        nut.append(f"    [{json.dumps(c)}] = 0,")
    nut.extend([
        "}",
        "local terminated = {}",
        "",
        "local function _getCounter(name) {",
        "    return (name in counters) ? counters[name] : 0",
        "}",
        "",
        "local function _setCounter(name, val) {",
        "    counters[name] <- val",
        "}",
        "",
        "local function _incCounter(name, delta) {",
        "    counters[name] <- _getCounter(name) + delta",
        "}",
        "",
        "local function _isSettlementOwner(camp, settName, facName) {",
        "    if (camp == null) return false",
        "    local n = camp.settlementCount",
        "    for (local i = 0; i < n; i++) {",
        "        local s = camp.settlement(i)",
        "        if (s != null && s.valid && s.name == settName) {",
        "            return s.owner != null && s.owner.name == facName",
        "        }",
        "    }",
        "    return false",
        "}",
        "",
        "local function _isFactionAI(camp, facName) {",
        "    if (camp == null) return false",
        "    local f = camp.factionByName(facName)",
        "    return f != null && f.valid && f.isPlayerControlled == 0",
        "}",
        "",
    ])

    for m_idx, mon in enumerate(monitors):
        ev = mon["event"]
        nut.append(f'::events.on({json.dumps(ev)}, function(e) {{')
        nut.append(f"    if ({m_idx} in terminated) return")
        nut.append("    local camp = ::game.campaign()")
        indent_lvl = 1

        if mon["inline_cond"]:
            cond_s, ok = _transpile_condition(mon["inline_cond"])
            if not ok:
                todo_lines.append(mon["inline_cond"])
            nut.append(f"    if (!({cond_s})) return")

        body = mon["body"]
        j = 0
        while j < len(body):
            ln = body[j]
            j += 1
            low = ln.lower()
            ind = "    " * indent_lvl

            if low == "terminate_monitor":
                nut.append(f"{ind}terminated[{m_idx}] <- true")
                nut.append(f"{ind}return")
            elif low.startswith("if "):
                cond_expr = ln[3:].strip()
                sq_c, ok = _transpile_condition(cond_expr)
                if not ok:
                    todo_lines.append(ln)
                nut.append(f"{ind}if ({sq_c}) {{")
                indent_lvl += 1
            elif low == "end_if":
                if indent_lvl > 1:
                    indent_lvl -= 1
                nut.append(("    " * indent_lvl) + "}")
            elif m := _RE_SET_COUNTER.match(ln):
                nut.append(f"{ind}_setCounter({json.dumps(m.group(1))}, {m.group(2)})")
            elif m := _RE_INC_COUNTER.match(ln):
                nut.append(f"{ind}_incCounter({json.dumps(m.group(1))}, {m.group(2)})")
            elif m := _RE_ADD_MONEY.match(ln):
                nut.append(f"{ind}if (camp != null) {{")
                nut.append(f"{ind}    local _mf = camp.factionByName({json.dumps(m.group(1))})")
                nut.append(f"{ind}    if (_mf != null && _mf.valid) _mf.money += {m.group(2)}")
                nut.append(f"{ind}}}")
            elif low == "spawn_army":
                spawn_lines: list[str] = []
                while j < len(body) and body[j].lower() != "end":
                    spawn_lines.append(body[j])
                    j += 1
                if j < len(body) and body[j].lower() == "end":
                    j += 1
                nut.extend(_emit_spawn_army(spawn_lines, ind))
            else:
                todo_lines.append(ln)
                nut.append(f"{ind}// TODO(manual): {ln}")

        while indent_lvl > 1:
            indent_lvl -= 1
            nut.append(("    " * indent_lvl) + "}")
        nut.append("})")
        nut.append("")

    nut.append(f"return {{ counters = counters, terminated = terminated }}")
    return {
        "nut_text": "\n".join(nut) + "\n",
        "counters": counters,
        "monitors_count": len(monitors),
        "todo_count": len(todo_lines),
        "todo_lines": todo_lines,
    }
