"""Reusable M2EX Squirrel campaign gameplay modules (Reincarnation, Mongol Invasion, AI Refit Rotation)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from orchestrator.squirrel_modules import _sq_literal


def render_reincarnation_module_nut(rules: list[dict[str, Any]]) -> str:
    """Render `script/modules/m2ex_reincarnation.nut` for reserve faction rebirth & HOI Tag-Switch."""
    return (
        "// Auto-loaded M2EX Faction Reincarnation & Tag-Switch Module (script/modules/m2ex_reincarnation.nut)\n"
        "// Supports reserve faction wake-up, religion-triggered regime change, and player handover.\n\n"
        f"local REBIRTH_RULES = {_sq_literal(rules)}\n"
        "local fallbackTriggered = {}\n\n"
        "local function _triggeredMap() {\n"
        '    if ("persistent" in getroottable() && ::persistent != null) {\n'
        '        if (!("m2ex_rebirth" in ::persistent)) {\n'
        '            ::persistent["m2ex_rebirth"] <- {}\n'
        "        }\n"
        '        return ::persistent["m2ex_rebirth"]\n'
        "    }\n"
        "    return fallbackTriggered\n"
        "}\n\n"
        "local function _findTargetSett(camp, rName) {\n"
        '    local sNameShort = (rName.len() > 9 && rName.slice(rName.len() - 9) == "_Province") ? rName.slice(0, rName.len() - 9) : rName\n'
        "    local sCount = camp.settlementCount\n"
        "    for (local i = 0; i < sCount; i++) {\n"
        "        local s = camp.settlement(i)\n"
        "        if (s != null && s.valid && (s.name == rName || s.name == sNameShort)) return s\n"
        "    }\n"
        "    return null\n"
        "}\n\n"
        "local function _rebirthEventId(idx, rule) {\n"
        '    return "m2ex_rebirth_" + idx + "_" + rule.faction\n'
        "}\n\n"
        "local function _executeRebirth(camp, idx, rule) {\n"
        "    local trig = _triggeredMap()\n"
        "    local key = idx.tostring()\n"
        "    if (key in trig) return false\n"
        "    local fac = camp.factionByName(rule.faction)\n"
        "    if (fac == null || !fac.valid) return false\n"
        "    if (fac.status == 0) {\n"
        "        trig[key] <- true\n"
        "        return false\n"
        "    }\n"
        "    local oldFac = null\n"
        '    if ("source_faction" in rule && rule.source_faction != "") {\n'
        "        oldFac = camp.factionByName(rule.source_faction)\n"
        "        if (oldFac == null || !oldFac.valid || oldFac.status != 0) return false\n"
        "    }\n"
        "    local targetSett = _findTargetSett(camp, rule.settlement)\n"
        "    if (targetSett == null) return false\n"
        "    fac.status = 0\n"
        "    fac.isUndiscovered = 0\n"
        '    if ("new_religion_id" in rule) fac.religionId = rule.new_religion_id\n'
        '    if ("ai_label" in rule && rule.ai_label != "") fac.aiLabel = rule.ai_label\n'
        "    local handedOver = false\n"
        '    if (oldFac != null && ("handover_player" in rule) && rule.handover_player && oldFac.isPlayerControlled != 0) {\n'
        "        if (oldFac.money > 0) {\n"
        "            fac.money = fac.money + oldFac.money\n"
        "            oldFac.money = 0\n"
        "        }\n"
        "        if (fac.isPlayerControlled == 0) {\n"
        '            ::game.runConsoleCommand("control", rule.faction)\n'
        "        }\n"
        "        if (fac.isPlayerControlled == 0) fac.isPlayerControlled = 1\n"
        "        if (oldFac.isPlayerControlled != 0) oldFac.isPlayerControlled = 0\n"
        "        handedOver = true\n"
        "    }\n"
        "    if (targetSett.changeOwner(fac, false)) {\n"
        "        if (fac.leader == null) {\n"
        '            local bodyIdx = ("leader_unit" in rule && rule.leader_unit != "") ? ::units.indexOf(rule.leader_unit) : -1\n'
        '            if (bodyIdx < 0) bodyIdx = ::units.indexOf("NE Bodyguard")\n'
        '            if (bodyIdx < 0) bodyIdx = ::units.indexOf("SE Bodyguard")\n'
        "            if (bodyIdx < 0) bodyIdx = 0\n"
        '            local leadFirst = ("leader_first_name" in rule && rule.leader_first_name != "") ? rule.leader_first_name : "Founding"\n'
        '            local leadLast = ("leader_last_name" in rule && rule.leader_last_name != "") ? rule.leader_last_name : ""\n'
        '            local leadAge = ("leader_age" in rule) ? rule.leader_age : 32\n'
        "            local offsets = [[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1],[1,-1],[-1,-1],[2,0],[0,2],[-2,0],[0,-2],[0,0]]\n"
        "            foreach (off in offsets) {\n"
        '                local spArmy = fac.spawnArmy(leadFirst, leadLast, 7, "", "", targetSett.tileX + off[0], targetSett.tileY + off[1], leadAge, true, 0, bodyIdx, 2, 0, 0, -1)\n'
        "                if (spArmy != null && spArmy.valid && spArmy.leader != null && spArmy.leader.record != null) {\n"
        "                    fac.setLeader(spArmy.leader.record, true)\n"
        '                    println("[M2EX-Rebirth] Spawned leader " + leadFirst + " for " + rule.faction + " at offset " + off[0] + "," + off[1])\n'
        "                    break\n"
        "                }\n"
        "            }\n"
        "            if (fac.leader == null) {\n"
        '                local ch = fac.createCharacter("named character", leadAge, leadFirst, leadFirst, 0, "", targetSett.tileX, targetSett.tileY)\n'
        "                if (ch != null && ch.record != null) {\n"
        "                    fac.setLeader(ch.record, true)\n"
        '                    println("[M2EX-Rebirth] Fallback createCharacter leader for " + rule.faction)\n'
        "                } else {\n"
        '                    println("[M2EX-Rebirth] WARNING: failed to spawn leader for " + rule.faction)\n'
        "                }\n"
        "            }\n"
        "        }\n"
        '        if (oldFac != null && ("transfer_all_settlements" in rule) && rule.transfer_all_settlements) {\n'
        "            local toMove = []\n"
        "            for (local k = 0; k < oldFac.settlementCount; k++) {\n"
        "                local os = oldFac.settlement(k)\n"
        "                if (os != null && os.valid) toMove.append(os)\n"
        "            }\n"
        "            foreach (os in toMove) os.changeOwner(fac, false)\n"
        "        }\n"
        "        local army = (targetSett.army != null) ? targetSett.army : targetSett.createGarrisonArmy()\n"
        '        if (army != null && ("units" in rule)) {\n'
        "            foreach (uSpec in rule.units) {\n"
        "                if (army.unitCount >= 20) break\n"
        '                local exp = ("exp" in uSpec) ? uSpec.exp : 1\n'
        "                army.createUnit(uSpec.type, exp, 0, 0, -1)\n"
        "            }\n"
        "        }\n"
        "        trig[key] <- true\n"
        '        println("[M2EX-Rebirth] Activated " + rule.faction + " at " + rule.settlement + (handedOver ? " (player handed over)" : ""))\n'
        "        return true\n"
        "    }\n"
        "    return false\n"
        "}\n\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        "    local camp = ::game.campaign()\n"
        "    if (camp == null) return\n"
        "    local turn = camp.turnNumber\n"
        "    local trig = _triggeredMap()\n"
        "    foreach (idx, rule in REBIRTH_RULES) {\n"
        "        local key = idx.tostring()\n"
        "        if (key in trig) continue\n"
        '        local minTurn = ("min_turn" in rule) ? rule.min_turn : 1\n'
        "        if (turn < minTurn) continue\n"
        "        local fac = camp.factionByName(rule.faction)\n"
        "        if (fac == null || !fac.valid) continue\n"
        "        if (fac.status == 0) {\n"
        "            trig[key] <- true\n"
        "            continue\n"
        "        }\n"
        "        local oldFac = null\n"
        '        if ("source_faction" in rule && rule.source_faction != "") {\n'
        "            oldFac = camp.factionByName(rule.source_faction)\n"
        "            if (oldFac == null || !oldFac.valid || oldFac.status != 0) continue\n"
        '            if ("trigger_religion_id" in rule && oldFac.religionId != rule.trigger_religion_id) continue\n'
        "        }\n"
        "        local targetSett = _findTargetSett(camp, rule.settlement)\n"
        "        if (targetSett == null) continue\n"
        '        local askChoice = !("ask_choice" in rule) || rule.ask_choice\n'
        '        if (askChoice && oldFac != null && ("handover_player" in rule) && rule.handover_player && oldFac.isPlayerControlled != 0) {\n'
        "            local evId = _rebirthEventId(idx, rule)\n"
        '            local askedKey = key + "_asked"\n'
        '            if (camp.getCounter(evId + "_accepted") == 1) {\n'
        "                _executeRebirth(camp, idx, rule)\n"
        '            } else if (camp.getCounter(evId + "_declined") == 1) {\n'
        "                trig[key] <- true\n"
        "            } else if (!(askedKey in trig)) {\n"
        "                trig[askedKey] <- true\n"
        '                local title = ("choice_title" in rule && rule.choice_title != "") ? rule.choice_title : ("Proclaim " + rule.faction)\n'
        '                local body = ("choice_body" in rule && rule.choice_body != "") ? rule.choice_body : ("Our realm is ready for transformation. Accept to secularize and reform into " + rule.faction + ", or Decline to remain as we are.")\n'
        "                camp.raiseEvent(evId, title, body, true, targetSett.tileX, targetSett.tileY, [oldFac.index])\n"
        "            }\n"
        "            continue\n"
        "        }\n"
        "        _executeRebirth(camp, idx, rule)\n"
        "    }\n"
        "})\n\n"
        '::events.on("EventCounter", function(e) {\n'
        '    local ec = ("eventCounter" in e) ? e.eventCounter : ""\n'
        '    if (ec == "") return\n'
        "    local camp = ::game.campaign()\n"
        "    if (camp == null) return\n"
        "    local trig = _triggeredMap()\n"
        "    foreach (idx, rule in REBIRTH_RULES) {\n"
        "        local key = idx.tostring()\n"
        "        if (key in trig) continue\n"
        "        local evId = _rebirthEventId(idx, rule)\n"
        '        if (ec == evId + "_accepted") {\n'
        "            _executeRebirth(camp, idx, rule)\n"
        '        } else if (ec == evId + "_declined") {\n'
        "            trig[key] <- true\n"
        "        }\n"
        "    }\n"
        "})\n\n"
        "return { REBIRTH_RULES = REBIRTH_RULES }\n"
    )


def render_mongol_invasion_module_nut(config: dict[str, Any]) -> str:
    """Render `script/modules/m2ex_mongol_invasion.nut` for multi-wave invasion + forward forts."""
    faction_name = str(config.get("faction") or "mongols")
    waves = list(config.get("waves") or [])
    fort_nodes = list(config.get("fort_nodes") or [])
    return (
        "// Auto-loaded M2EX Multi-Wave Invasion Module (script/modules/m2ex_mongol_invasion.nut)\n"
        "// Verified against M2EX Squirrel API (Faction.md, Army.md, Campaign.md)\n\n"
        f"local INVADER_FACTION = {_sq_literal(faction_name)}\n"
        f"local INVASION_WAVES = {_sq_literal(waves)}\n"
        f"local FORT_NODES = {_sq_literal(fort_nodes)}\n"
        "local spawnedWaves = {}\n"
        "local builtForts = {}\n\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        '    local fac = ("faction" in e) ? e.faction : null\n'
        "    if (fac == null || !fac.valid || fac.name != INVADER_FACTION) return\n"
        "    local camp = ::game.campaign()\n"
        "    if (camp == null) return\n"
        "    local turn = camp.turnNumber\n\n"
        "    foreach (idx, wave in INVASION_WAVES) {\n"
        "        if (idx in spawnedWaves) continue\n"
        "        if (turn < wave.turn) continue\n"
        "        if (fac.status != 0) fac.status = 0\n"
        '        local leadType = ("leader_unit" in wave) ? wave.leader_unit : "Mongol_Bodyguard"\n'
        "        local uIdx = ::units.indexOf(leadType)\n"
        "        if (uIdx < 0) uIdx = 0\n"
        '        local genName = ("leader_name" in wave) ? wave.leader_name : ("Noyan_" + (idx + 1))\n'
        '        local label = "m2ex_wave_" + idx\n'
        '        local army = fac.spawnArmy(genName, "", 7, label, "", wave.x, wave.y, 32, false, 0, uIdx, 3, 1, 1, -1)\n'
        "        if (army != null) {\n"
        '            if ("units" in wave) {\n'
        "                foreach (uSpec in wave.units) {\n"
        "                    if (army.unitCount >= 20) break\n"
        '                    local exp = ("exp" in uSpec) ? uSpec.exp : 2\n'
        "                    army.createUnit(uSpec.type, exp, 0, 0, -1)\n"
        "                }\n"
        "            }\n"
        "            spawnedWaves[idx] <- true\n"
        '            println("[M2EX-Invasion] Spawned wave " + idx + " for " + INVADER_FACTION)\n'
        "        }\n"
        "    }\n\n"
        "    foreach (fIdx, node in FORT_NODES) {\n"
        "        if (fIdx in builtForts) continue\n"
        '        local minT = ("min_turn" in node) ? node.min_turn : 1\n'
        "        if (turn < minT) continue\n"
        "        local fort = fac.createFort(node.x, node.y, -1)\n"
        "        if (fort != null) {\n"
        "            builtForts[fIdx] <- true\n"
        "        }\n"
        "    }\n"
        "})\n\n"
        "return { INVASION_WAVES = INVASION_WAVES, FORT_NODES = FORT_NODES }\n"
    )


def render_ai_refit_rotation_module_nut(refit_chains: dict[str, list[str]]) -> str:
    """Render `script/modules/m2ex_ai_refit_rotation.nut` for AI settlement garrison refit."""
    return (
        "// Auto-loaded M2EX AI Refit Rotation Module (script/modules/m2ex_ai_refit_rotation.nut)\n"
        'local logi = require("lib/m2ex_logistics_runtime")\n'
        f"local CHAINS = {_sq_literal(refit_chains)}\n\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        '    local fac = ("faction" in e) ? e.faction : null\n'
        "    if (fac == null || !fac.valid || fac.isPlayerControlled != 0) return\n"
        "    local sCount = fac.settlementCount\n"
        "    for (local i = 0; i < sCount; i++) {\n"
        "        local sett = fac.settlement(i)\n"
        "        if (sett == null || !sett.valid) continue\n"
        "        local army = sett.army\n"
        "        if (army == null || !army.valid) continue\n"
        "        if (army.unitCount >= 2) army.mergeUnits()\n"
        "        local uCount = army.unitCount\n"
        "        for (local j = 0; j < uCount; j++) {\n"
        "            local u = army.unit(j)\n"
        "            if (u == null || !u.valid || u.isGeneralUnit || u.type == null) continue\n"
        "            logi.attemptEquipmentUpgrade(u, null, true, true)\n"
        "            local tName = u.type.name\n"
        "            if (tName in CHAINS && CHAINS[tName].len() > 0) {\n"
        "                local nextEdu = CHAINS[tName][0]\n"
        "                local res = logi.attemptUnitRefit(u, nextEdu, null, true)\n"
        "                if (res.ok) break\n"
        "            }\n"
        "        }\n"
        "    }\n"
        "})\n\n"
        "return { CHAINS = CHAINS }\n"
    )


def render_hoi_events_module_nut(events: list[dict[str, Any]]) -> str:
    """Render `script/modules/m2ex_events.nut` using M2EX `Campaign.raiseEvent` (supports Accept/Decline)."""
    return (
        "// Auto-loaded M2EX HOI Event Engine (script/modules/m2ex_events.nut)\n"
        "// Uses M2EX Campaign.raiseEvent(name, title, body, isChoice, x, y, factionIds) & ::persistent.\n"
        'local logi = require("lib/m2ex_logistics_runtime")\n'
        f"local HOI_EVENTS = {_sq_literal(events)}\n"
        "local fallbackEvState = { fired = {}, resolved = {} }\n\n"
        "local function _evState() {\n"
        '    if ("persistent" in getroottable() && ::persistent != null) {\n'
        '        if (!("m2ex_events" in ::persistent)) {\n'
        '            ::persistent["m2ex_events"] <- { fired = {}, resolved = {} }\n'
        "        }\n"
        '        return ::persistent["m2ex_events"]\n'
        "    }\n"
        "    return fallbackEvState\n"
        "}\n\n"
        "local function _applyOutcome(fac, outcome) {\n"
        "    if (outcome == null || fac == null || !fac.valid) return\n"
        '    if ("money_delta" in outcome) fac.money = fac.money + outcome.money_delta\n'
        '    if ("ai_label" in outcome && outcome.ai_label != "") fac.aiLabel = outcome.ai_label\n'
        '    if ("religion_id" in outcome) fac.religionId = outcome.religion_id\n'
        '    if ("add_royal_goods" in outcome) {\n'
        "        local royal = logi.getFactionRoyalStock(fac.name)\n"
        "        foreach (g, amt in outcome.add_royal_goods) {\n"
        "            local cur = (g in royal) ? royal[g].tofloat() : 0.0\n"
        "            royal[g] <- cur + amt.tofloat()\n"
        "        }\n"
        "    }\n"
        '    if ("settlement_policy" in outcome) {\n'
        "        local sp = outcome.settlement_policy\n"
        "        logi.setSettlementPolicy(sp.settlement, sp.policy)\n"
        "    }\n"
        '    if ("unlock_refit" in outcome) {\n'
        "        foreach (src, tgts in outcome.unlock_refit) {\n"
        "            logi.REFIT_CHAINS[src] <- tgts\n"
        "        }\n"
        "    }\n"
        "}\n\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        '    local fac = ("faction" in e) ? e.faction : null\n'
        "    if (fac == null || !fac.valid || fac.status != 0) return\n"
        "    local camp = ::game.campaign()\n"
        "    if (camp == null) return\n"
        "    local turn = camp.turnNumber\n"
        "    local st = _evState()\n\n"
        "    foreach (ev in HOI_EVENTS) {\n"
        "        local id = ev.id\n"
        "        if (id in st.resolved) continue\n"
        '        if ("faction" in ev && ev.faction != "*" && ev.faction != fac.name) continue\n'
        '        local isChoice = ("is_choice" in ev) ? ev.is_choice : false\n\n'
        "        if (id in st.fired) {\n"
        "            if (isChoice && fac.isPlayerControlled != 0) {\n"
        '                if (camp.getCounter(id + "_accepted") == 1) {\n'
        '                    if ("on_accept" in ev) _applyOutcome(fac, ev.on_accept)\n'
        "                    st.resolved[id] <- true\n"
        '                } else if (camp.getCounter(id + "_declined") == 1) {\n'
        '                    if ("on_decline" in ev) _applyOutcome(fac, ev.on_decline)\n'
        "                    st.resolved[id] <- true\n"
        "                }\n"
        "            }\n"
        "            continue\n"
        "        }\n\n"
        '        local minT = ("min_turn" in ev) ? ev.min_turn : 1\n'
        "        if (turn < minT) continue\n"
        '        if ("max_turn" in ev && turn > ev.max_turn) continue\n'
        '        if ("min_settlements" in ev && fac.settlementCount < ev.min_settlements) continue\n'
        '        if ("requires_religion_id" in ev && fac.religionId != ev.requires_religion_id) continue\n\n'
        "        st.fired[id] <- true\n"
        "        if (isChoice && fac.isPlayerControlled != 0) {\n"
        '            local pic = ("picture" in ev && ev.picture != "") ? ev.picture : id\n'
        "            camp.raiseEvent(pic, ev.title, ev.body, true, -1, -1, [fac.index])\n"
        "        } else {\n"
        '            if ("on_accept" in ev) _applyOutcome(fac, ev.on_accept)\n'
        "            st.resolved[id] <- true\n"
        "            if (fac.isPlayerControlled != 0) {\n"
        '                local pic = ("picture" in ev && ev.picture != "") ? ev.picture : id\n'
        "                camp.raiseEvent(pic, ev.title, ev.body, false, -1, -1, [fac.index])\n"
        "            }\n"
        "        }\n"
        "    }\n"
        "})\n\n"
        '::events.on("EventCounter", function(e) {\n'
        '    local ec = ("eventCounter" in e) ? e.eventCounter : ""\n'
        '    if (ec == "") return\n'
        "    local camp = ::game.campaign()\n"
        "    if (camp == null) return\n"
        "    local st = _evState()\n"
        "    foreach (ev in HOI_EVENTS) {\n"
        "        local id = ev.id\n"
        "        if (id in st.resolved) continue\n"
        "        if (!(id in st.fired)) continue\n"
        '        local pic = ("picture" in ev && ev.picture != "") ? ev.picture : id\n'
        '        local acceptMatch = (ec == pic + "_accepted" || ec == id + "_accepted")\n'
        '        local declineMatch = (ec == pic + "_declined" || ec == id + "_declined")\n'
        "        if (!acceptMatch && !declineMatch) continue\n"
        '        local fac = ("faction" in ev && ev.faction != "*") ? camp.factionByName(ev.faction) : null\n'
        "        if (fac == null || !fac.valid || fac.status != 0) continue\n"
        "        if (acceptMatch) {\n"
        '            if ("on_accept" in ev) _applyOutcome(fac, ev.on_accept)\n'
        "            st.resolved[id] <- true\n"
        "        } else if (declineMatch) {\n"
        '            if ("on_decline" in ev) _applyOutcome(fac, ev.on_decline)\n'
        "            st.resolved[id] <- true\n"
        "        }\n"
        "    }\n"
        "})\n\n"
        "return { HOI_EVENTS = HOI_EVENTS }\n"
    )


def render_player_actions_module_nut() -> str:
    """Render `script/modules/m2ex_player_actions.nut` exposing in-game Refit/Upgrade/Policy actions."""
    return (
        "// Auto-loaded M2EX Player Actions Module (script/modules/m2ex_player_actions.nut)\n"
        "// Provides in-game console / UI helpers: ::m2ex_actions.refit(sett, slot, targetEdu),\n"
        "// ::m2ex_actions.upgrade(sett, slot), ::m2ex_actions.setPolicy(settName, policy)\n"
        'local logi = require("lib/m2ex_logistics_runtime")\n\n'
        "local function _findOwnSettlement(settName) {\n"
        "    local fac = ::game.localFaction()\n"
        "    if (fac == null || !fac.valid) return null\n"
        "    for (local i = 0; i < fac.settlementCount; i++) {\n"
        "        local s = fac.settlement(i)\n"
        "        if (s != null && s.valid && s.name == settName) return s\n"
        "    }\n"
        "    return null\n"
        "}\n\n"
        "local actions = {\n"
        "    refit = function(settName, unitSlot, targetEdu) {\n"
        "        local s = _findOwnSettlement(settName)\n"
        "        if (s == null || s.army == null) return false\n"
        "        local u = s.army.unit(unitSlot)\n"
        "        local res = logi.attemptUnitRefit(u, targetEdu, null, true)\n"
        '        println("[M2EX-Actions] refit -> " + res.code)\n'
        "        return res.ok\n"
        "    },\n"
        "    upgrade = function(settName, unitSlot) {\n"
        "        local s = _findOwnSettlement(settName)\n"
        "        if (s == null || s.army == null) return false\n"
        "        local u = s.army.unit(unitSlot)\n"
        "        local ok = logi.attemptEquipmentUpgrade(u, null, true, true)\n"
        '        println("[M2EX-Actions] upgrade -> " + (ok ? "OK" : "INSUFFICIENT_GOODS"))\n'
        "        return ok\n"
        "    },\n"
        "    setPolicy = function(settName, policy) {\n"
        "        local s = _findOwnSettlement(settName)\n"
        "        if (s == null) return false\n"
        "        logi.setSettlementPolicy(s.name, policy)\n"
        '        println("[M2EX-Actions] policy(" + s.name + ") = " + policy)\n'
        "        return true\n"
        "    },\n"
        "}\n\n"
        "::m2ex_actions <- actions\n"
        "return actions\n"
    )


def render_rearm_upgrade_module_nut(
    rearm_chains: dict[str, list[str]] | None = None,
    upgrade_chains: dict[str, list[dict[str, Any]]] | None = None,
) -> str:
    """Render `script/modules/m2ex_rearm_ui.nut` for in-game 'current -> next' Re-arm & Upgrade."""
    rearms = dict(rearm_chains or {})
    upgrades = dict(upgrade_chains or {})
    return (
        "// Auto-loaded M2EX In-Game Re-arm & Upgrade Module (script/modules/m2ex_rearm_ui.nut)\n"
        "// Exposes ::m2ex_rearm_ui for 'current -> next' unit conversion & pre-standardization elite upgrades.\n\n"
        f"local REARM_CHAINS = {_sq_literal(rearms)}\n"
        f"local UPGRADE_CHAINS = {_sq_literal(upgrades)}\n\n"
        "local rearmUi = {\n"
        "    REARM_CHAINS = REARM_CHAINS,\n"
        "    UPGRADE_CHAINS = UPGRADE_CHAINS,\n\n"
        "    function getUnitTransitions(unitName, fac, turn) {\n"
        "        local res = { current = unitName, upgrades = [], rearms = [] }\n"
        "        if (unitName in UPGRADE_CHAINS) {\n"
        "            foreach (u in UPGRADE_CHAINS[unitName]) {\n"
        '                local stdTurn = ("std_min_turn" in u) ? u.std_min_turn : 8\n'
        '                local cost = ("cost_gold" in u) ? u.cost_gold : 450\n'
        "                local standardized = (turn >= stdTurn)\n"
        "                local finalCost = standardized ? (cost / 2) : cost\n"
        "                local canAfford = (fac != null && fac.valid && fac.money >= finalCost)\n"
        "                res.upgrades.append({\n"
        "                    target = u.target,\n"
        "                    cost_gold = finalCost,\n"
        "                    standardized = standardized,\n"
        "                    ready = canAfford,\n"
        '                    mode = standardized ? "standard_upgrade" : "manual_elite_upgrade",\n'
        "                })\n"
        "            }\n"
        "        }\n"
        "        if (unitName in REARM_CHAINS) {\n"
        "            foreach (tgt in REARM_CHAINS[unitName]) {\n"
        "                local cost = 300\n"
        "                local canAfford = (fac != null && fac.valid && fac.money >= cost)\n"
        "                res.rearms.append({\n"
        "                    target = tgt,\n"
        "                    cost_gold = cost,\n"
        "                    ready = canAfford,\n"
        '                    mode = "rearm",\n'
        "                })\n"
        "            }\n"
        "        }\n"
        "        return res\n"
        "    },\n\n"
        "    function executeUnitTransition(army, unitIdx, targetType, costGold) {\n"
        "        if (army == null || !army.valid) return false\n"
        "        local fac = army.faction\n"
        "        if (fac == null || !fac.valid || fac.money < costGold) return false\n"
        "        if (unitIdx < 0 || unitIdx >= army.unitCount) return false\n"
        "        local u = army.unit(unitIdx)\n"
        "        if (u == null || !u.valid) return false\n"
        "        local exp = u.experience\n"
        "        local wpn = u.weaponLevel\n"
        "        local arm = u.armourLevel\n"
        "        local nu = army.createUnit(targetType, exp, arm, wpn, -1)\n"
        "        if (nu == null || !nu.valid) return false\n"
        "        fac.money = fac.money - costGold\n"
        "        u.kill()\n"
        '        println("[M2EX-Rearm] Converted unit to " + targetType + " (cost=" + costGold + ")")\n'
        "        return true\n"
        "    },\n\n"
        "    activeWin = 0,\n\n"
        "    function closePanel() {\n"
        "        if (activeWin != 0) {\n"
        '            try { if ("UI" in getroottable() && ::UI != null) ::UI.destroy(activeWin) } catch (_e) {}\n'
        "            activeWin = 0\n"
        "        }\n"
        "    },\n\n"
        "    function openForArmy(army, fac, turn) {\n"
        '        if (!("UI" in getroottable()) || ::UI == null) return false\n'
        "        if (army == null || !army.valid) return false\n"
        "        closePanel()\n"
        '        local win = ::UI.window("Unit Re-arm & Upgrade", 520, 420)\n'
        "        activeWin = win\n"
        "        ::UI.windowOnClose(win, function() { ::m2ex_rearm_ui.activeWin = 0 })\n"
        "        local anyRow = false\n"
        "        local uCount = army.unitCount\n"
        "        for (local i = 0; i < uCount; i++) {\n"
        "            local u = army.unit(i)\n"
        "            if (u == null || !u.valid || u.type == null) continue\n"
        "            local tr = getUnitTransitions(u.type.name, fac, turn)\n"
        "            if (tr.upgrades.len() == 0 && tr.rearms.len() == 0) continue\n"
        "            anyRow = true\n"
        "            ::UI.addChild(win, ::UI.text(u.type.name))\n"
        "            foreach (up in tr.upgrades) {\n"
        "                local tgt = up.target\n"
        "                local cost = up.cost_gold\n"
        "                local idx = i\n"
        '                local lbl = "[Upgrade] -> " + tgt + " (" + cost + "g)"\n'
        "                local btn = ::UI.button(lbl, 480, 28)\n"
        "                ::UI.buttonClick(btn, function() {\n"
        "                    if (::m2ex_rearm_ui.executeUnitTransition(army, idx, tgt, cost)) {\n"
        "                        ::m2ex_rearm_ui.openForArmy(army, fac, turn)\n"
        "                    }\n"
        "                })\n"
        "                ::UI.addChild(win, btn)\n"
        "            }\n"
        "            foreach (rm in tr.rearms) {\n"
        "                local tgt = rm.target\n"
        "                local cost = rm.cost_gold\n"
        "                local idx = i\n"
        '                local lbl = "[Re-arm] -> " + tgt + " (" + cost + "g)"\n'
        "                local btn = ::UI.button(lbl, 480, 28)\n"
        "                ::UI.buttonClick(btn, function() {\n"
        "                    if (::m2ex_rearm_ui.executeUnitTransition(army, idx, tgt, cost)) {\n"
        "                        ::m2ex_rearm_ui.openForArmy(army, fac, turn)\n"
        "                    }\n"
        "                })\n"
        "                ::UI.addChild(win, btn)\n"
        "            }\n"
        "        }\n"
        '        if (!anyRow) ::UI.addChild(win, ::UI.text("No re-arm or upgrade transitions available for this army."))\n'
        "        return true\n"
        "    },\n"
        "}\n\n"
        "::m2ex_rearm_ui <- rearmUi\n"
        "return rearmUi\n"
    )


def render_hoi_choice_ui_module_nut(hoi_events: list[dict[str, Any]]) -> str:
    """Render `script/modules/m2ex_hoi_choice_ui.nut` for multi-option HOI-style horizontal row dialogs."""
    choice_map: dict[str, dict[str, Any]] = {}
    for ev in hoi_events:
        if not isinstance(ev, dict):
            continue
        opts = ev.get("options") or []
        if not opts:
            continue
        ev_id = str(ev.get("id") or "custom_event")
        choice_map[ev_id] = {
            "id": ev_id,
            "title": str(ev.get("title") or ev_id),
            "body": str(ev.get("body") or ""),
            "picture": str(ev.get("picture") or ""),
            "bg_tga": str(ev.get("bg_tga") or ""),
            "btn_bg_tga": str(ev.get("btn_bg_tga") or ""),
            "options": [
                {
                    "id": str(o.get("id") or f"opt_{i + 1}"),
                    "label": str(o.get("label") or f"Option {i + 1}"),
                    "effect_hint": str(o.get("effect_hint") or ""),
                }
                for i, o in enumerate(opts) if isinstance(o, dict)
            ],
        }
    return (
        "// Auto-loaded M2EX HOI Multi-Option Choice UI Module (script/modules/m2ex_hoi_choice_ui.nut)\n"
        "// Fixed-row horizontal button layout sharing bg_tga + btn_bg_tga across all events.\n\n"
        f"local HOI_CHOICE_UI_EVENTS = {_sq_literal(choice_map)}\n\n"
        "local hoiChoiceUi = {\n"
        "    EVENTS = HOI_CHOICE_UI_EVENTS,\n"
        "    LAYOUT = { width = 560, height = 460, row_height = 34, row_gap = 8, start_y = 260 },\n\n"
        "    function getDialogSpec(eventId) {\n"
        "        if (!(eventId in EVENTS)) return null\n"
        "        return EVENTS[eventId]\n"
        "    }\n\n"
        "    function selectOption(eventId, optionIdx, fac = null) {\n"
        "        if (!(eventId in EVENTS)) return false\n"
        "        local ev = EVENTS[eventId]\n"
        "        if (optionIdx < 0 || optionIdx >= ev.options.len()) return false\n"
        "        local opt = ev.options[optionIdx]\n"
        '        try { ::m2ex.log("[M2EX-HOI] Selected option " + eventId + ":" + opt.id) } catch (_e) {}\n'
        "        return true\n"
        "    }\n\n"
        "    activeWin = 0\n\n"
        "    function closeDialog() {\n"
        "        if (activeWin != 0) {\n"
        '            try { if ("UI" in getroottable() && ::UI != null) ::UI.destroy(activeWin) } catch (_e) {}\n'
        "            activeWin = 0\n"
        "        }\n"
        "    }\n\n"
        "    function openDialog(eventId, onSelect = null, fac = null) {\n"
        '        if (!("UI" in getroottable()) || ::UI == null) return false\n'
        "        local ev = getDialogSpec(eventId)\n"
        "        if (ev == null) return false\n"
        "        closeDialog()\n"
        "        local win = ::UI.modal(LAYOUT.width, LAYOUT.height)\n"
        "        activeWin = win\n"
        "        ::UI.windowOnClose(win, function() { ::m2ex_hoi_choice_ui.activeWin = 0 })\n"
        "        ::UI.addChild(win, ::UI.text(ev.title))\n"
        '        if (ev.body != "") ::UI.addChild(win, ::UI.text(ev.body))\n'
        "        foreach (idx, opt in ev.options) {\n"
        "            local oIdx = idx\n"
        "            local oObj = opt\n"
        '            local lbl = (opt.effect_hint != "") ? (opt.label + " - " + opt.effect_hint) : opt.label\n'
        "            local btn = ::UI.button(lbl, LAYOUT.width - 40, LAYOUT.row_height)\n"
        "            ::UI.buttonClick(btn, function() {\n"
        "                ::m2ex_hoi_choice_ui.selectOption(eventId, oIdx, fac)\n"
        "                ::m2ex_hoi_choice_ui.closeDialog()\n"
        "                if (onSelect != null) onSelect(oIdx, oObj)\n"
        "            })\n"
        "            ::UI.addChild(win, btn)\n"
        "        }\n"
        "        return true\n"
        "    }\n"
        "}\n\n"
        "::m2ex_hoi_choice_ui <- hoiChoiceUi\n"
        "return hoiChoiceUi\n"
    )


def emit_campaign_squirrel_modules(
    out_dir: str | Path,
    *,
    reincarnation_rules: list[dict[str, Any]] | None = None,
    mongol_invasion: dict[str, Any] | None = None,
    ai_refit_chains: dict[str, list[str]] | None = None,
    hoi_events: list[dict[str, Any]] | None = None,
    include_player_actions: bool = False,
    rearm_chains: dict[str, list[str]] | None = None,
    upgrade_chains: dict[str, list[dict[str, Any]]] | None = None,
) -> list[str]:
    """Write selected campaign gameplay `.nut` modules under `script/modules/`."""
    out_path = Path(out_dir)
    mod_dir = out_path / "script" / "modules"
    mod_dir.mkdir(parents=True, exist_ok=True)
    written: list[str] = []

    if reincarnation_rules:
        p = mod_dir / "m2ex_reincarnation.nut"
        p.write_bytes(render_reincarnation_module_nut(reincarnation_rules).encode("utf-8"))
        written.append(str(p))

    if mongol_invasion:
        p = mod_dir / "m2ex_mongol_invasion.nut"
        p.write_bytes(render_mongol_invasion_module_nut(mongol_invasion).encode("utf-8"))
        written.append(str(p))

    if ai_refit_chains:
        p = mod_dir / "m2ex_ai_refit_rotation.nut"
        p.write_bytes(render_ai_refit_rotation_module_nut(ai_refit_chains).encode("utf-8"))
        written.append(str(p))

    if hoi_events:
        p = mod_dir / "m2ex_events.nut"
        p.write_bytes(render_hoi_events_module_nut(hoi_events).encode("utf-8"))
        written.append(str(p))
        if any(isinstance(e, dict) and (e.get("options") or []) for e in hoi_events):
            p_ui = mod_dir / "m2ex_hoi_choice_ui.nut"
            p_ui.write_bytes(render_hoi_choice_ui_module_nut(hoi_events).encode("utf-8"))
            written.append(str(p_ui))

    if include_player_actions:
        p = mod_dir / "m2ex_player_actions.nut"
        p.write_bytes(render_player_actions_module_nut().encode("utf-8"))
        written.append(str(p))

    if rearm_chains or upgrade_chains:
        p = mod_dir / "m2ex_rearm_ui.nut"
        p.write_bytes(render_rearm_upgrade_module_nut(rearm_chains, upgrade_chains).encode("utf-8"))
        written.append(str(p))

    return written
