"""Reusable M2EX Squirrel campaign gameplay modules (Reincarnation, Mongol Invasion, AI Refit Rotation)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from orchestrator.squirrel_modules import _sq_literal


def render_reincarnation_module_nut(rules: list[dict[str, Any]]) -> str:
    """Render `script/modules/m2ex_reincarnation.nut` for dormant/dead faction rebirth."""
    return (
        "// Auto-loaded M2EX Faction Reincarnation Module (script/modules/m2ex_reincarnation.nut)\n"
        "// Verified against M2EX Squirrel API (Faction.md, Settlement.md, Campaign.md, Army.md)\n\n"
        f"local REBIRTH_RULES = {_sq_literal(rules)}\n"
        "local triggered = {}\n\n"
        '::events.on("FactionTurnStart", function(e) {\n'
        "    local camp = ::game.campaign()\n"
        "    if (camp == null) return\n"
        "    local turn = camp.turnNumber\n"
        "    foreach (idx, rule in REBIRTH_RULES) {\n"
        "        if (idx in triggered) continue\n"
        '        local minTurn = ("min_turn" in rule) ? rule.min_turn : 1\n'
        "        if (turn < minTurn) continue\n"
        "        local fac = camp.factionByName(rule.faction)\n"
        "        if (fac == null || !fac.valid) continue\n"
        "        if (fac.status == 0) {\n"
        "            triggered[idx] <- true\n"
        "            continue\n"
        "        }\n"
        "        local targetSett = null\n"
        '        local sCount = camp.settlementCount\n'
        "        for (local i = 0; i < sCount; i++) {\n"
        "            local s = camp.settlement(i)\n"
        "            if (s != null && s.valid && s.name == rule.settlement) {\n"
        "                targetSett = s\n"
        "                break\n"
        "            }\n"
        "        }\n"
        "        if (targetSett == null) continue\n"
        "        fac.status = 0\n"
        "        if (targetSett.changeOwner(fac, false)) {\n"
        "            local army = targetSett.createGarrisonArmy()\n"
        '            if (army != null && ("units" in rule)) {\n'
        "                foreach (uSpec in rule.units) {\n"
        "                    if (army.unitCount >= 20) break\n"
        '                    local exp = ("exp" in uSpec) ? uSpec.exp : 1\n'
        "                    army.createUnit(uSpec.type, exp, 0, 0, -1)\n"
        "                }\n"
        "            }\n"
        "            triggered[idx] <- true\n"
        '            println("[M2EX-Rebirth] Revived " + rule.faction + " at " + rule.settlement)\n'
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
        "        local uCount = army.unitCount\n"
        "        for (local j = 0; j < uCount; j++) {\n"
        "            local u = army.unit(j)\n"
        "            if (u == null || !u.valid || u.isGeneralUnit || u.type == null) continue\n"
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


def emit_campaign_squirrel_modules(
    out_dir: str | Path,
    *,
    reincarnation_rules: list[dict[str, Any]] | None = None,
    mongol_invasion: dict[str, Any] | None = None,
    ai_refit_chains: dict[str, list[str]] | None = None,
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

    return written
