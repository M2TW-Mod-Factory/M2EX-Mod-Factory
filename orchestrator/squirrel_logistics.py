"""Reusable M2EX Squirrel Supply & Refit module generators (`script/lib/m2ex_logistics_runtime.nut` + `script/modules/m2ex_logistics_turn.nut`)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from orchestrator.squirrel_modules import _sq_literal


def render_logistics_runtime_nut(config: dict[str, Any] | None = None) -> str:
    """Render `script/lib/m2ex_logistics_runtime.nut` wired to live M2EX Faction/Settlement/Army/Unit APIs."""
    cfg = config or {}
    base_cap = float(cfg.get("base_cap", 200.0))
    per_level_cap = float(cfg.get("per_level_cap", 80.0))
    castle_bonus = float(cfg.get("castle_bonus", 100.0))
    base_prod = float(cfg.get("base_supply_per_turn", 35.0))
    per_level_prod = float(cfg.get("supply_per_level", 15.0))
    supply_per_soldier = float(cfg.get("supply_per_soldier", 0.5))
    auto_replenish = bool(cfg.get("auto_replenish", True))
    auto_refit_chains = dict(cfg.get("refit_chains") or {})
    default_refit_cost = dict(cfg.get("default_refit_cost") or {"supply": 40.0})

    return (
        "// Reusable M2EX Supply & Refit Runtime Module (script/lib/m2ex_logistics_runtime.nut)\n"
        "// Pure module export (no root-table pollution). Verified against M2EX Squirrel API.\n\n"
        f"local BASE_CAP = {base_cap}\n"
        f"local PER_LEVEL_CAP = {per_level_cap}\n"
        f"local CASTLE_BONUS = {castle_bonus}\n"
        f"local BASE_SUPPLY_PROD = {base_prod}\n"
        f"local PER_LEVEL_SUPPLY_PROD = {per_level_prod}\n"
        f"local SUPPLY_PER_SOLDIER = {supply_per_soldier}\n"
        f"local AUTO_REPLENISH = {'true' if auto_replenish else 'false'}\n"
        f"local REFIT_CHAINS = {_sq_literal(auto_refit_chains)}\n"
        f"local DEFAULT_REFIT_COST = {_sq_literal(default_refit_cost)}\n\n"
        "local state = {\n"
        "    settlements = {},\n"
        "    royal = {},\n"
        "}\n\n"
        "local function _ensureStock(tbl, key) {\n"
        "    if (!(key in tbl)) {\n"
        '        tbl[key] <- { supply = 0.0, armor = 0.0, melee = 0.0, firearm = 0.0, mount = 0.0 }\n'
        "    }\n"
        "    return tbl[key]\n"
        "}\n\n"
        "local function _stockGet(stock, good) {\n"
        "    return (good in stock) ? stock[good].tofloat() : 0.0\n"
        "}\n\n"
        "local function _stockAdd(stock, good, delta) {\n"
        "    local cur = _stockGet(stock, good)\n"
        "    local nxt = cur + delta.tofloat()\n"
        "    if (nxt < 0.0) nxt = 0.0\n"
        "    stock[good] <- nxt\n"
        "    return nxt\n"
        "}\n\n"
        "local function getSettlementCap(settlement) {\n"
        "    if (settlement == null || !settlement.valid) return BASE_CAP\n"
        "    local lvl = settlement.level\n"
        "    local cBonus = settlement.isCastle ? CASTLE_BONUS : 0.0\n"
        "    return BASE_CAP + (lvl * PER_LEVEL_CAP) + cBonus\n"
        "}\n\n"
        "local function getSettlementStock(settlementName) {\n"
        "    return _ensureStock(state.settlements, settlementName)\n"
        "}\n\n"
        "local function getFactionRoyalStock(factionName) {\n"
        "    return _ensureStock(state.royal, factionName)\n"
        "}\n\n"
        "local function addSettlementStock(settlementName, good, amount, cap = null, factionName = null) {\n"
        "    local st = _ensureStock(state.settlements, settlementName)\n"
        "    local cur = _stockGet(st, good)\n"
        "    local target = cur + amount.tofloat()\n"
        "    if (cap != null && target > cap) {\n"
        "        local overflow = target - cap\n"
        "        st[good] <- cap.tofloat()\n"
        "        if (factionName != null) {\n"
        "            _stockAdd(_ensureStock(state.royal, factionName), good, overflow)\n"
        "        }\n"
        "        return cap.tofloat()\n"
        "    }\n"
        "    if (target < 0.0) target = 0.0\n"
        "    st[good] <- target\n"
        "    return target\n"
        "}\n\n"
        "local function replenishSettlementGarrison(settlement) {\n"
        "    if (settlement == null || !settlement.valid) return 0\n"
        "    local army = settlement.army\n"
        "    if (army == null || !army.valid) return 0\n"
        "    local st = _ensureStock(state.settlements, settlement.name)\n"
        "    local avail = _stockGet(st, \"supply\")\n"
        "    if (avail < SUPPLY_PER_SOLDIER) return 0\n\n"
        "    local totalRestored = 0\n"
        "    local uCount = army.unitCount\n"
        "    for (local i = 0; i < uCount; i++) {\n"
        "        local u = army.unit(i)\n"
        "        if (u == null || !u.valid) continue\n"
        "        local cur = u.soldiers\n"
        "        local maxS = u.soldiersMax\n"
        "        if (cur <= 0 || cur >= maxS) continue\n"
        "        local needed = maxS - cur\n"
        "        local afford = (avail / SUPPLY_PER_SOLDIER).tointeger()\n"
        "        if (afford <= 0) break\n"
        "        local addMen = (needed < afford) ? needed : afford\n"
        "        if (addMen > 0) {\n"
        "            u.soldiers = cur + addMen\n"
        "            avail -= addMen * SUPPLY_PER_SOLDIER\n"
        "            totalRestored += addMen\n"
        "        }\n"
        "    }\n"
        "    st[\"supply\"] <- avail\n"
        "    return totalRestored\n"
        "}\n\n"
        "local function attemptUnitRefit(unit, targetEduName, goodsCost = null, dropExp = true) {\n"
        "    if (unit == null || !unit.valid) {\n"
        '        return { ok = false, code = "E200_INVALID_UNIT" }\n'
        "    }\n"
        "    if (unit.isGeneralUnit) {\n"
        '        return { ok = false, code = "E205_GENERAL_FROZEN" }\n'
        "    }\n"
        "    local army = unit.army\n"
        "    if (army == null || !army.valid || army.settlement == null) {\n"
        '        return { ok = false, code = "E201_NOT_IN_SETTLEMENT" }\n'
        "    }\n"
        "    local targetType = ::units.get(targetEduName)\n"
        "    if (targetType == null) {\n"
        '        return { ok = false, code = "E204_UNKNOWN_TARGET_EDU" }\n'
        "    }\n"
        "    local sett = army.settlement\n"
        "    local st = _ensureStock(state.settlements, sett.name)\n"
        "    local costMap = (goodsCost != null) ? goodsCost : DEFAULT_REFIT_COST\n"
        "    foreach (g, amt in costMap) {\n"
        "        if (_stockGet(st, g) < amt.tofloat()) {\n"
        '            return { ok = false, code = "E207_INSUFFICIENT_GOODS" }\n'
        "        }\n"
        "    }\n"
        "    foreach (g, amt in costMap) {\n"
        "        _stockAdd(st, g, -amt.tofloat())\n"
        "    }\n\n"
        "    local oldMax = (unit.soldiersMax > 1) ? unit.soldiersMax : 1\n"
        "    local ratio = unit.soldiers.tofloat() / oldMax.tofloat()\n"
        "    local oldExp = unit.experience\n"
        "    unit.type = targetType\n"
        "    local newMax = (unit.soldiersMax > 1) ? unit.soldiersMax : 1\n"
        "    local newSoldiers = (newMax * ratio + 0.5).tointeger()\n"
        "    if (newSoldiers < 1) newSoldiers = 1\n"
        "    if (newSoldiers > newMax) newSoldiers = newMax\n"
        "    unit.soldiers = newSoldiers\n"
        "    if (dropExp && oldExp > 0) {\n"
        "        unit.experience = oldExp - 1\n"
        "    }\n"
        '    return { ok = true, code = "E000_OK", unit = unit }\n'
        "}\n\n"
        "local function stepFactionTurn(faction) {\n"
        "    if (faction == null || !faction.valid) return { settlements = 0, restored = 0 }\n"
        "    local fName = faction.name\n"
        "    local sCount = faction.settlementCount\n"
        "    local totalRestored = 0\n"
        "    for (local i = 0; i < sCount; i++) {\n"
        "        local sett = faction.settlement(i)\n"
        "        if (sett == null || !sett.valid) continue\n"
        "        local cap = getSettlementCap(sett)\n"
        "        local prod = BASE_SUPPLY_PROD + (sett.level * PER_LEVEL_SUPPLY_PROD)\n"
        '        addSettlementStock(sett.name, "supply", prod, cap, fName)\n'
        "        if (AUTO_REPLENISH) {\n"
        "            totalRestored += replenishSettlementGarrison(sett)\n"
        "        }\n"
        "    }\n"
        "    return { settlements = sCount, restored = totalRestored }\n"
        "}\n\n"
        "return {\n"
        "    REFIT_CHAINS = REFIT_CHAINS,\n"
        "    getSettlementCap = getSettlementCap,\n"
        "    getSettlementStock = getSettlementStock,\n"
        "    getFactionRoyalStock = getFactionRoyalStock,\n"
        "    addSettlementStock = addSettlementStock,\n"
        "    replenishSettlementGarrison = replenishSettlementGarrison,\n"
        "    attemptUnitRefit = attemptUnitRefit,\n"
        "    stepFactionTurn = stepFactionTurn,\n"
        "}\n"
    )


def render_logistics_turn_module_nut() -> str:
    """Render `script/modules/m2ex_logistics_turn.nut` auto-loaded on campaign start."""
    return (
        "// Auto-loaded M2EX Supply & Refit Turn Hook (script/modules/m2ex_logistics_turn.nut)\n"
        'local logi = require("lib/m2ex_logistics_runtime")\n\n'
        '::events.on("FactionTurnStart", function(e) {\n'
        '    local fac = ("faction" in e) ? e.faction : null\n'
        "    if (fac == null || !fac.valid) return\n"
        "    logi.stepFactionTurn(fac)\n"
        "})\n\n"
        "return logi\n"
    )


def emit_logistics_squirrel_modules(
    out_dir: str | Path,
    config: dict[str, Any] | None = None,
) -> list[str]:
    """Write `script/lib/m2ex_logistics_runtime.nut` and `script/modules/m2ex_logistics_turn.nut`."""
    out_path = Path(out_dir)
    lib_dir = out_path / "script" / "lib"
    mod_dir = out_path / "script" / "modules"
    lib_dir.mkdir(parents=True, exist_ok=True)
    mod_dir.mkdir(parents=True, exist_ok=True)

    lib_path = lib_dir / "m2ex_logistics_runtime.nut"
    mod_path = mod_dir / "m2ex_logistics_turn.nut"
    lib_path.write_bytes(render_logistics_runtime_nut(config).encode("utf-8"))
    mod_path.write_bytes(render_logistics_turn_module_nut().encode("utf-8"))
    return [str(lib_path), str(mod_path)]
