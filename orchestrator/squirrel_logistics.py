"""Reusable M2EX Squirrel HOI Logistics, Religion, Ethnicity AOR, Vassal & Refit module generators."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from orchestrator.squirrel_modules import _sq_literal


def render_logistics_runtime_nut(config: dict[str, Any] | None = None) -> str:
    """Render `script/lib/m2ex_logistics_runtime.nut` aligned to M2EX Squirrel APIs & `::persistent`."""
    cfg = config or {}
    base_cap = float(cfg.get("base_cap", 200.0))
    per_level_cap = float(cfg.get("per_level_cap", 80.0))
    castle_bonus = float(cfg.get("castle_bonus", 100.0))
    base_prod = float(cfg.get("base_supply_per_turn", 35.0))
    per_level_prod = float(cfg.get("supply_per_level", 15.0))
    supply_per_soldier = float(cfg.get("supply_per_soldier", 0.5))
    auto_replenish = bool(cfg.get("auto_replenish", True))

    # HOI processing & gating tables
    auto_refit_chains = dict(cfg.get("refit_chains") or {})
    default_refit_cost = dict(cfg.get("default_refit_cost") or {"supply": 40.0})
    initial_stock = dict(cfg.get("initial_stock") or {"supply": 0.0, "armor": 0.0, "melee": 0.0, "firearm": 0.0, "mount": 0.0})
    equip_gated_units = dict(cfg.get("equip_gated_units") or {})

    # Ethnicity AOR & assimilation tables
    settlement_ethnicity = dict(cfg.get("settlement_ethnicity") or {})
    faction_ethnicity = dict(cfg.get("faction_ethnicity") or {})
    aor_units = dict(cfg.get("aor_units") or {})
    aor_to_standard = dict(cfg.get("aor_to_standard_map") or {})
    unit_max_armour = {str(k): max(0, int(v)) for k, v in (cfg.get("unit_max_armour") or {}).items()}
    total_aor_cap = float(cfg.get("total_aor_cap", 3.0))
    min_eth_threshold = float(cfg.get("min_eth_threshold", 0.15))
    absorb_threshold = float(cfg.get("absorb_threshold", 0.80))
    gradual_rate = float(cfg.get("gradual_assimilation_rate", 0.008))
    forced_rate = float(cfg.get("forced_assimilation_rate", 0.06))

    # Vassal tribute & decline rebellion
    vassal_tribute_ratio = float(cfg.get("vassal_tribute_ratio", 0.25))
    decline_region_threshold = int(cfg.get("decline_region_threshold", 4))

    return (
        "// Reusable M2EX HOI Logistics, Religion, Ethnicity AOR & Refit Runtime\n"
        "// Pure module export (no root-table pollution); persists campaign state via ::persistent.\n\n"
        f"local BASE_CAP = {base_cap}\n"
        f"local PER_LEVEL_CAP = {per_level_cap}\n"
        f"local CASTLE_BONUS = {castle_bonus}\n"
        f"local BASE_SUPPLY_PROD = {base_prod}\n"
        f"local PER_LEVEL_SUPPLY_PROD = {per_level_prod}\n"
        f"local SUPPLY_PER_SOLDIER = {supply_per_soldier}\n"
        f"local AUTO_REPLENISH = {'true' if auto_replenish else 'false'}\n"
        f"local REFIT_CHAINS = {_sq_literal(auto_refit_chains)}\n"
        f"local DEFAULT_REFIT_COST = {_sq_literal(default_refit_cost)}\n"
        f"local INITIAL_STOCK = {_sq_literal(initial_stock)}\n"
        f"local EQUIP_GATED_UNITS = {_sq_literal(equip_gated_units)}\n"
        f"local INIT_SETTLEMENT_ETHNICITY = {_sq_literal(settlement_ethnicity)}\n"
        f"local FACTION_ETHNICITY = {_sq_literal(faction_ethnicity)}\n"
        f"local AOR_UNIT_ETHNICITY = {_sq_literal(aor_units)}\n"
        f"local AOR_TO_STANDARD_MAP = {_sq_literal(aor_to_standard)}\n"
        f"local UNIT_MAX_ARMOUR = {_sq_literal(unit_max_armour)}\n"
        f"local TOTAL_AOR_CAP = {total_aor_cap}\n"
        f"local MIN_ETH_THRESHOLD = {min_eth_threshold}\n"
        f"local ABSORB_THRESHOLD = {absorb_threshold}\n"
        f"local GRADUAL_RATE = {gradual_rate}\n"
        f"local FORCED_RATE = {forced_rate}\n"
        f"local VASSAL_TRIBUTE_RATIO = {vassal_tribute_ratio}\n"
        f"local DECLINE_REGION_THRESHOLD = {decline_region_threshold}\n\n"
        "local fallbackState = {\n"
        "    settlements = {},\n"
        "    royal = {},\n"
        "    ethnicity = {},\n"
        "    absorbed = {},\n"
        "    policies = {},\n"
        "}\n\n"
        "local function _state() {\n"
        '    if ("persistent" in getroottable() && ::persistent != null) {\n'
        '        if (!("m2ex_factory" in ::persistent)) {\n'
        '            ::persistent["m2ex_factory"] <- {\n'
        "                settlements = {},\n"
        "                royal = {},\n"
        "                ethnicity = {},\n"
        "                absorbed = {},\n"
        "                policies = {},\n"
        "            }\n"
        "        }\n"
        '        return ::persistent["m2ex_factory"]\n'
        "    }\n"
        "    return fallbackState\n"
        "}\n\n"
        "local function _ensureStock(tbl, key) {\n"
        "    if (!(key in tbl)) {\n"
        "        tbl[key] <- {\n"
        '            supply = ("supply" in INITIAL_STOCK) ? INITIAL_STOCK.supply.tofloat() : 0.0,\n'
        '            armor = ("armor" in INITIAL_STOCK) ? INITIAL_STOCK.armor.tofloat() : 0.0,\n'
        '            melee = ("melee" in INITIAL_STOCK) ? INITIAL_STOCK.melee.tofloat() : 0.0,\n'
        '            firearm = ("firearm" in INITIAL_STOCK) ? INITIAL_STOCK.firearm.tofloat() : 0.0,\n'
        '            mount = ("mount" in INITIAL_STOCK) ? INITIAL_STOCK.mount.tofloat() : 0.0,\n'
        "        }\n"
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
        "local function getReligionMultiplier(settlement, faction) {\n"
        "    if (settlement == null || !settlement.valid || faction == null || !faction.valid) return 1.0\n"
        "    local relId = faction.religionId\n"
        "    if (relId < 0) return 1.0\n"
        "    local share = settlement.religion(relId)\n"
        "    if (share == null) return 1.0\n"
        "    if (share >= 0.75) return 1.20\n"
        "    if (share < 0.35) return 0.70\n"
        "    return 1.0\n"
        "}\n\n"
        "local function getSettlementStock(settlementName) {\n"
        "    return _ensureStock(_state().settlements, settlementName)\n"
        "}\n\n"
        "local function getFactionRoyalStock(factionName) {\n"
        "    return _ensureStock(_state().royal, factionName)\n"
        "}\n\n"
        "local function setSettlementPolicy(settlementName, policy) {\n"
        '    // policy: "gradual", "forced", or "vassal"\n'
        "    _state().policies[settlementName] <- policy\n"
        "}\n\n"
        "local function getSettlementPolicy(settlementName) {\n"
        "    local st = _state()\n"
        '    return (settlementName in st.policies) ? st.policies[settlementName] : "gradual"\n'
        "}\n\n"
        "local function addSettlementStock(settlementName, good, amount, cap = null, factionName = null) {\n"
        "    local stObj = _state()\n"
        "    local st = _ensureStock(stObj.settlements, settlementName)\n"
        "    local cur = _stockGet(st, good)\n"
        "    local target = cur + amount.tofloat()\n"
        "    if (cap != null && target > cap) {\n"
        "        local overflow = target - cap\n"
        "        st[good] <- cap.tofloat()\n"
        "        if (factionName != null) {\n"
        "            _stockAdd(_ensureStock(stObj.royal, factionName), good, overflow)\n"
        "        }\n"
        "        return cap.tofloat()\n"
        "    }\n"
        "    if (target < 0.0) target = 0.0\n"
        "    st[good] <- target\n"
        "    return target\n"
        "}\n\n"
        "local function attemptEquipmentUpgrade(unit, goodsCost = null, raiseArmour = true, raiseWeapon = true) {\n"
        "    if (unit == null || !unit.valid) return false\n"
        "    local army = unit.army\n"
        "    if (army == null || !army.valid) return false\n"
        "    local sett = army.inSettlement()\n"
        "    if (sett == null) return false\n"
        '    local uName = (unit.type != null) ? unit.type.name : ""\n'
        "    local maxArmour = (uName in UNIT_MAX_ARMOUR) ? UNIT_MAX_ARMOUR[uName] : 0\n"
        "    local canArmour = raiseArmour && (unit.armourLevel < maxArmour)\n"
        "    local canWeapon = raiseWeapon && (unit.weaponLevel < 1)\n"
        "    if (!canArmour && !canWeapon) return false\n"
        "    local st = _ensureStock(_state().settlements, sett.name)\n"
        '    local costMap = (goodsCost != null) ? goodsCost : { armor = 15.0, melee = 10.0 }\n'
        "    foreach (g, amt in costMap) {\n"
        "        if (_stockGet(st, g) < amt.tofloat()) return false\n"
        "    }\n"
        "    foreach (g, amt in costMap) {\n"
        "        _stockAdd(st, g, -amt.tofloat())\n"
        "    }\n"
        "    if (canArmour) unit.armourLevel = unit.armourLevel + 1\n"
        "    if (canWeapon) unit.weaponLevel = unit.weaponLevel + 1\n"
        "    return true\n"
        "}\n\n"
        "local function attemptUnitRefit(unit, targetEduName, goodsCost = null, dropExp = true) {\n"
        "    if (unit == null || !unit.valid) {\n"
        '        return { ok = false, code = "E200_INVALID_UNIT" }\n'
        "    }\n"
        "    if (unit.isGeneralUnit) {\n"
        '        return { ok = false, code = "E205_GENERAL_FROZEN" }\n'
        "    }\n"
        "    local army = unit.army\n"
        "    if (army == null || !army.valid) {\n"
        '        return { ok = false, code = "E201_NOT_IN_SETTLEMENT" }\n'
        "    }\n"
        "    local sett = army.inSettlement()\n"
        "    if (sett == null) {\n"
        '        return { ok = false, code = "E201_NOT_IN_SETTLEMENT" }\n'
        "    }\n"
        "    local targetType = ::units.get(targetEduName)\n"
        "    if (targetType == null) {\n"
        '        return { ok = false, code = "E204_UNKNOWN_TARGET_EDU" }\n'
        "    }\n"
        "    local st = _ensureStock(_state().settlements, sett.name)\n"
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
        "local function _getSettlementEthHist(settName) {\n"
        "    local stObj = _state()\n"
        "    if (!(settName in stObj.ethnicity)) {\n"
        "        if (settName in INIT_SETTLEMENT_ETHNICITY) {\n"
        "            local copy = {}\n"
        "            foreach (k, v in INIT_SETTLEMENT_ETHNICITY[settName]) {\n"
        "                copy[k] <- v.tofloat()\n"
        "            }\n"
        "            stObj.ethnicity[settName] <- copy\n"
        "        } else {\n"
        "            stObj.ethnicity[settName] <- {}\n"
        "        }\n"
        "    }\n"
        "    return stObj.ethnicity[settName]\n"
        "}\n\n"
        "local function stepSettlementDemographics(settlement, faction) {\n"
        "    if (settlement == null || !settlement.valid || faction == null || !faction.valid) return\n"
        "    local sName = settlement.name\n"
        "    local fName = faction.name\n"
        "    if (!(fName in FACTION_ETHNICITY)) return\n"
        "    local rulingEth = FACTION_ETHNICITY[fName]\n"
        "    local hist = _getSettlementEthHist(sName)\n"
        "    if (hist.len() == 0) {\n"
        "        hist[rulingEth] <- 1.0\n"
        "        return\n"
        "    }\n"
        "    local policy = getSettlementPolicy(sName)\n"
        '    if (policy == "vassal") return\n'
        "    if (!(rulingEth in hist)) hist[rulingEth] <- 0.0\n\n"
        '    local rate = (policy == "forced") ? FORCED_RATE : GRADUAL_RATE\n'
        '    if (policy == "forced") {\n'
        "        settlement.rebelFactionChance = settlement.rebelFactionChance + 15\n"
        "        if (settlement.rebelFactionChance >= 85) {\n"
        "            settlement.scriptRebel = 1\n"
        "        }\n"
        "    }\n\n"
        "    local gained = 0.0\n"
        "    local toRemove = []\n"
        "    foreach (eth, share in hist) {\n"
        "        if (eth == rulingEth) continue\n"
        "        local delta = (share < rate) ? share : rate\n"
        "        hist[eth] <- share - delta\n"
        "        gained += delta\n"
        "        if (hist[eth] <= 0.001) toRemove.append(eth)\n"
        "    }\n"
        "    foreach (eth in toRemove) hist.$rawdelete(eth)\n"
        "    hist[rulingEth] <- hist[rulingEth] + gained\n\n"
        "    // Irreversible absorption once ruling ethnicity crosses ABSORB_THRESHOLD (reconquest_revives_native = never)\n"
        "    if (hist[rulingEth] >= ABSORB_THRESHOLD) {\n"
        "        local absorbedKeys = []\n"
        "        foreach (eth, _v in hist) {\n"
        "            if (eth != rulingEth) absorbedKeys.append(eth)\n"
        "        }\n"
        "        foreach (eth in absorbedKeys) hist.$rawdelete(eth)\n"
        "        hist[rulingEth] <- 1.0\n"
        "        _state().absorbed[sName] <- rulingEth\n\n"
        "        // Convert garrisoned AOR units into standard equivalent units\n"
        "        local army = settlement.army\n"
        "        if (army != null && army.valid && AOR_TO_STANDARD_MAP.len() > 0) {\n"
        "            local uCount = army.unitCount\n"
        "            for (local i = 0; i < uCount; i++) {\n"
        "                local u = army.unit(i)\n"
        "                if (u == null || !u.valid || u.isGeneralUnit || u.type == null) continue\n"
        "                local tName = u.type.name\n"
        "                if (tName in AOR_TO_STANDARD_MAP) {\n"
        "                    attemptUnitRefit(u, AOR_TO_STANDARD_MAP[tName], {}, false)\n"
        "                }\n"
        "            }\n"
        "        }\n"
        "    }\n"
        "}\n\n"
        "local function updateSettlementRecruitPools(settlement, faction) {\n"
        "    if (settlement == null || !settlement.valid || faction == null || !faction.valid) return\n"
        "    local sName = settlement.name\n"
        "    local isPlayer = (faction.isPlayerControlled != 0)\n"
        "    local stObj = _state()\n"
        "    local st = _ensureStock(stObj.settlements, sName)\n"
        "    local royal = _ensureStock(stObj.royal, faction.name)\n\n"
        "    // 1. Proportional AOR ethnicity pools\n"
        "    if (AOR_UNIT_ETHNICITY.len() > 0) {\n"
        "        local hist = _getSettlementEthHist(sName)\n"
        "        foreach (eduName, eth in AOR_UNIT_ETHNICITY) {\n"
        "            local uIdx = ::units.indexOf(eduName)\n"
        "            if (uIdx < 0) continue\n"
        "            local share = (eth in hist) ? hist[eth] : 0.0\n"
        "            local avail = (share >= MIN_ETH_THRESHOLD) ? (TOTAL_AOR_CAP * share) : 0.0\n"
        "            local curPool = settlement.recruitPool(uIdx)\n"
        "            if (avail >= 1.0 || curPool >= 1.0) settlement.setRecruitPool(uIdx, avail)\n"
        "        }\n"
        "    }\n\n"
        "    // 2. Equipment-gated elite pools (AI pulls from royal stockpile; player gated by local+royal)\n"
        "    foreach (eduName, reqMap in EQUIP_GATED_UNITS) {\n"
        "        local uIdx = ::units.indexOf(eduName)\n"
        "        if (uIdx < 0) continue\n"
        "        local hasAll = true\n"
        "        foreach (g, reqAmt in reqMap) {\n"
        "            local localAmt = _stockGet(st, g)\n"
        "            if (localAmt < reqAmt.tofloat()) {\n"
        "                if (!isPlayer && _stockGet(royal, g) >= reqAmt.tofloat()) {\n"
        "                    _stockAdd(royal, g, -reqAmt.tofloat())\n"
        "                    _stockAdd(st, g, reqAmt.tofloat())\n"
        "                } else {\n"
        "                    hasAll = false\n"
        "                    break\n"
        "                }\n"
        "            }\n"
        "        }\n"
        "        if (!hasAll && isPlayer && settlement.recruitPool(uIdx) >= 1.0) {\n"
        "            settlement.setRecruitPool(uIdx, 0.0)\n"
        "        }\n"
        "    }\n"
        "}\n\n"
        "local function replenishSettlementGarrison(settlement) {\n"
        "    if (settlement == null || !settlement.valid) return 0\n"
        "    local army = settlement.army\n"
        "    if (army == null || !army.valid) return 0\n"
        "    local st = _ensureStock(_state().settlements, settlement.name)\n"
        '    local avail = _stockGet(st, "supply")\n'
        "    if (avail < SUPPLY_PER_SOLDIER) return 0\n\n"
        "    local totalRestored = 0\n"
        "    local uCount = army.unitCount\n"
        "    for (local i = 0; i < uCount; i++) {\n"
        "        local u = army.unit(i)\n"
        "        if (u == null || !u.valid) continue\n"
        "        if (avail >= 2.0) {\n"
        "            u.rations = 100\n"
        "            avail -= 1.0\n"
        "        }\n"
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
        '    st["supply"] <- avail\n'
        "    return totalRestored\n"
        "}\n\n"
        "local function stepVassalRelations(faction, producedSummary) {\n"
        "    if (faction == null || !faction.valid || VASSAL_TRIBUTE_RATIO <= 0.0) return\n"
        "    local camp = ::game.campaign()\n"
        "    if (camp == null) return\n"
        "    local fCount = camp.factionCount\n"
        "    local stObj = _state()\n"
        "    for (local i = 0; i < fCount; i++) {\n"
        "        local other = camp.factionByOrder(i)\n"
        "        if (other == null || !other.valid || other.name == faction.name || other.status != 0) continue\n"
        "        if (camp.checkStance(::Enum.DiplomaticRelation.suzerain, other, faction)) {\n"
        "            if (other.settlementCount < DECLINE_REGION_THRESHOLD || other.settlementCount < faction.settlementCount) {\n"
        "                camp.setStance(::Enum.DiplomaticRelation.war, faction, other)\n"
        '                println("[M2EX-Vassal] " + faction.name + " rebelled against weakened overlord " + other.name)\n'
        "                return\n"
        "            }\n"
        "            local oRoyal = _ensureStock(stObj.royal, other.name)\n"
        "            foreach (g, amt in producedSummary) {\n"
        "                local trib = amt * VASSAL_TRIBUTE_RATIO\n"
        "                if (trib > 0.0) _stockAdd(oRoyal, g, trib)\n"
        "            }\n"
        "        }\n"
        "    }\n"
        "}\n\n"
        "local function stepFactionTurn(faction) {\n"
        "    if (faction == null || !faction.valid) return { settlements = 0, restored = 0 }\n"
        "    local fName = faction.name\n"
        "    local sCount = faction.settlementCount\n"
        "    local totalRestored = 0\n"
        '    local producedSummary = { supply = 0.0, armor = 0.0, melee = 0.0, firearm = 0.0, mount = 0.0 }\n\n'
        "    for (local i = 0; i < sCount; i++) {\n"
        "        local sett = faction.settlement(i)\n"
        "        if (sett == null || !sett.valid) continue\n"
        "        local relMult = getReligionMultiplier(sett, faction)\n"
        "        local cap = getSettlementCap(sett)\n"
        "        local prodSupply = (BASE_SUPPLY_PROD + (sett.level * PER_LEVEL_SUPPLY_PROD)) * relMult\n"
        "        local prodMil = (8.0 + (sett.level * 4.0) + (sett.isCastle ? 6.0 : 0.0)) * relMult\n\n"
        '        addSettlementStock(sett.name, "supply", prodSupply, cap, fName)\n'
        '        addSettlementStock(sett.name, "armor", prodMil, cap, fName)\n'
        '        addSettlementStock(sett.name, "melee", prodMil, cap, fName)\n'
        '        addSettlementStock(sett.name, "firearm", prodMil * 0.6, cap, fName)\n'
        '        addSettlementStock(sett.name, "mount", prodMil * 0.5, cap, fName)\n\n'
        '        producedSummary["supply"] <- producedSummary["supply"] + prodSupply\n'
        '        producedSummary["armor"] <- producedSummary["armor"] + prodMil\n'
        '        producedSummary["melee"] <- producedSummary["melee"] + prodMil\n'
        '        producedSummary["firearm"] <- producedSummary["firearm"] + (prodMil * 0.6)\n'
        '        producedSummary["mount"] <- producedSummary["mount"] + (prodMil * 0.5)\n\n'
        "        stepSettlementDemographics(sett, faction)\n"
        "        updateSettlementRecruitPools(sett, faction)\n"
        "        if (AUTO_REPLENISH) {\n"
        "            totalRestored += replenishSettlementGarrison(sett)\n"
        "        }\n"
        "    }\n"
        "    stepVassalRelations(faction, producedSummary)\n"
        "    return { settlements = sCount, restored = totalRestored }\n"
        "}\n\n"
        "return {\n"
        "    REFIT_CHAINS = REFIT_CHAINS,\n"
        "    getSettlementCap = getSettlementCap,\n"
        "    getReligionMultiplier = getReligionMultiplier,\n"
        "    getSettlementStock = getSettlementStock,\n"
        "    getFactionRoyalStock = getFactionRoyalStock,\n"
        "    setSettlementPolicy = setSettlementPolicy,\n"
        "    getSettlementPolicy = getSettlementPolicy,\n"
        "    addSettlementStock = addSettlementStock,\n"
        "    replenishSettlementGarrison = replenishSettlementGarrison,\n"
        "    attemptEquipmentUpgrade = attemptEquipmentUpgrade,\n"
        "    attemptUnitRefit = attemptUnitRefit,\n"
        "    stepSettlementDemographics = stepSettlementDemographics,\n"
        "    updateSettlementRecruitPools = updateSettlementRecruitPools,\n"
        "    stepVassalRelations = stepVassalRelations,\n"
        "    stepFactionTurn = stepFactionTurn,\n"
        "}\n"
    )


def render_logistics_turn_module_nut() -> str:
    """Render `script/modules/m2ex_logistics_turn.nut` auto-loaded on campaign start."""
    return (
        "// Auto-loaded M2EX HOI Logistics Turn Hook (script/modules/m2ex_logistics_turn.nut)\n"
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
