"""Mod-specific game acceptance test plan generator and system.log.txt trace analyzer."""

from __future__ import annotations

import re
from typing import Any

_HARMLESS_MISSING_PATTERNS = (
    "mesoamerican/portraits",
    "eastern_european/portraits",
    "middle_eastern/portraits",
    "missing/invalid cursor",
    "SOUND_PACK(",
)


def generate_acceptance_test_plan(spec: dict[str, Any]) -> dict[str, Any]:
    """Generate a tailored in-game QA test script & expected log traces from ``mod_spec``."""
    mod_id = str(spec.get("mod_id") or "custom_mod")
    new_facs = [str(f.get("faction")) for f in (spec.get("new_factions") or []) if isinstance(f, dict) and f.get("faction")]
    res_facs = [str(f.get("faction")) for f in (spec.get("reserve_factions") or []) if isinstance(f, dict) and f.get("faction")]
    custom_units = [str(u.get("type") or u.get("dictionary")) for u in (spec.get("custom_units") or []) if isinstance(u, dict)]
    reinc_rules = [r for r in (spec.get("reincarnation_rules") or []) if isinstance(r, dict)]
    hoi_events = [e for e in (spec.get("hoi_events") or []) if isinstance(e, dict)]
    has_rearm = bool(spec.get("rearm_chains") or spec.get("upgrade_chains"))

    steps: list[dict[str, Any]] = [
        {
            "id": "boot_campaign",
            "title": "1. 啟動 Mod 並開新戰役",
            "action": f"啟動 M2EX.exe 載入 mods/{mod_id}，選擇 {new_facs[0] if new_facs else '目標勢力'} 開啟 Imperial Campaign。",
            "expected_traces": ["[M2EX-Mod-Factory]"] if custom_units else [],
            "forbid_patterns": ["BuildingRegistry.cpp(59)", "ASSERT FAILED"],
        },
        {
            "id": "ui_recruitment_and_family",
            "title": "2. 檢查城市招募兵牌與勢力總覽/家族樹",
            "action": "點開首都招募分頁檢查兵牌顯示與點擊招募；再打開勢力總覽與家族樹，將滑鼠移到君主頭像上。",
            "expected_traces": [],
            "forbid_patterns": ["faction_scrolls.cpp(1939)", "settlement.cpp(4346)"],
        },
    ]

    for idx, rule in enumerate(reinc_rules):
        min_t = rule.get("min_turn", 1)
        tgt = rule.get("faction", "target")
        steps.append({
            "id": f"tag_switch_{idx}",
            "title": f"3.{idx + 1} 觸發轉國事件（Turn {min_t} → {tgt}）",
            "action": f"結束回合推進至第 {min_t} 回合，確認彈出選擇視窗包含 Accept / Decline 按鈕，點擊 Accept 後確認切換為 {tgt} 並打開家族樹懸停開國君主。",
            "expected_traces": [f"[M2EX-Rebirth] Activated {tgt}"],
            "forbid_patterns": ["about to be killed off because it has no leader", "faction_scrolls.cpp(1939)"],
        })

    if hoi_events:
        steps.append({
            "id": "hoi_events_choice",
            "title": "4. 驗證互動事件選項",
            "action": f"確認事件彈窗（如 {hoi_events[0].get('id', 'event')}）顯示 Accept / Decline 按鈕並可正常點選。",
            "expected_traces": [],
            "forbid_patterns": ["ASSERT FAILED"],
        })

    if has_rearm:
        steps.append({
            "id": "rearm_upgrade",
            "title": "5. 驗證 Re-arm / Upgrade 轉換",
            "action": "選取可換裝部隊觸發 m2ex_rearm_ui 轉換，確認扣除軍費並生成目標兵種。",
            "expected_traces": ["[M2EX-Rearm] Converted unit to"],
            "forbid_patterns": ["ASSERT FAILED"],
        })

    steps.append({
        "id": "battle_3d",
        "title": "6. 進入 3D 戰場檢視模型",
        "action": "帶自訂兵種進一場自訂/戰役戰鬥，確認士兵模型、貼圖與動作正常無閃退。",
        "expected_traces": [],
        "forbid_patterns": ["ASSERT FAILED", "model_db"],
    })

    md_lines = [f"# {mod_id} 遊戲實機驗收測試計畫 (Acceptance Test Plan)", ""]
    if new_facs or res_facs:
        md_lines.append(f"- **相關勢力**：`{', '.join(new_facs + res_facs)}`")
    if custom_units:
        md_lines.append(f"- **自訂兵種 ({len(custom_units)})**：`{', '.join(custom_units[:10])}`")
    md_lines.append("")
    for st in steps:
        md_lines.append(f"## {st['title']}")
        md_lines.append(f"- **操作步驟**：{st['action']}")
        if st["expected_traces"]:
            md_lines.append(f"- **預期 Log Trace**：`{', '.join(st['expected_traces'])}`")
        if st["forbid_patterns"]:
            md_lines.append(f"- **禁止出現錯誤**：`{', '.join(st['forbid_patterns'])}`")
        md_lines.append("")

    return {
        "ok": True,
        "mod_id": mod_id,
        "steps": steps,
        "markdown": "\n".join(md_lines),
    }


