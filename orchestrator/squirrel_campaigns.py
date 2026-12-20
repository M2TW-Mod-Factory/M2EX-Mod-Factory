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
    """Render `script/modules/m2ex_ai_refit_rotation.nut` for AI settlement garrison refit & Re-arm."""
    return (
        "// Auto-loaded M2EX AI Refit Rotation Module (script/modules/m2ex_ai_refit_rotation.nut)\n"
        'local logi = require("lib/m2ex_logistics_runtime")\n'
        f"local CHAINS = {_sq_literal(refit_chains)}\n\n"
        "local function _scoreCandidate(rm, uCount, rangedCnt, cavCnt) {\n"
        "    if (!rm.ready) return -1\n"
        "    local score = 10\n"
        '    local kind = ("kind" in rm) ? rm.kind : "rearm"\n'
        '    if (kind == "rearm_ennoble" || kind == "rearm_order") score += 25\n'
        '    else if (kind == "rearm_armour") score += 15\n'
        "    local tgtType = ::units.get(rm.target)\n"
        "    if (tgtType != null) {\n"
        "        local isCav = (tgtType.mount != null)\n"
        "        local isRanged = tgtType.isMissile(0)\n"
        "        if (isCav && cavCnt * 4 < uCount) score += 20\n"
        "        else if (isRanged && !isCav && rangedCnt * 3 < uCount) score += 18\n"
        "    }\n"
        "    return score\n"
        "}\n\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        '    local fac = ("faction" in e) ? e.faction : null\n'
        '    local turn = ("turn" in e) ? e.turn : 0\n'
        "    if (fac == null || !fac.valid || fac.isPlayerControlled != 0) return\n"
        '    local hasRearmUi = ("m2ex_rearm_ui" in getroottable() && ::m2ex_rearm_ui != null)\n'
        "    local sCount = fac.settlementCount\n"
        "    for (local i = 0; i < sCount; i++) {\n"
        "        local sett = fac.settlement(i)\n"
        "        if (sett == null || !sett.valid) continue\n"
        "        local army = sett.army\n"
        "        if (army == null || !army.valid) continue\n"
        "        if (army.unitCount >= 2) army.mergeUnits()\n"
        "        local uCount = army.unitCount\n"
        "        local rangedCnt = 0\n"
        "        local cavCnt = 0\n"
        "        for (local k = 0; k < uCount; k++) {\n"
        "            local uk = army.unit(k)\n"
        "            if (uk == null || !uk.valid || uk.type == null) continue\n"
        "            if (uk.type.mount != null) cavCnt += 1\n"
        "            else if (uk.type.isMissile(0)) rangedCnt += 1\n"
        "        }\n"
        "        local converted = 0\n"
        "        for (local j = 0; j < uCount; j++) {\n"
        "            if (converted >= 2) break\n"
        "            local u = army.unit(j)\n"
        "            if (u == null || !u.valid || u.isGeneralUnit || u.type == null) continue\n"
        "            logi.attemptEquipmentUpgrade(u, null, true, true)\n"
        "            local tName = u.type.name\n"
        "            if (hasRearmUi) {\n"
        "                local tr = ::m2ex_rearm_ui.getUnitTransitions(tName, fac, turn, army)\n"
        "                local bestRm = null\n"
        "                local bestScore = -1\n"
        "                foreach (rm in tr.rearms) {\n"
        "                    local sc = _scoreCandidate(rm, uCount, rangedCnt, cavCnt)\n"
        "                    if (sc > bestScore) { bestScore = sc; bestRm = rm }\n"
        "                }\n"
        "                if (bestRm != null) {\n"
        "                    if (::m2ex_rearm_ui.executeUnitTransition(army, j, bestRm.target, bestRm.cost_gold, bestRm.goods_cost, bestRm.xp_drop, bestRm.required_tech, bestRm.required_invention, bestRm.requires_buildings, bestRm.requires_leader)) {\n"
        "                        converted += 1\n"
        "                        continue\n"
        "                    }\n"
        "                }\n"
        "            }\n"
        "            if (tName in CHAINS && CHAINS[tName].len() > 0) {\n"
        "                local nextEdu = CHAINS[tName][0]\n"
        "                local res = logi.attemptUnitRefit(u, nextEdu, null, true)\n"
        "                if (res.ok) { converted += 1 }\n"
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
    rearm_edges: list[dict[str, Any]] | None = None,
    rearm_policy: dict[str, Any] | None = None,
) -> str:
    """Render `script/modules/m2ex_rearm_ui.nut` for in-game 'current -> next' Re-arm & Upgrade."""
    rearms = dict(rearm_chains or {})
    upgrades = dict(upgrade_chains or {})
    policy = dict(rearm_policy or {})
    nobility_only_factions = {str(f).strip(): True for f in (policy.get("nobility_only_general_factions") or []) if str(f).strip()}
    noble_units = {str(u).strip(): True for u in (policy.get("noble_unit_names") or []) if str(u).strip()}
    bodyguard_map = {str(k).strip(): str(v).strip() for k, v in (policy.get("general_bodyguard_map") or {}).items() if str(k).strip() and str(v).strip()}
    reform_inv = str(policy.get("reform_invention") or "inv_centralized_standing_army").strip()
    promote_cost = int(policy.get("promote_cost_gold") or 600)
    edge_map: dict[str, list[dict[str, Any]]] = {}
    for e in rearm_edges or []:
        if not isinstance(e, dict):
            continue
        src = str(e.get("from") or "").strip()
        dst = str(e.get("to") or "").strip()
        if not src or not dst or src == dst:
            continue
        edge_map.setdefault(src, []).append(
            {
                "target": dst,
                "kind": str(e.get("kind") or "rearm"),
                "cost_gold": int(e.get("cost_gold") or 300),
                "xp_drop": int(e.get("xp_drop") or 0),
                "required_tech": dict(e.get("required_tech") or {}),
                "required_invention": str(e.get("required_invention") or "").strip(),
                "requires_buildings": [str(b).strip() for b in (e.get("requires_buildings") or []) if str(b).strip()],
                "requires_leader": bool(e.get("requires_leader")),
                "goods_cost": dict(e.get("goods_cost") or {"supply": 4}),
            }
        )
    return (
        "// Auto-loaded M2EX In-Game Re-arm & Upgrade Module (script/modules/m2ex_rearm_ui.nut)\n"
        "// Uses UNIT::retype (u.type = targetType), ::m2ex_tech gates, and ::m2ex_logistics goods.\n\n"
        f"local REARM_CHAINS = {_sq_literal(rearms)}\n"
        f"local REARM_EDGES = {_sq_literal(edge_map)}\n"
        f"local UPGRADE_CHAINS = {_sq_literal(upgrades)}\n"
        f"local NOBILITY_ONLY_GENERAL_FACTIONS = {_sq_literal(nobility_only_factions)}\n"
        f"local NOBLE_UNITS = {_sq_literal(noble_units)}\n"
        f"local GENERAL_BODYGUARD_MAP = {_sq_literal(bodyguard_map)}\n"
        f"local REFORM_INVENTION = {_sq_literal(reform_inv)}\n"
        f"local PROMOTE_COST_GOLD = {promote_cost}\n\n"
        "local rearmUi = {\n"
        "    REARM_CHAINS = REARM_CHAINS,\n"
        "    REARM_EDGES = REARM_EDGES,\n"
        "    UPGRADE_CHAINS = UPGRADE_CHAINS,\n\n"
        "    function _isRoyaltyChar(ch) {\n"
        "        if (ch == null || !ch.valid) return false\n"
        "        local rec = ch.record\n"
        "        if (rec == null || !rec.valid) return false\n"
        "        return (rec.isLeader() || rec.isHeir())\n"
        "    },\n\n"
        "    function _stackHasRoyalty(stk) {\n"
        "        if (stk == null || !stk.valid) return false\n"
        "        if (::m2ex_rearm_ui._isRoyaltyChar(stk.leader)) return true\n"
        "        local cCount = stk.characterCount\n"
        "        for (local ci = 0; ci < cCount; ci++) {\n"
        "            if (::m2ex_rearm_ui._isRoyaltyChar(stk.character(ci))) return true\n"
        "        }\n"
        "        return false\n"
        "    },\n\n"
        "    function _hasRoyaltyPresent(army) {\n"
        "        if (army == null || !army.valid) return false\n"
        "        if (::m2ex_rearm_ui._stackHasRoyalty(army)) return true\n"
        "        local sett = army.inSettlement()\n"
        "        if (sett != null && sett.valid) {\n"
        "            if (::m2ex_rearm_ui._stackHasRoyalty(sett.army)) return true\n"
        "            local scCount = sett.characterCount\n"
        "            for (local sci = 0; sci < scCount; sci++) {\n"
        "                if (::m2ex_rearm_ui._isRoyaltyChar(sett.character(sci))) return true\n"
        "            }\n"
        "            local fac = army.faction\n"
        "            if (fac != null && fac.valid) {\n"
        "                foreach (rec in [fac.leader, fac.heir]) {\n"
        "                    if (rec != null && rec.valid && rec.character != null && rec.character.valid) {\n"
        "                        local rch = rec.character\n"
        "                        if (rch.x == sett.tileX && rch.y == sett.tileY) return true\n"
        "                    }\n"
        "                }\n"
        "            }\n"
        "        }\n"
        "        return false\n"
        "    },\n\n"
        "    function _checkUnlock(fac, reqTech, reqInv, army = null, reqBlds = null, reqLeader = false) {\n"
        "        if (fac == null || !fac.valid) return { ok = false, reason = \"invalid_faction\" }\n"
        "        if (reqLeader && !::m2ex_rearm_ui._hasRoyaltyPresent(army)) {\n"
        '            return { ok = false, reason = "requires_king_or_heir" }\n'
        "        }\n"
        "        if (reqBlds != null && reqBlds.len() > 0) {\n"
        "            local sett = (army != null && army.valid) ? army.inSettlement() : null\n"
        '            if (sett == null || !sett.valid) return { ok = false, reason = "requires_settlement" }\n'
        "            foreach (bLvl in reqBlds) {\n"
        "                if (!sett.hasBuildingLevel(bLvl, false)) {\n"
        '                    return { ok = false, reason = "missing_building:" + bLvl }\n'
        "                }\n"
        "            }\n"
        "        }\n"
        '        if ("m2ex_tech" in getroottable() && ::m2ex_tech != null) {\n'
        "            return ::m2ex_tech.canUnlockTransition(fac.name, reqTech, reqInv)\n"
        "        }\n"
        '        return { ok = true, reason = "ok" }\n'
        "    },\n\n"
        "    function getUnitTransitions(unitName, fac, turn, army = null) {\n"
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
        "                    goods_cost = null,\n"
        "                    xp_drop = 0,\n"
        "                    required_tech = null,\n"
        '                    required_invention = "",\n'
        "                    standardized = standardized,\n"
        "                    ready = canAfford,\n"
        '                    lock_reason = canAfford ? "ok" : "insufficient_gold",\n'
        '                    mode = standardized ? "standard_upgrade" : "manual_elite_upgrade",\n'
        "                })\n"
        "            }\n"
        "        }\n"
        "        local seenRearm = {}\n"
        "        if (unitName in REARM_EDGES) {\n"
        "            foreach (ed in REARM_EDGES[unitName]) {\n"
        "                local tgt = ed.target\n"
        "                seenRearm[tgt] <- true\n"
        "                local cost = ed.cost_gold\n"
        "                local unlock = ::m2ex_rearm_ui._checkUnlock(fac, ed.required_tech, ed.required_invention, army, ed.requires_buildings, ed.requires_leader)\n"
        "                local canGold = (fac != null && fac.valid && fac.money >= cost)\n"
        "                local canGoods = true\n"
        '                if (ed.goods_cost != null && army != null && army.valid && army.inSettlement() != null && "m2ex_logistics" in getroottable() && ::m2ex_logistics != null && "getSettlementStock" in ::m2ex_logistics) {\n'
        "                    local sStock = ::m2ex_logistics.getSettlementStock(army.inSettlement().name)\n"
        "                    if (sStock != null) {\n"
        "                        foreach (gName, gAmt in ed.goods_cost) {\n"
        "                            local curAmt = (gName in sStock) ? sStock[gName].tofloat() : 0.0\n"
        "                            if (curAmt < gAmt.tofloat()) { canGoods = false; break }\n"
        "                        }\n"
        "                    }\n"
        "                }\n"
        "                res.rearms.append({\n"
        "                    target = tgt,\n"
        "                    kind = ed.kind,\n"
        "                    cost_gold = cost,\n"
        "                    goods_cost = ed.goods_cost,\n"
        "                    xp_drop = ed.xp_drop,\n"
        "                    required_tech = ed.required_tech,\n"
        "                    required_invention = ed.required_invention,\n"
        "                    requires_buildings = ed.requires_buildings,\n"
        "                    requires_leader = ed.requires_leader,\n"
        "                    ready = (unlock.ok && canGold && canGoods),\n"
        '                    lock_reason = !unlock.ok ? unlock.reason : (!canGold ? "insufficient_gold" : (canGoods ? "ok" : "insufficient_goods")),\n'
        '                    mode = ed.kind,\n'
        "                })\n"
        "            }\n"
        "        }\n"
        "        if (unitName in REARM_CHAINS) {\n"
        "            foreach (tgt in REARM_CHAINS[unitName]) {\n"
        "                if (tgt in seenRearm) continue\n"
        "                local cost = 300\n"
        "                local canAfford = (fac != null && fac.valid && fac.money >= cost)\n"
        "                res.rearms.append({\n"
        "                    target = tgt,\n"
        '                    kind = "rearm",\n'
        "                    cost_gold = cost,\n"
        "                    goods_cost = null,\n"
        "                    xp_drop = 0,\n"
        "                    required_tech = null,\n"
        '                    required_invention = "",\n'
        "                    requires_buildings = null,\n"
        "                    requires_leader = false,\n"
        "                    ready = canAfford,\n"
        '                    lock_reason = canAfford ? "ok" : "insufficient_gold",\n'
        '                    mode = "rearm",\n'
        "                })\n"
        "            }\n"
        "        }\n"
        "        return res\n"
        "    },\n\n"
        "    lastStatus = \"Ready\",\n\n"
        "    function executeUnitTransition(army, unitIdx, targetTypeName, costGold, goodsCost = null, xpDrop = 0, reqTech = null, reqInv = \"\", reqBlds = null, reqLeader = false) {\n"
        '        if (army == null || !army.valid) { ::m2ex_rearm_ui.lastStatus = "Invalid army"; return false }\n'
        "        local fac = army.faction\n"
        '        if (fac == null || !fac.valid || fac.money < costGold) { ::m2ex_rearm_ui.lastStatus = "Not enough gold (" + costGold + "g)"; return false }\n'
        '        if (unitIdx < 0 || unitIdx >= army.unitCount) { ::m2ex_rearm_ui.lastStatus = "Invalid unit index"; return false }\n'
        "        local u = army.unit(unitIdx)\n"
        '        if (u == null || !u.valid) { ::m2ex_rearm_ui.lastStatus = "Invalid unit"; return false }\n'
        '        if (u.isGeneralUnit) { ::m2ex_rearm_ui.lastStatus = "Cannot rearm general bodyguard"; return false }\n'
        '        if (u.index in ::m2ex_rearm_ui.rearmedThisTurn) { ::m2ex_rearm_ui.lastStatus = "Already rearmed this turn"; return false }\n'
        '        if (army.inSettlement() == null) { ::m2ex_rearm_ui.lastStatus = "Must be inside a settlement"; return false }\n'
        "        local unlock = ::m2ex_rearm_ui._checkUnlock(fac, reqTech, reqInv, army, reqBlds, reqLeader)\n"
        '        if (!unlock.ok) { ::m2ex_rearm_ui.lastStatus = "Locked: " + unlock.reason; return false }\n'
        "        local targetType = ::units.get(targetTypeName)\n"
        '        if (targetType == null) { ::m2ex_rearm_ui.lastStatus = "Unknown unit: " + targetTypeName; return false }\n'
        '        if ("m2ex_logistics" in getroottable() && ::m2ex_logistics != null && "attemptUnitRefit" in ::m2ex_logistics) {\n'
        "            local refitRes = ::m2ex_logistics.attemptUnitRefit(u, targetTypeName, goodsCost, (xpDrop > 0))\n"
        "            if (!refitRes.ok) {\n"
        '                ::m2ex_rearm_ui.lastStatus = "Logistics failed: " + refitRes.code\n'
        '                println("[M2EX-Rearm] Failed: " + refitRes.code)\n'
        "                return false\n"
        "            }\n"
        "            fac.money = fac.money - costGold\n"
        "            ::m2ex_rearm_ui.rearmedThisTurn[u.index] <- true\n"
        '            ::m2ex_rearm_ui.lastStatus = "Rearmed -> " + targetTypeName\n'
        '            println("[M2EX-Rearm] Retyped unit to " + targetTypeName + " via logistics (cost=" + costGold + ")")\n'
        "            return true\n"
        "        }\n"
        "        local oldExp = u.experience\n"
        "        u.type = targetType\n"
        "        if (xpDrop > 0 && oldExp > 0) {\n"
        "            local nextExp = oldExp - xpDrop\n"
        "            u.experience = (nextExp >= 0) ? nextExp : 0\n"
        "        }\n"
        "        fac.money = fac.money - costGold\n"
        "        ::m2ex_rearm_ui.rearmedThisTurn[u.index] <- true\n"
        '        ::m2ex_rearm_ui.lastStatus = "Rearmed -> " + targetTypeName\n'
        '        println("[M2EX-Rearm] Retyped unit to " + targetTypeName + " (cost=" + costGold + ")")\n'
        "        return true\n"
        "    },\n\n"
        "    function canPromoteToGeneral(army, unitIdx) {\n"
        "        if (army == null || !army.valid) return { ok = false, reason = \"invalid_army\" }\n"
        "        local fac = army.faction\n"
        '        if (fac == null || !fac.valid) return { ok = false, reason = "invalid_faction" }\n'
        '        if (!::m2ex_rearm_ui._hasRoyaltyPresent(army)) return { ok = false, reason = "requires_king_or_heir" }\n'
        "        if (unitIdx < 0 || unitIdx >= army.unitCount) return { ok = false, reason = \"invalid_unit\" }\n"
        "        local u = army.unit(unitIdx)\n"
        '        if (u == null || !u.valid || u.type == null || u.isGeneralUnit) return { ok = false, reason = "already_general" }\n'
        "        local facName = fac.name\n"
        "        local reformed = false\n"
        '        if ("m2ex_tech" in getroottable() && ::m2ex_tech != null && REFORM_INVENTION != "") {\n'
        "            reformed = ::m2ex_tech.hasInvention(facName, REFORM_INVENTION)\n"
        "        }\n"
        "        if ((facName in NOBILITY_ONLY_GENERAL_FACTIONS) && !reformed) {\n"
        "            if (!(u.type.name in NOBLE_UNITS)) {\n"
        '                return { ok = false, reason = "requires_noble_before_reform" }\n'
        "            }\n"
        "        }\n"
        '        if (fac.money < PROMOTE_COST_GOLD) return { ok = false, reason = "insufficient_gold" }\n'
        '        return { ok = true, reason = "ok" }\n'
        "    },\n\n"
        "    function promoteToGeneral(army, unitIdx) {\n"
        "        local chk = ::m2ex_rearm_ui.canPromoteToGeneral(army, unitIdx)\n"
        '        if (!chk.ok) { ::m2ex_rearm_ui.lastStatus = "Promote locked: " + chk.reason; return false }\n'
        "        local fac = army.faction\n"
        "        local sett = army.inSettlement()\n"
        '        if (sett == null || !sett.valid) { ::m2ex_rearm_ui.lastStatus = "Must be inside a settlement"; return false }\n'
        "        local u = army.unit(unitIdx)\n"
        "        local uExp = u.experience\n"
        "        local uWpn = u.weaponLevel\n"
        "        local uArm = u.armourLevel\n"
        '        local ch = fac.createCharacter("named character", 25, "Captain", "Promoted", -1, "", sett.tileX, sett.tileY)\n'
        '        if (ch == null || !ch.valid) { ::m2ex_rearm_ui.lastStatus = "createCharacter failed"; println("[M2EX-Rearm] promoteToGeneral: createCharacter failed"); return false }\n'
        "        if (!ch.setBodyguard(u)) {\n"
        '            ::m2ex_rearm_ui.lastStatus = "setBodyguard failed"\n'
        '            println("[M2EX-Rearm] promoteToGeneral: setBodyguard failed")\n'
        "            return false\n"
        "        }\n"
        '        local bgName = (fac.name in GENERAL_BODYGUARD_MAP) ? GENERAL_BODYGUARD_MAP[fac.name] : ""\n'
        '        if (bgName != "" && ::units.get(bgName) != null) {\n'
        "            ch.swapBodyguard(bgName, uExp, uWpn, uArm)\n"
        "        }\n"
        "        fac.money = fac.money - PROMOTE_COST_GOLD\n"
        '        ::m2ex_rearm_ui.lastStatus = "Promoted to General"\n'
        '        println("[M2EX-Rearm] Promoted unit to General (cost=" + PROMOTE_COST_GOLD + ")")\n'
        "        return true\n"
        "    },\n\n"
        "    rearmedThisTurn = {},\n"
        "    activeWin = 0,\n"
        "    activeNeedsRefresh = false,\n"
        "    activeArmy = null,\n"
        "    activeFac = null,\n"
        "    activeTurn = 0,\n\n"
        "    function closePanel() {\n"
        "        if (::m2ex_rearm_ui.activeWin != 0) {\n"
        '            try { if ("UI" in getroottable() && ::UI != null) ::UI.destroy(::m2ex_rearm_ui.activeWin) } catch (_e) {}\n'
        "            ::m2ex_rearm_ui.activeWin = 0\n"
        "        }\n"
        "    },\n\n"
        "    function openForArmy(army, fac, turn) {\n"
        '        if (!("UI" in getroottable()) || ::UI == null) return false\n'
        "        if (army == null || !army.valid) return false\n"
        "        ::m2ex_rearm_ui.closePanel()\n"
        "        ::m2ex_rearm_ui.activeArmy = army\n"
        "        ::m2ex_rearm_ui.activeFac = fac\n"
        "        ::m2ex_rearm_ui.activeTurn = turn\n"
        "        ::UI.pushStyle({\n"
        "            [::UI.Surface.window] = [24, 28, 36, 238],\n"
        "            [::UI.Surface.button] = [48, 64, 88, 255],\n"
        "            [::UI.Colour.text] = [235, 228, 210, 255],\n"
        "            [::UI.Metric.rounding] = 6,\n"
        "        })\n"
        '        local win = ::UI.window("Unit Re-arm & Upgrade##rearm_panel", 560, 480, 120, 90, [::UI.WindowFlag.closable, ::UI.WindowFlag.stackVertical])\n'
        "        ::m2ex_rearm_ui.activeWin = win\n"
        "        ::UI.windowOnClose(win, function() { ::m2ex_rearm_ui.activeWin = 0 })\n"
        '        ::UI.addChild(win, ::UI.label("Status: " + ::m2ex_rearm_ui.lastStatus + "##status", 520, 22))\n'
        "        if (army.inSettlement() == null) {\n"
        '            ::UI.addChild(win, ::UI.label("Army must garrison a settlement to Re-arm.##no_sett", 520, 22))\n'
        "            ::UI.popStyle()\n"
        "            return true\n"
        "        }\n"
        "        local anyRow = false\n"
        "        local uCount = army.unitCount\n"
        "        for (local i = 0; i < uCount; i++) {\n"
        "            local u = army.unit(i)\n"
        "            if (u == null || !u.valid || u.type == null || u.isGeneralUnit) continue\n"
        "            local tr = ::m2ex_rearm_ui.getUnitTransitions(u.type.name, fac, turn, army)\n"
        "            local prChk = ::m2ex_rearm_ui.canPromoteToGeneral(army, i)\n"
        '            local showPromote = (prChk.reason != "already_general" && prChk.reason != "invalid_army" && prChk.reason != "invalid_faction" && prChk.reason != "invalid_unit")\n'
        "            if (tr.upgrades.len() == 0 && tr.rearms.len() == 0 && !showPromote) continue\n"
        "            anyRow = true\n"
        "            local alreadyDone = (u.index in ::m2ex_rearm_ui.rearmedThisTurn)\n"
        '            ::UI.addChild(win, ::UI.label("[" + (i + 1) + "] " + u.type.name + "##hdr_" + i, 520, 22))\n'
        "            local upIdx = 0\n"
        "            foreach (up in tr.upgrades) {\n"
        "                local tgt = up.target\n"
        "                local cost = up.cost_gold\n"
        "                local idx = i\n"
        "                local uReady = up.ready && !alreadyDone\n"
        '                local uReason = alreadyDone ? "rearmed_this_turn" : up.lock_reason\n'
        '                local uTag = uReady ? "[Upgrade]" : ("[Locked:" + uReason + "]")\n'
        '                local lbl = uTag + " -> " + tgt + " (" + cost + "g)##up_" + i + "_" + upIdx\n'
        "                upIdx += 1\n"
        "                local btn = ::UI.button(lbl, 520, 28)\n"
        "                if (uReady) {\n"
        "                    ::UI.buttonClick(btn, function() {\n"
        "                        ::m2ex_rearm_ui.executeUnitTransition(army, idx, tgt, cost)\n"
        "                        ::m2ex_rearm_ui.activeNeedsRefresh = true\n"
        "                    })\n"
        "                } else {\n"
        "                    ::UI.setEnabled(btn, false)\n"
        "                }\n"
        "                ::UI.addChild(win, btn)\n"
        "            }\n"
        "            local rmIdx = 0\n"
        "            foreach (rm in tr.rearms) {\n"
        "                local tgt = rm.target\n"
        "                local cost = rm.cost_gold\n"
        "                local gCost = rm.goods_cost\n"
        "                local xpD = rm.xp_drop\n"
        "                local rTech = rm.required_tech\n"
        "                local rInv = rm.required_invention\n"
        "                local rBlds = rm.requires_buildings\n"
        "                local rLeader = rm.requires_leader\n"
        "                local idx = i\n"
        "                local rReady = rm.ready && !alreadyDone\n"
        '                local rReason = alreadyDone ? "rearmed_this_turn" : rm.lock_reason\n'
        '                local tag = rReady ? "[Re-arm]" : ("[Locked:" + rReason + "]")\n'
        '                local lbl = tag + " -> " + tgt + " (" + cost + "g)##rm_" + i + "_" + rmIdx\n'
        "                rmIdx += 1\n"
        "                local btn = ::UI.button(lbl, 520, 28)\n"
        "                if (rReady) {\n"
        "                    ::UI.buttonClick(btn, function() {\n"
        "                        ::m2ex_rearm_ui.executeUnitTransition(army, idx, tgt, cost, gCost, xpD, rTech, rInv, rBlds, rLeader)\n"
        "                        ::m2ex_rearm_ui.activeNeedsRefresh = true\n"
        "                    })\n"
        "                } else {\n"
        "                    ::UI.setEnabled(btn, false)\n"
        "                }\n"
        "                ::UI.addChild(win, btn)\n"
        "            }\n"
        "            if (showPromote) {\n"
        "                local idx = i\n"
        '                local pTag = prChk.ok ? "[Promote General]" : ("[General Locked:" + prChk.reason + "]")\n'
        '                local pLbl = pTag + " (" + PROMOTE_COST_GOLD + "g)##gen_" + i\n'
        "                local pBtn = ::UI.button(pLbl, 520, 28)\n"
        "                if (prChk.ok) {\n"
        "                    ::UI.buttonClick(pBtn, function() {\n"
        "                        ::m2ex_rearm_ui.promoteToGeneral(army, idx)\n"
        "                        ::m2ex_rearm_ui.activeNeedsRefresh = true\n"
        "                    })\n"
        "                } else {\n"
        "                    ::UI.setEnabled(pBtn, false)\n"
        "                }\n"
        "                ::UI.addChild(win, pBtn)\n"
        "            }\n"
        "        }\n"
        '        if (!anyRow) ::UI.addChild(win, ::UI.label("No re-arm or upgrade transitions available for this army.##none", 520, 22))\n'
        "        ::UI.popStyle()\n"
        "        return true\n"
        "    },\n\n"
        "    function openForSelected(turn = 0) {\n"
        '        if (!("ui" in getroottable()) || ::ui == null) return false\n'
        "        local cm = ::ui.cardManager()\n"
        "        if (cm == null) return false\n"
        "        local army = null\n"
        "        if (cm.selectedUnitCount > 0) {\n"
        "            local su = cm.selectedUnit(0)\n"
        "            if (su != null && su.valid) army = su.army\n"
        "        }\n"
        "        if (army == null && cm.selectedSettlement != null && cm.selectedSettlement.valid) {\n"
        "            army = cm.selectedSettlement.army\n"
        "        }\n"
        "        if (army == null || !army.valid) return false\n"
        "        return ::m2ex_rearm_ui.openForArmy(army, army.faction, turn)\n"
        "    },\n\n"
        "    scrollWin = 0,\n"
        "    scrollUnitIdx = -1,\n"
        '    scrollUnitType = "",\n'
        "    scrollInSett = false,\n"
        "    scrollNeedsRefresh = false,\n"
        "    scrollFrameHookId = 0,\n"
        "    treeWin = 0,\n"
        "    treeNeedsRefresh = false,\n"
        "    treeArmy = null,\n"
        "    treeUnitIdx = -1,\n"
        "    treeFac = null,\n"
        "    treeTurn = 0,\n\n"
        "    function closeTreeModal() {\n"
        "        if (::m2ex_rearm_ui.treeWin != 0) {\n"
        '            try { if ("UI" in getroottable() && ::UI != null) ::UI.destroy(::m2ex_rearm_ui.treeWin) } catch (_e) {}\n'
        "            ::m2ex_rearm_ui.treeWin = 0\n"
        "        }\n"
        "    },\n\n"
        "    function _shortName(txt, maxLen = 22) {\n"
        '        if (txt == null) return ""\n'
        "        local s = txt.tostring()\n"
        "        if (s.len() <= maxLen) return s\n"
        '        return s.slice(0, maxLen - 2) + ".."\n'
        "    },\n\n"
        "    function _formatGoods(gCost) {\n"
        '        if (gCost == null || typeof gCost != "table") return ""\n'
        '        local out = ""\n'
        "        foreach (k, v in gCost) {\n"
        '            if (out != "") out += " "\n'
        '            out += k + ":" + v\n'
        "        }\n"
        "        return out\n"
        "    },\n\n"
        "    function _drawArrowLine(x0, y0, x1, y1, r, g, b, a, bidir = false) {\n"
        "        ::UI.drawLine(x0, y0, x1, y1, 2, r, g, b, a)\n"
        "        local ah = 6\n"
        "        local aw = 5\n"
        "        ::UI.drawTriangle(x1, y1, x1 - ah, y1 - aw, x1 - ah, y1 + aw, r, g, b, a)\n"
        "        if (bidir) {\n"
        "            ::UI.drawTriangle(x0, y0, x0 + ah, y0 - aw, x0 + ah, y0 + aw, r, g, b, a)\n"
        "        }\n"
        "    },\n\n"
        "    function openTreeForUnit(army, unitIdx, fac, turn = 0) {\n"
        '        if (!("UI" in getroottable()) || ::UI == null) return false\n'
        "        if (army == null || !army.valid || unitIdx < 0 || unitIdx >= army.unitCount) return false\n"
        "        local unit = army.unit(unitIdx)\n"
        "        if (unit == null || !unit.valid || unit.type == null) return false\n"
        "        ::m2ex_rearm_ui.closeTreeModal()\n"
        "        ::m2ex_rearm_ui.treeArmy = army\n"
        "        ::m2ex_rearm_ui.treeUnitIdx = unitIdx\n"
        "        ::m2ex_rearm_ui.treeFac = fac\n"
        "        ::m2ex_rearm_ui.treeTurn = turn\n"
        "        local uType = unit.type.name\n"
        "        local tr = ::m2ex_rearm_ui.getUnitTransitions(uType, fac, turn, army)\n"
        "        local alreadyDone = (unit.index in ::m2ex_rearm_ui.rearmedThisTurn)\n"
        "        local nodes = []\n"
        "        foreach (up in tr.upgrades) {\n"
        "            nodes.append({\n"
        "                target = up.target,\n"
        '                kind = "upgrade",\n'
        "                cost_gold = up.cost_gold,\n"
        "                goods_cost = null,\n"
        "                xp_drop = 0,\n"
        "                required_tech = null,\n"
        '                required_invention = "",\n'
        "                requires_buildings = null,\n"
        "                requires_leader = false,\n"
        "                ready = up.ready && !alreadyDone,\n"
        '                lock_reason = alreadyDone ? "rearmed_this_turn" : up.lock_reason,\n'
        "            })\n"
        "        }\n"
        "        foreach (rm in tr.rearms) {\n"
        "            nodes.append({\n"
        "                target = rm.target,\n"
        "                kind = rm.kind,\n"
        "                cost_gold = rm.cost_gold,\n"
        "                goods_cost = rm.goods_cost,\n"
        "                xp_drop = rm.xp_drop,\n"
        "                required_tech = rm.required_tech,\n"
        "                required_invention = rm.required_invention,\n"
        "                requires_buildings = rm.requires_buildings,\n"
        "                requires_leader = rm.requires_leader,\n"
        "                ready = rm.ready && !alreadyDone,\n"
        '                lock_reason = alreadyDone ? "rearmed_this_turn" : rm.lock_reason,\n'
        "            })\n"
        "        }\n"
        "        local nextTierMap = {}\n"
        "        foreach (nd in nodes) {\n"
        "            local sub = []\n"
        "            local seenSub = {}\n"
        "            if (nd.target in UPGRADE_CHAINS) {\n"
        "                foreach (u2 in UPGRADE_CHAINS[nd.target]) {\n"
        "                    if (!(u2.target in seenSub)) { seenSub[u2.target] <- true; sub.append(u2.target) }\n"
        "                }\n"
        "            }\n"
        "            if (nd.target in REARM_CHAINS) {\n"
        "                foreach (r2 in REARM_CHAINS[nd.target]) {\n"
        "                    if (r2 != uType && !(r2 in seenSub)) { seenSub[r2] <- true; sub.append(r2) }\n"
        "                }\n"
        "            }\n"
        "            nextTierMap[nd.target] <- sub\n"
        "        }\n"
        "        local sz = ::UI.screenSize()\n"
        "        local winW = 760\n"
        "        local winH = 440\n"
        "        local wx = (sz != null && sz.len() >= 2) ? ((sz[0] - winW) / 2) : 180\n"
        "        local wy = (sz != null && sz.len() >= 2) ? ((sz[1] - winH) / 2) : 120\n"
        "        ::UI.pushStyle({\n"
        "            [::UI.Surface.window] = [20, 18, 15, 245],\n"
        "            [::UI.Surface.button] = [102, 78, 36, 250],\n"
        "            [::UI.Colour.text] = [242, 232, 200, 255],\n"
        "            [::UI.Metric.rounding] = 8,\n"
        "        })\n"
        '        local win = ::UI.window("Re-arm Tree - " + uType + "##rearm_tree_win", winW, winH, wx, wy, [::UI.WindowFlag.closable])\n'
        "        ::m2ex_rearm_ui.treeWin = win\n"
        "        ::UI.windowOnClose(win, function() { ::m2ex_rearm_ui.treeWin = 0 })\n"
        "        local goldVal = (fac != null && fac.valid) ? fac.money : 0\n"
        '        ::UI.addChild(win, ::UI.label("Treasury: " + goldVal + "g   |   " + ::m2ex_rearm_ui.lastStatus + "##tree_hdr", 730, 22))\n'
        "        local cvsW = 736\n"
        "        local cvsH = 350\n"
        '        local cvs = ::UI.canvas("rearm_tree_canvas", cvsW, cvsH, 12, 34)\n'
        "        ::UI.onDraw(cvs, function() {\n"
        "            ::UI.drawRoundedGradient(0, 0, cvsW, cvsH, 8, 28, 24, 18, 245, 16, 14, 11, 248)\n"
        "            ::UI.drawRoundedRect(0, 0, cvsW, cvsH, 8, 184, 142, 68, 180)\n"
        "            ::UI.drawRoundedGradient(2, 2, cvsW - 4, cvsH - 4, 7, 28, 24, 18, 248, 16, 14, 11, 250)\n"
        "            ::UI.drawLine(225, 28, 225, cvsH - 16, 1, 140, 110, 62, 90)\n"
        "            ::UI.drawLine(505, 28, 505, cvsH - 16, 1, 140, 110, 62, 90)\n"
        '            ::UI.drawText(18, 10, "CURRENT", 0, 214, 174, 96, 235)\n'
        '            ::UI.drawText(246, 10, "RE-ARM TARGETS (Click to Refit)", 0, 214, 174, 96, 235)\n'
        '            ::UI.drawText(522, 10, "NEXT TIER PREVIEW", 0, 165, 152, 124, 210)\n'
        "            local curW = 190\n"
        "            local curH = 74\n"
        "            local curX = 18\n"
        "            local curY = 142\n"
        "            ::UI.drawRoundedRect(curX - 2, curY - 2, curW + 4, curH + 4, 8, 218, 172, 78, 240)\n"
        "            ::UI.drawRoundedRect(curX, curY, curW, curH, 7, 56, 44, 24, 250)\n"
        '            ::UI.drawText(curX + 10, curY + 12, ::m2ex_rearm_ui._shortName(uType, 22), 0, 250, 238, 200, 255)\n'
        '            ::UI.drawText(curX + 10, curY + 38, alreadyDone ? "Rearmed this turn" : "Ready in settlement", 0, alreadyDone ? 225 : 122, alreadyDone ? 120 : 214, alreadyDone ? 110 : 126, 235)\n'
        "            local count = nodes.len()\n"
        "            if (count == 0) {\n"
        '                ::UI.drawText(260, 165, "No transitions configured.", 0, 170, 160, 145, 220)\n'
        "                return\n"
        "            }\n"
        "            local rowH = (count <= 4) ? 72 : 52\n"
        "            local gap = 10\n"
        "            local totalH = count * rowH + (count - 1) * gap\n"
        "            local startY = (cvsH - totalH) / 2\n"
        "            if (startY < 34) startY = 34\n"
        "            local midX = 248\n"
        "            local midW = 236\n"
        "            for (local ni = 0; ni < count; ni++) {\n"
        "                local nd = nodes[ni]\n"
        "                local ny = startY + ni * (rowH + gap)\n"
        '                local isWeaponSwap = (nd.kind == "rearm_weapon")\n'
        "                local lr = isWeaponSwap ? 96 : 214\n"
        "                local lg = isWeaponSwap ? 168 : 168\n"
        "                local lb = isWeaponSwap ? 245 : 74\n"
        "                local la = nd.ready ? 235 : 105\n"
        "                ::m2ex_rearm_ui._drawArrowLine(curX + curW + 2, curY + (curH / 2), midX - 4, ny + (rowH / 2), lr, lg, lb, la, isWeaponSwap)\n"
        "                local hit = ::UI.hitRect(midX, ny, midW, rowH)\n"
        '                local hov = (hit != null && "hovered" in hit && hit.hovered)\n'
        "                local br = nd.ready ? (hov ? 248 : lr) : 95\n"
        "                local bg = nd.ready ? (hov ? 214 : lg) : 92\n"
        "                local bb = nd.ready ? (hov ? 120 : lb) : 88\n"
        "                ::UI.drawRoundedRect(midX - 1, ny - 1, midW + 2, rowH + 2, 7, br, bg, bb, nd.ready ? 235 : 140)\n"
        "                local fr = nd.ready ? (hov ? 64 : 40) : 28\n"
        "                local fg = nd.ready ? (hov ? 52 : 34) : 27\n"
        "                local fb = nd.ready ? (hov ? 30 : 24) : 26\n"
        "                ::UI.drawRoundedRect(midX, ny, midW, rowH, 6, fr, fg, fb, 250)\n"
        '                local badge = isWeaponSwap ? "[WPN]" : ((nd.kind == "upgrade") ? "[UPG]" : "[ARM]")\n'
        '                ::UI.drawText(midX + 8, ny + 8, badge + " " + ::m2ex_rearm_ui._shortName(nd.target, 21), 0, nd.ready ? 248 : 150, nd.ready ? 236 : 145, nd.ready ? 204 : 138, 255)\n'
        '                local gStr = ::m2ex_rearm_ui._formatGoods(nd.goods_cost)\n'
        '                local subTxt = nd.cost_gold + "g" + (gStr != "" ? (" | " + gStr) : "")\n'
        '                if (!nd.ready) subTxt = "Locked: " + nd.lock_reason\n'
        "                ::UI.drawText(midX + 8, ny + (rowH - 22), subTxt, 0, nd.ready ? 158 : 200, nd.ready ? 214 : 120, nd.ready ? 148 : 112, 235)\n"
        '                if (nd.ready && hit != null && "clicked" in hit && hit.clicked) {\n'
        "                    if (::m2ex_rearm_ui.executeUnitTransition(army, unitIdx, nd.target, nd.cost_gold, nd.goods_cost, nd.xp_drop, nd.required_tech, nd.required_invention, nd.requires_buildings, nd.requires_leader)) {\n"
        "                        ::m2ex_rearm_ui.treeNeedsRefresh = true\n"
        "                        ::m2ex_rearm_ui.scrollNeedsRefresh = true\n"
        "                    }\n"
        "                }\n"
        "                if (nd.target in nextTierMap && nextTierMap[nd.target].len() > 0) {\n"
        "                    local nextName = nextTierMap[nd.target][0]\n"
        "                    local nx = 524\n"
        "                    local nw = 194\n"
        "                    local nh = 34\n"
        "                    local nny = ny + (rowH - nh) / 2\n"
        "                    ::m2ex_rearm_ui._drawArrowLine(midX + midW + 2, ny + (rowH / 2), nx - 4, nny + (nh / 2), 148, 130, 96, 150, false)\n"
        "                    ::UI.drawRoundedRect(nx, nny, nw, nh, 6, 30, 28, 24, 210)\n"
        '                    ::UI.drawText(nx + 8, nny + 9, ::m2ex_rearm_ui._shortName(nextName, 22), 0, 178, 168, 148, 215)\n'
        "                }\n"
        "            }\n"
        "        })\n"
        "        ::UI.addChild(win, cvs)\n"
        "        ::UI.popStyle()\n"
        "        return true\n"
        "    },\n\n"
        "    function closeScrollDock() {\n"
        "        if (::m2ex_rearm_ui.scrollWin != 0) {\n"
        '            try { if ("UI" in getroottable() && ::UI != null) ::UI.destroy(::m2ex_rearm_ui.scrollWin) } catch (_e) {}\n'
        "            ::m2ex_rearm_ui.scrollWin = 0\n"
        "        }\n"
        "        ::m2ex_rearm_ui.scrollUnitIdx = -1\n"
        '        ::m2ex_rearm_ui.scrollUnitType = ""\n'
        "        ::m2ex_rearm_ui.scrollInSett = false\n"
        "        ::m2ex_rearm_ui.scrollAnchorX = -1\n"
        "        ::m2ex_rearm_ui.scrollAnchorY = -1\n"
        "    },\n\n"
        "    scrollAnchorX = -1,\n"
        "    scrollAnchorY = -1,\n\n"
        "    function _findChildByName(el, targetName, depth = 0) {\n"
        "        if (el == null || !el.valid || depth > 5) return null\n"
        "        if (el.name == targetName) return el\n"
        "        local cnt = el.childCount\n"
        "        for (local i = 0; i < cnt; i++) {\n"
        "            local ch = el.child(i)\n"
        "            local found = ::m2ex_rearm_ui._findChildByName(ch, targetName, depth + 1)\n"
        "            if (found != null) return found\n"
        "        }\n"
        "        return null\n"
        "    },\n\n"
        "    function _getDisbandAnchor() {\n"
        "        local sz = ::UI.screenSize()\n"
        "        local sw = (sz != null && sz.len() >= 2) ? sz[0] : 1920\n"
        "        local sh = (sz != null && sz.len() >= 2) ? sz[1] : 1080\n"
        '        if ("ui" in getroottable() && ::ui != null) {\n'
        '            local dis = ::ui.element("disband_unit_button")\n'
        "            if (dis == null || !dis.valid) {\n"
        '                local us = ::ui.element("unit_info_scroll")\n'
        "                if (us != null && us.valid) {\n"
        '                    dis = ::m2ex_rearm_ui._findChildByName(us, "disband_unit_button")\n'
        "                }\n"
        "            }\n"
        "            if (dis != null && dis.valid && dis.screenWidth > 0 && dis.screenHeight > 0) {\n"
        "                local dpi = (sh > 0) ? (sh / 1080.0) : 1.0\n"
        "                if (dpi < 1.0) dpi = 1.0\n"
        "                local dx = (dis.screenX / dpi).tointeger()\n"
        "                local dy = (dis.screenY / dpi).tointeger()\n"
        "                local dw = (dis.screenWidth / dpi).tointeger()\n"
        "                local dh = (dis.screenHeight / dpi).tointeger()\n"
        "                local lsw = (sw / dpi).tointeger()\n"
        "                local lsh = (sh / dpi).tointeger()\n"
        "                local bs = dh\n"
        "                if (bs < 32) bs = 32\n"
        "                if (bs > 64) bs = 64\n"
        "                local gap = 6\n"
        "                local bx = dx + dw + gap\n"
        "                if (bx + bs > lsw - 8) bx = dx - bs - gap\n"
        "                local by = dy + (dh - bs) / 2\n"
        "                if (by < 4) by = 4\n"
        "                if (by + bs > lsh - 4) by = lsh - bs - 4\n"
        "                return { x = bx, y = by, size = bs }\n"
        "            }\n"
        '            local us2 = ::ui.element("unit_info_scroll")\n'
        "            if (us2 != null && us2.valid && us2.screenWidth > 0 && us2.screenHeight > 0) {\n"
        "                local bs = 44\n"
        "                local bx = us2.screenX + 18\n"
        "                local by = us2.screenY + us2.screenHeight - bs - 18\n"
        "                return { x = bx, y = by, size = bs }\n"
        "            }\n"
        "        }\n"
        "        return { x = 28, y = sh - 255, size = 44 }\n"
        "    },\n\n"
        "    function _drawAnvilIcon(cx, cy, r, cr, cg, cb, ca) {\n"
        "        // Blacksmith anvil silhouette + diagonal hammer\n"
        "        local s = r / 20.0\n"
        "        // Anvil base\n"
        "        ::UI.drawRoundedRect(cx - 8 * s, cy + 5 * s, 16 * s, 4 * s, 1.5 * s, cr, cg, cb, ca)\n"
        "        // Anvil waist\n"
        "        ::UI.drawRect(cx - 4 * s, cy + 1 * s, 8 * s, 5 * s, cr, cg, cb, ca)\n"
        "        // Anvil body / face\n"
        "        ::UI.drawRoundedRect(cx - 9 * s, cy - 3 * s, 17 * s, 5 * s, 1.5 * s, cr, cg, cb, ca)\n"
        "        // Anvil horn (left taper)\n"
        "        ::UI.drawTriangle(cx - 8 * s, cy - 3 * s, cx - 8 * s, cy + 1.5 * s, cx - 14 * s, cy - 1.5 * s, cr, cg, cb, ca)\n"
        "        // Hammer handle + head (top right)\n"
        "        ::UI.drawLine(cx + 1 * s, cy - 6 * s, cx + 10 * s, cy - 13 * s, 2.2 * s, cr, cg, cb, ca)\n"
        "        ::UI.drawRoundedRect(cx - 3.5 * s, cy - 11.5 * s, 7.5 * s, 4.5 * s, 1 * s, cr, cg, cb, ca)\n"
        "    },\n\n"
        "    function _findUnitIndexInArmy(army, unit) {\n"
        "        if (army == null || !army.valid || unit == null || !unit.valid) return -1\n"
        "        local cnt = army.unitCount\n"
        "        for (local i = 0; i < cnt; i++) {\n"
        "            local cand = army.unit(i)\n"
        "            if (cand != null && cand.valid && cand.index == unit.index) return i\n"
        "        }\n"
        "        return -1\n"
        "    },\n\n"
        "    function openForUnitScroll(unit, army, fac, inSett) {\n"
        '        if (!("UI" in getroottable()) || ::UI == null) return false\n'
        "        ::m2ex_rearm_ui.closeScrollDock()\n"
        "        local idx = ::m2ex_rearm_ui._findUnitIndexInArmy(army, unit)\n"
        "        if (idx < 0) return false\n"
        "        local uType = unit.type.name\n"
        "        local tr = ::m2ex_rearm_ui.getUnitTransitions(uType, fac, 0, army)\n"
        "        local prChk = ::m2ex_rearm_ui.canPromoteToGeneral(army, idx)\n"
        '        local showPromote = (prChk.reason != "already_general" && prChk.reason != "invalid_army" && prChk.reason != "invalid_faction" && prChk.reason != "invalid_unit")\n'
        "        local totalCount = tr.upgrades.len() + tr.rearms.len()\n"
        "        if (totalCount == 0 && !showPromote) return false\n"
        "        ::m2ex_rearm_ui.scrollUnitIdx = unit.index\n"
        "        ::m2ex_rearm_ui.scrollUnitType = uType\n"
        "        ::m2ex_rearm_ui.scrollInSett = inSett\n"
        "        local anchor = ::m2ex_rearm_ui._getDisbandAnchor()\n"
        "        local bs = anchor.size\n"
        "        local winW = bs + (showPromote ? (bs + 6) : 0)\n"
        "        ::m2ex_rearm_ui.scrollAnchorX = anchor.x\n"
        "        ::m2ex_rearm_ui.scrollAnchorY = anchor.y\n"
        "        ::UI.pushStyle({\n"
        "            [::UI.Surface.window] = [24, 18, 12, 220],\n"
        "            [::UI.Metric.rounding] = 6,\n"
        "        })\n"
        "        local flags = [\n"
        "            ::UI.WindowFlag.hideTitleBar,\n"
        "            ::UI.WindowFlag.notDraggable,\n"
        "            ::UI.WindowFlag.fixedSize,\n"
        "            ::UI.WindowFlag.noShadow,\n"
        "            ::UI.WindowFlag.noScreenSnap,\n"
        "            ::UI.WindowFlag.noScrollBodyY,\n"
        "            ::UI.WindowFlag.noWheelScroll,\n"
        "            ::UI.WindowFlag.hideScrollBars,\n"
        "            ::UI.WindowFlag.absoluteChildren,\n"
        "        ]\n"
        '        local sw = ::UI.window("##rearm_scroll_dock", winW, bs, anchor.x, anchor.y, flags)\n'
        "        ::m2ex_rearm_ui.scrollWin = sw\n"
        "        local canOpen = (inSett && totalCount > 0)\n"
        "        local cvs = ::UI.canvas(\"rearm_scroll_canvas\", winW, bs, 0, 0)\n"
        "        ::m2ex_rearm_ui.rawset(\"scrollCvs\", cvs)\n"
        "        local _loggedDraw = false\n"
        "        ::UI.onDraw(cvs, function() {\n"
        "            if (!_loggedDraw) {\n"
        "                _loggedDraw = true\n"
        '                try { println("[M2EX-Rearm] dock onDraw ok xy=" + anchor.x + "," + anchor.y + " sz=" + winW + "x" + bs) } catch (_e) {}\n'
        "            }\n"
        "            local r = (bs / 2.0) - 2.0\n"
        "            local cx = bs / 2.0\n"
        "            local cy = bs / 2.0\n"
        "            if (totalCount > 0) {\n"
        "                local hit = ::UI.hitRect(0, 0, bs, bs)\n"
        '                local hov = (hit != null && "hovered" in hit && hit.hovered)\n'
        "                local ringR = canOpen ? (hov ? 250 : 210) : 115\n"
        "                local ringG = canOpen ? (hov ? 214 : 172) : 112\n"
        "                local ringB = canOpen ? (hov ? 112 : 84) : 108\n"
        "                local fillR = canOpen ? (hov ? 82 : 46) : 34\n"
        "                local fillG = canOpen ? (hov ? 64 : 38) : 33\n"
        "                local fillB = canOpen ? (hov ? 34 : 26) : 32\n"
        "                ::UI.drawCircle(cx, cy, r, ringR, ringG, ringB, 250)\n"
        "                ::UI.drawCircle(cx, cy, r - 2.2, fillR, fillG, fillB, 245)\n"
        "                local icR = canOpen ? (hov ? 255 : 238) : 145\n"
        "                local icG = canOpen ? (hov ? 242 : 216) : 140\n"
        "                local icB = canOpen ? (hov ? 196 : 162) : 135\n"
        "                ::m2ex_rearm_ui._drawAnvilIcon(cx, cy + 1.0, r, icR, icG, icB, 255)\n"
        '                if (hov && "tooltipAt" in ::UI) {\n'
        '                    local tip = canOpen ? ("Re-arm (" + totalCount + ")") : "Re-arm (Must garrison settlement)"\n'
        "                    ::UI.tooltipAt(0, 0, bs, bs)\n"
        "                    ::UI.tooltip(0, tip)\n"
        "                }\n"
        '                if (canOpen && hit != null && "clicked" in hit && hit.clicked) {\n'
        "                    ::m2ex_rearm_ui.openTreeForUnit(army, idx, fac, 0)\n"
        "                }\n"
        "            }\n"
        "            if (showPromote) {\n"
        "                local px = (totalCount > 0) ? (bs + 6) : 0\n"
        "                local pcx = px + (bs / 2.0)\n"
        "                local phit = ::UI.hitRect(px, 0, bs, bs)\n"
        '                local phov = (phit != null && "hovered" in phit && phit.hovered)\n'
        "                local prOk = (inSett && prChk.ok)\n"
        "                local prR = prOk ? (phov ? 250 : 196) : 110\n"
        "                local prG = prOk ? (phov ? 226 : 170) : 108\n"
        "                local prB = prOk ? (phov ? 128 : 98) : 104\n"
        "                ::UI.drawCircle(pcx, cy, r, prR, prG, prB, 245)\n"
        "                ::UI.drawCircle(pcx, cy, r - 2.2, prOk ? (phov ? 76 : 42) : 32, prOk ? (phov ? 64 : 36) : 32, prOk ? (phov ? 38 : 28) : 32, 242)\n"
        '                ::UI.drawText(pcx - 5, cy - 8, "+", 0, prOk ? 250 : 140, prOk ? 236 : 138, prOk ? 185 : 132, 255)\n'
        '                if (phov && "tooltipAt" in ::UI) {\n'
        '                    local ptip = prOk ? ("Promote General (" + PROMOTE_COST_GOLD + "g)") : ("Promote General Locked: " + prChk.reason)\n'
        "                    ::UI.tooltipAt(px, 0, bs, bs)\n"
        "                    ::UI.tooltip(0, ptip)\n"
        "                }\n"
        '                if (prOk && phit != null && "clicked" in phit && phit.clicked) {\n'
        "                    ::m2ex_rearm_ui.promoteToGeneral(army, idx)\n"
        "                    ::m2ex_rearm_ui.scrollNeedsRefresh = true\n"
        "                }\n"
        "            }\n"
        "        })\n"
        "        ::UI.addChild(sw, cvs)\n"
        '        try { if ("raise" in ::UI) ::UI.raise(sw) } catch (_e) {}\n'
        "        ::UI.popStyle()\n"
        '        try { local sz = ::UI.screenSize(); local d = ::ui.element("disband_unit_button"); local ds = (d != null && d.valid) ? (d.screenX + "," + d.screenY + "," + d.screenWidth + "x" + d.screenHeight) : "null"; println("[M2EX-Rearm] dock open u=" + uType + " inSett=" + inSett + " total=" + totalCount + " promo=" + showPromote + " xy=" + anchor.x + "," + anchor.y + " bs=" + bs + " dis=" + ds + " screen=" + (sz != null && sz.len() >= 2 ? (sz[0] + "x" + sz[1]) : "?")) } catch (_e) {}\n'
        "        return true\n"
        "    },\n\n"
        "    function syncUnitInfoScroll() {\n"
        '        if (!("UI" in getroottable()) || ::UI == null) return\n'
        "        if (::m2ex_rearm_ui.treeNeedsRefresh && ::m2ex_rearm_ui.treeWin != 0 && ::m2ex_rearm_ui.treeArmy != null && ::m2ex_rearm_ui.treeArmy.valid) {\n"
        "            ::m2ex_rearm_ui.treeNeedsRefresh = false\n"
        "            ::m2ex_rearm_ui.openTreeForUnit(::m2ex_rearm_ui.treeArmy, ::m2ex_rearm_ui.treeUnitIdx, ::m2ex_rearm_ui.treeFac, ::m2ex_rearm_ui.treeTurn)\n"
        "        }\n"
        "        if (::m2ex_rearm_ui.activeNeedsRefresh && ::m2ex_rearm_ui.activeWin != 0 && ::m2ex_rearm_ui.activeArmy != null && ::m2ex_rearm_ui.activeArmy.valid) {\n"
        "            ::m2ex_rearm_ui.activeNeedsRefresh = false\n"
        "            ::m2ex_rearm_ui.openForArmy(::m2ex_rearm_ui.activeArmy, ::m2ex_rearm_ui.activeFac, ::m2ex_rearm_ui.activeTurn)\n"
        "        }\n"
        '        if (!("ui" in getroottable()) || ::ui == null) return\n'
        "        local sc = ::ui.unitScroll()\n"
        "        if (sc == null || !sc.valid) {\n"
        "            if (::m2ex_rearm_ui.scrollWin != 0) ::m2ex_rearm_ui.closeScrollDock()\n"
        "            return\n"
        "        }\n"
        "        local u = sc.unit\n"
        "        if (u == null || !u.valid || u.type == null || u.isGeneralUnit) {\n"
        "            if (::m2ex_rearm_ui.scrollWin != 0) ::m2ex_rearm_ui.closeScrollDock()\n"
        "            return\n"
        "        }\n"
        "        local army = u.army\n"
        "        if (army == null || !army.valid || army.faction == null || !army.faction.valid || army.faction.isPlayerControlled == 0) {\n"
        "            if (::m2ex_rearm_ui.scrollWin != 0) ::m2ex_rearm_ui.closeScrollDock()\n"
        "            return\n"
        "        }\n"
        "        local inSett = (army.inSettlement() != null)\n"
        "        local uType = u.type.name\n"
        "        local anchor = ::m2ex_rearm_ui._getDisbandAnchor()\n"
        "        local moved = (::m2ex_rearm_ui.scrollAnchorX < 0 || (anchor.x - ::m2ex_rearm_ui.scrollAnchorX) > 2 || (::m2ex_rearm_ui.scrollAnchorX - anchor.x) > 2 || (anchor.y - ::m2ex_rearm_ui.scrollAnchorY) > 2 || (::m2ex_rearm_ui.scrollAnchorY - anchor.y) > 2)\n"
        "        if (!moved && ::m2ex_rearm_ui.scrollWin != 0 && !::m2ex_rearm_ui.scrollNeedsRefresh && ::m2ex_rearm_ui.scrollUnitIdx == u.index && ::m2ex_rearm_ui.scrollUnitType == uType && ::m2ex_rearm_ui.scrollInSett == inSett) {\n"
        "            try { ::UI.configure(::m2ex_rearm_ui.scrollWin, { visible = true }) } catch (_e) {}\n"
        "            try { if (\"scrollCvs\" in ::m2ex_rearm_ui && ::m2ex_rearm_ui.scrollCvs != 0) ::UI.configure(::m2ex_rearm_ui.scrollCvs, { visible = true }) } catch (_e) {}\n"
        "            try { if (\"raise\" in ::UI) ::UI.raise(::m2ex_rearm_ui.scrollWin) } catch (_e) {}\n"
        "            return\n"
        "        }\n"
        "        ::m2ex_rearm_ui.scrollNeedsRefresh = false\n"
        "        ::m2ex_rearm_ui.openForUnitScroll(u, army, army.faction, inSett)\n"
        "    },\n\n"
        "    function mountHudButton() {\n"
        '        if (!("UI" in getroottable()) || ::UI == null) return false\n'
        "        if (::m2ex_rearm_ui.scrollFrameHookId == 0 && \"onFrame\" in ::UI) {\n"
        "            ::m2ex_rearm_ui.scrollFrameHookId = ::UI.onFrame(function() {\n"
        "                ::m2ex_rearm_ui.syncUnitInfoScroll()\n"
        "            })\n"
        '            println("[M2EX-Rearm] UnitInfoScroll dock hook mounted")\n'
        "        }\n"
        "        return true\n"
        "    },\n"
        "}\n\n"
        "::m2ex_rearm_ui <- rearmUi\n"
        '::events.on("campaignMapLoaded", function(...) {\n'
        "    ::m2ex_rearm_ui.mountHudButton()\n"
        "})\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        '    local fac = (e != null && "faction" in e) ? e.faction : null\n'
        "    if (fac != null && fac.valid && fac.isPlayerControlled != 0) {\n"
        "        ::m2ex_rearm_ui.rearmedThisTurn = {}\n"
        "        if (::m2ex_rearm_ui.scrollWin != 0) ::m2ex_rearm_ui.scrollNeedsRefresh = true\n"
        "        if (::m2ex_rearm_ui.scrollFrameHookId == 0) ::m2ex_rearm_ui.mountHudButton()\n"
        "    }\n"
        "})\n"
        'if ("UI" in getroottable() && ::UI != null && "onShortcut" in ::UI) {\n'
        '    ::UI.onShortcut("F8", function(_name) {\n'
        "        ::m2ex_rearm_ui.openForSelected(0)\n"
        "        return true\n"
        "    })\n"
        "}\n"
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
    rearm_edges: list[dict[str, Any]] | None = None,
    rearm_policy: dict[str, Any] | None = None,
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

    if rearm_chains or upgrade_chains or rearm_edges or rearm_policy:
        p = mod_dir / "m2ex_rearm_ui.nut"
        p.write_bytes(render_rearm_upgrade_module_nut(rearm_chains, upgrade_chains, rearm_edges, rearm_policy).encode("utf-8"))
        written.append(str(p))

    return written
