"""8-line cumulative tech points, building/resource yields, and invention/doctrine unlocks for M2EX."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

VALID_TECH_LINES: tuple[str, ...] = (
    "melee_short",
    "polearm",
    "ranged",
    "firearm",
    "cavalry",
    "metallurgy",
    "engineering",
    "doctrine",
)


def _sq_literal(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False)


def render_tech_runtime_nut(config: dict[str, Any] | None = None) -> str:
    """Render `script/modules/m2ex_tech.nut` for per-turn cumulative 8-line tech & inventions."""
    cfg = dict(config or {})
    starting_tech = dict(cfg.get("starting_tech") or {})
    building_yields = dict(cfg.get("building_tech_yields") or {})
    resource_bonuses = dict(cfg.get("resource_tech_bonuses") or {})
    inventions = dict(cfg.get("inventions") or {})
    doctrine_buffs = dict(cfg.get("doctrine_unit_buffs") or {})

    return (
        "// Auto-loaded M2EX 8-Line Cumulative Tech & Invention Runtime (script/modules/m2ex_tech.nut)\n"
        "// Accumulates per-turn yields from buildings & map resources with NO era cap.\n\n"
        f"local TECH_LINES = {_sq_literal(list(VALID_TECH_LINES))}\n"
        f"local STARTING_TECH = {_sq_literal(starting_tech)}\n"
        f"local BUILDING_TECH_YIELDS = {_sq_literal(building_yields)}\n"
        f"local RESOURCE_TECH_BONUSES = {_sq_literal(resource_bonuses)}\n"
        f"local INVENTIONS = {_sq_literal(inventions)}\n"
        f"local DOCTRINE_UNIT_BUFFS = {_sq_literal(doctrine_buffs)}\n\n"
        "local function _techRoot() {\n"
        '    if (!("m2ex_state" in getroottable())) {\n'
        "        ::m2ex_state <- {}\n"
        "    }\n"
        '    if (!("tech" in ::m2ex_state)) {\n'
        "        ::m2ex_state.tech <- {\n"
        "            totals = {},\n"
        "            inventions = {},\n"
        "            last_turn = {},\n"
        "        }\n"
        "    }\n"
        "    return ::m2ex_state.tech\n"
        "}\n\n"
        "local function _ensureFactionPool(facName) {\n"
        "    local st = _techRoot()\n"
        "    if (!(facName in st.totals)) {\n"
        "        local pool = {}\n"
        "        foreach (k in TECH_LINES) pool[k] <- 0.0\n"
        "        if (facName in STARTING_TECH) {\n"
        "            foreach (k, v in STARTING_TECH[facName]) {\n"
        "                if (k in pool) pool[k] = v.tofloat()\n"
        "            }\n"
        "        }\n"
        "        st.totals[facName] <- pool\n"
        "    }\n"
        "    if (!(facName in st.inventions)) {\n"
        "        st.inventions[facName] <- {}\n"
        "    }\n"
        "    return st.totals[facName]\n"
        "}\n\n"
        "local function getTechTotals(facName) {\n"
        "    return _ensureFactionPool(facName)\n"
        "}\n\n"
        "local function hasTech(facName, reqTech) {\n"
        "    if (reqTech == null) return true\n"
        "    local pool = _ensureFactionPool(facName)\n"
        "    foreach (k, reqVal in reqTech) {\n"
        "        local cur = (k in pool) ? pool[k].tofloat() : 0.0\n"
        "        if (cur < reqVal.tofloat()) return false\n"
        "    }\n"
        "    return true\n"
        "}\n\n"
        "local function hasInvention(facName, invId) {\n"
        '    if (invId == null || invId == "") return true\n'
        "    _ensureFactionPool(facName)\n"
        "    local invs = _techRoot().inventions[facName]\n"
        "    return (invId in invs) && invs[invId]\n"
        "}\n\n"
        "local function canUnlockTransition(facName, reqTech = null, reqInv = null) {\n"
        "    if (!hasTech(facName, reqTech)) {\n"
        '        return { ok = false, reason = "tech_points_insufficient" }\n'
        "    }\n"
        "    if (!hasInvention(facName, reqInv)) {\n"
        '        return { ok = false, reason = "missing_invention:" + reqInv }\n'
        "    }\n"
        '    return { ok = true, reason = "ok" }\n'
        "}\n\n"
        "local function _factionHasAnyBuilding(fac, reqBuildings) {\n"
        "    if (reqBuildings == null || reqBuildings.len() == 0) return true\n"
        "    local sCount = fac.settlementCount\n"
        "    foreach (bLvl in reqBuildings) {\n"
        "        local found = false\n"
        "        for (local i = 0; i < sCount; i++) {\n"
        "            local sett = fac.settlement(i)\n"
        "            if (sett != null && sett.valid && sett.hasBuildingLevel(bLvl, false)) {\n"
        "                found = true\n"
        "                break\n"
        "            }\n"
        "        }\n"
        "        if (!found) return false\n"
        "    }\n"
        "    return true\n"
        "}\n\n"
        "local function _applyDoctrineBuffs(fac) {\n"
        "    local facName = fac.name\n"
        "    local invs = _techRoot().inventions[facName]\n"
        "    local aCount = fac.armyCount\n"
        "    for (local ai = 0; ai < aCount; ai++) {\n"
        "        local army = fac.army(ai)\n"
        "        if (army == null || !army.valid) continue\n"
        "        local uCount = army.unitCount\n"
        "        for (local ui = 0; ui < uCount; ui++) {\n"
        "            local u = army.unit(ui)\n"
        "            if (u == null || !u.valid || u.type == null) continue\n"
        "            local atkAdd = 0\n"
        "            local armAdd = 0\n"
        "            local chgAdd = 0\n"
        "            foreach (invId, buff in DOCTRINE_UNIT_BUFFS) {\n"
        "                if (!(invId in invs) || !invs[invId]) continue\n"
        '                if ("unit_names" in buff && buff.unit_names.len() > 0) {\n'
        "                    local matched = false\n"
        "                    foreach (un in buff.unit_names) {\n"
        "                        if (un == u.type.name) { matched = true; break }\n"
        "                    }\n"
        "                    if (!matched) continue\n"
        "                }\n"
        '                if ("attack_bonus" in buff) atkAdd += buff.attack_bonus.tointeger()\n'
        '                if ("armour_bonus" in buff) armAdd += buff.armour_bonus.tointeger()\n'
        '                if ("charge_bonus" in buff) chgAdd += buff.charge_bonus.tointeger()\n'
        "            }\n"
        "            if (atkAdd > 0) u.attackInBattle = u.type.attack(0) + atkAdd\n"
        "            if (armAdd > 0) u.armourInBattle = u.type.armour(0) + armAdd\n"
        "            if (chgAdd > 0) u.chargeBonus = u.type.charge(0) + chgAdd\n"
        "        }\n"
        "    }\n"
        "}\n\n"
        "local function stepFactionTurn(fac, turnNum = 0) {\n"
        "    if (fac == null || !fac.valid) return null\n"
        "    local facName = fac.name\n"
        "    local st = _techRoot()\n"
        "    if (turnNum > 0 && (facName in st.last_turn) && st.last_turn[facName] == turnNum) {\n"
        "        return st.totals[facName]\n"
        "    }\n"
        "    st.last_turn[facName] <- turnNum\n"
        "    local pool = _ensureFactionPool(facName)\n"
        "    local sCount = fac.settlementCount\n"
        "    for (local i = 0; i < sCount; i++) {\n"
        "        local sett = fac.settlement(i)\n"
        "        if (sett == null || !sett.valid) continue\n"
        "        foreach (bLvl, yieldMap in BUILDING_TECH_YIELDS) {\n"
        "            if (sett.hasBuildingLevel(bLvl, false)) {\n"
        "                foreach (tKey, amt in yieldMap) {\n"
        "                    if (tKey in pool) pool[tKey] = pool[tKey] + amt.tofloat()\n"
        "                }\n"
        "            }\n"
        "        }\n"
        "        local reg = (\"stratMap\" in getroottable() && ::stratMap != null) ? ::stratMap.region(sett.regionId) : null\n"
        "        if (reg != null && reg.valid) {\n"
        "            foreach (resName, yieldMap in RESOURCE_TECH_BONUSES) {\n"
        "                if (reg.hasHiddenResource(resName)) {\n"
        "                    foreach (tKey, amt in yieldMap) {\n"
        "                        if (tKey in pool) pool[tKey] = pool[tKey] + amt.tofloat()\n"
        "                    }\n"
        "                }\n"
        "            }\n"
        "        }\n"
        "    }\n"
        "    local invs = st.inventions[facName]\n"
        "    foreach (invId, invDef in INVENTIONS) {\n"
        "        if ((invId in invs) && invs[invId]) continue\n"
        '        local reqTech = ("required_tech" in invDef) ? invDef.required_tech : null\n'
        '        local reqBld = ("required_buildings" in invDef) ? invDef.required_buildings : null\n'
        "        if (hasTech(facName, reqTech) && _factionHasAnyBuilding(fac, reqBld)) {\n"
        "            invs[invId] <- true\n"
        '            println("[M2EX-Tech] " + facName + " unlocked invention: " + invId)\n'
        "        }\n"
        "    }\n"
        "    if (DOCTRINE_UNIT_BUFFS.len() > 0) _applyDoctrineBuffs(fac)\n"
        "    return pool\n"
        "}\n\n"
        "::m2ex_tech <- {\n"
        "    TECH_LINES = TECH_LINES,\n"
        "    STARTING_TECH = STARTING_TECH,\n"
        "    BUILDING_TECH_YIELDS = BUILDING_TECH_YIELDS,\n"
        "    RESOURCE_TECH_BONUSES = RESOURCE_TECH_BONUSES,\n"
        "    INVENTIONS = INVENTIONS,\n"
        "    DOCTRINE_UNIT_BUFFS = DOCTRINE_UNIT_BUFFS,\n"
        "    getTechTotals = getTechTotals,\n"
        "    hasTech = hasTech,\n"
        "    hasInvention = hasInvention,\n"
        "    canUnlockTransition = canUnlockTransition,\n"
        "    stepFactionTurn = stepFactionTurn,\n"
        "}\n\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        '    local fac = (e != null && "faction" in e) ? e.faction : null\n'
        '    local turn = (e != null && "turn" in e) ? e.turn : 0\n'
        "    if (fac != null) ::m2ex_tech.stepFactionTurn(fac, turn)\n"
        "})\n\n"
        "return ::m2ex_tech\n"
    )


def emit_tech_squirrel_module(
    out_dir: str | Path,
    config: dict[str, Any] | None = None,
) -> list[str]:
    """Write `script/modules/m2ex_tech.nut` under `out_dir`."""
    mod_dir = Path(out_dir) / "script" / "modules"
    mod_dir.mkdir(parents=True, exist_ok=True)
    p = mod_dir / "m2ex_tech.nut"
    p.write_bytes(render_tech_runtime_nut(config).encode("utf-8"))
    return [str(p)]