def analyze_system_log(log_text: str, spec: dict[str, Any] | None = None) -> dict[str, Any]:
    """Trace a player-submitted ``system.log.txt`` against the generated test plan."""
    plan = generate_acceptance_test_plan(spec or {})
    lines = log_text.splitlines()

    fatal_asserts: list[str] = []
    building_ownership_errors: list[str] = []
    squirrel_errors: list[str] = []
    accessor_warnings: list[str] = []
    mod_data_errors: list[str] = []
    relevant_missing: list[str] = []

    for ln in lines:
        if "ASSERT FAILED" in ln or ("[core.assert] [fatal]" in ln and "ERROR:" not in ln):
            fatal_asserts.append(ln.strip())
        if "BuildingRegistry.cpp(59)" in ln or "settlement.cpp(4346)" in ln:
            building_ownership_errors.append(ln.strip())
        if (
            ("[script.err]" in ln and "Squirrel" in ln)
            or "[script.squirrel] [error]" in ln
            or "[script.hooks] [error]" in ln
            or "[script.phase]" in ln
        ):
            squirrel_errors.append(ln.strip())
        if "[script.accessor] [warning]" in ln and (
            "armourLVL: refused" in ln
            or "convertGarrison is not served" in ln
            or "mergeUnits: no effect" in ln
        ):
            accessor_warnings.append(ln.strip())
        if (
            "accent_types: wrong number of factions" in ln
            or "resource timber positioned on 199,57" in ln
            or "Settlement specifies port, but this region is not allowed a port" in ln
        ):
            mod_data_errors.append(ln.strip())
        if "[data.missing]" in ln and not any(p in ln for p in _HARMLESS_MISSING_PATTERNS):
            relevant_missing.append(ln.strip())

    step_results: list[dict[str, Any]] = []
    for st in plan["steps"]:
        missing_traces = [tr for tr in st["expected_traces"] if tr not in log_text]
        hit_forbidden = [fb for fb in st["forbid_patterns"] if fb in log_text]
        passed = (len(missing_traces) == 0) and (len(hit_forbidden) == 0)
        step_results.append({
            "id": st["id"],
            "title": st["title"],
            "passed": passed,
            "missing_traces": missing_traces,
            "hit_forbidden": hit_forbidden,
        })

    all_ok = (
        len(fatal_asserts) == 0
        and len(building_ownership_errors) == 0
        and len(squirrel_errors) == 0
        and len(mod_data_errors) == 0
        and all(r["passed"] for r in step_results)
    )

    return {
        "ok": all_ok,
        "mod_id": plan["mod_id"],
        "line_count": len(lines),
        "fatal_asserts": fatal_asserts[:20],
        "building_ownership_errors_count": len(building_ownership_errors),
        "squirrel_errors": squirrel_errors[:20],
        "accessor_warnings": accessor_warnings[:20],
        "mod_data_errors": mod_data_errors[:20],
        "relevant_missing_assets": relevant_missing[:20],
        "step_results": step_results,
    }
