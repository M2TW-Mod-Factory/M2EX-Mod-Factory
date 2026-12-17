"""Unit tests for 8-line cumulative tech runtime, inventions, and M2EX Re-arm UI."""

from __future__ import annotations

from pathlib import Path

from orchestrator.squirrel_campaigns import (
    emit_campaign_squirrel_modules,
    render_rearm_upgrade_module_nut,
)
from orchestrator.squirrel_logistics import emit_logistics_squirrel_modules
from orchestrator.squirrel_tech import (
    VALID_TECH_LINES,
    emit_tech_squirrel_module,
    render_tech_runtime_nut,
)


def _balanced_braces(src: str) -> bool:
    depth = 0
    in_str = False
    esc = False
    for ch in src:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def test_render_tech_runtime_nut_8_lines_and_inventions() -> None:
    cfg = {
        "starting_tech": {"england": {"ranged": 18, "firearm": 0}},
        "building_tech_yields": {
            "university": {"engineering": 2.0, "doctrine": 2.0},
            "smith": {"metallurgy": 1.5},
        },
        "resource_tech_bonuses": {"iron": {"metallurgy": 1.0}, "saltpeter": {"firearm": 1.5}},
        "inventions": {
            "inv_steel_arbalest": {
                "required_tech": {"ranged": 30, "engineering": 36, "metallurgy": 20},
                "required_buildings": ["university"],
            }
        },
        "doctrine_unit_buffs": {
            "inv_three_rank_volley": {
                "unit_names": ["Prussian Line Musketeers"],
                "attack_bonus": 2,
            }
        },
    }
    nut = render_tech_runtime_nut(cfg)
    assert _balanced_braces(nut)
    for line in VALID_TECH_LINES:
        assert f'"{line}"' in nut
    assert "hasBuildingLevel" in nut
    assert "reg.hasHiddenResource" in nut
    assert "inv_steel_arbalest" in nut
    assert 'events.on("FactionTurnStart"' in nut
    assert "u.attackInBattle" in nut


def test_render_rearm_uses_retype_tech_and_logistics() -> None:
    edges = [
        {
            "from": "west_eu_t1_bow",
            "to": "west_eu_t2_crossbow",
            "kind": "rearm_weapon",
            "cost_gold": 320,
            "xp_drop": 1,
            "required_tech": {"ranged": 15, "engineering": 24},
            "required_invention": "",
            "requires_buildings": ["blacksmith"],
            "requires_leader": True,
            "goods_cost": {"melee": 8, "armor": 6, "supply": 4},
        }
    ]
    nut = render_rearm_upgrade_module_nut(
        rearm_chains={"Town Militia": ["Spear Militia"]},
        upgrade_chains={},
        rearm_edges=edges,
        rearm_policy={
            "nobility_only_general_factions": ["france", "hre"],
            "noble_unit_names": ["Feudal Knights"],
            "general_bodyguard_map": {"england": "NE Bodyguard"},
            "promote_cost_gold": 650,
        },
    )
    assert _balanced_braces(nut)
    assert "u.type = targetType" in nut
    assert "u.kill()" not in nut
    assert "army.createUnit(" not in nut
    assert "::m2ex_tech.canUnlockTransition" in nut
    assert "::m2ex_logistics.attemptUnitRefit" in nut
    assert "requires_king_or_heir" in nut
    assert "requires_noble_before_reform" in nut
    assert "createCharacter" in nut
    assert "setBodyguard" in nut
    assert "hasBuildingLevel" in nut
    assert "::ui.cardManager()" in nut
    assert "::UI.window(" in nut


def test_minimal_packaged_tech_logistics_rearm_bundle(tmp_path: Path) -> None:
    tech_cfg = {
        "starting_tech": {"england": {"ranged": 18, "polearm": 12, "firearm": 0}},
        "building_tech_yields": {"university": {"engineering": 2.0, "doctrine": 2.0}},
        "resource_tech_bonuses": {"iron": {"metallurgy": 1.0}},
        "inventions": {
            "inv_granulated_gunpowder": {
                "required_tech": {"firearm": 25, "engineering": 45},
                "required_buildings": ["university"],
            }
        },
    }
    logi_cfg = {
        "refit_chains": {"west_eu_t1_bow": ["west_eu_t2_crossbow"]},
        "default_refit_cost": {"supply": 4.0, "melee": 6.0},
    }
    edges = [
        {
            "from": "west_eu_t1_bow",
            "to": "west_eu_t1_spear_pike",
            "kind": "rearm_weapon",
            "cost_gold": 250,
            "xp_drop": 1,
            "required_tech": {"polearm": 10},
            "goods_cost": {"melee": 6, "supply": 4},
        },
        {
            "from": "west_eu_t1_bow",
            "to": "west_eu_t3_firearm",
            "kind": "rearm_weapon",
            "cost_gold": 490,
            "xp_drop": 1,
            "required_tech": {"firearm": 25, "engineering": 45, "metallurgy": 35},
            "required_invention": "inv_granulated_gunpowder",
            "goods_cost": {"firearm": 10, "armor": 12, "supply": 4},
        },
    ]

    w1 = emit_tech_squirrel_module(tmp_path, tech_cfg)
    w2 = emit_logistics_squirrel_modules(tmp_path, logi_cfg)
    w3 = emit_campaign_squirrel_modules(
        tmp_path,
        ai_refit_chains={"west_eu_t1_bow": ["west_eu_t1_spear_pike"]},
        include_player_actions=True,
        rearm_chains={"west_eu_t1_bow": ["west_eu_t1_spear_pike", "west_eu_t3_firearm"]},
        rearm_edges=edges,
    )

    mod_dir = tmp_path / "script" / "modules"
    lib_dir = tmp_path / "script" / "lib"
    assert (mod_dir / "m2ex_tech.nut").is_file()
    assert (lib_dir / "m2ex_logistics_runtime.nut").is_file()
    assert (mod_dir / "m2ex_logistics_turn.nut").is_file()
    assert (mod_dir / "m2ex_rearm_ui.nut").is_file()
    assert (mod_dir / "m2ex_ai_refit_rotation.nut").is_file()
    assert (mod_dir / "m2ex_player_actions.nut").is_file()
    ai_nut = (mod_dir / "m2ex_ai_refit_rotation.nut").read_text(encoding="utf-8")
    assert _balanced_braces(ai_nut)
    assert "::m2ex_rearm_ui.getUnitTransitions" in ai_nut
    assert "::m2ex_rearm_ui.executeUnitTransition" in ai_nut
    assert len(w1) == 1 and len(w2) == 2 and len(w3) == 3
