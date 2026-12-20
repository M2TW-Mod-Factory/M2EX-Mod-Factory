"""Pre-export static verification gates (Squirrel syntax/phase, EDU/modeldb, tag-switch)."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Any

from m2tw_core.contracts import DiagnosticReport
from m2tw_linter.limits_audit import audit_mod_limits


def _run_generator_lint_gate(
    out_path: Path,
    *,
    standalone: bool = False,
) -> dict[str, Any]:
    """Run static lint checks on generated output and raise on structural/standalone errors."""
    from m2tw_linter.linter import lint_mod_dir

    rep = lint_mod_dir(out_path, standalone=standalone)
    blocking_prefixes = ("syntax.", "modeldb.char_count", "modeldb.boost_archive", "modeldb.mount_skeleton", "edu.missing_mount", "text.", "texture.")
    blocking = [
        i
        for i in rep.issues
        if i.severity == "error"
        and (standalone or i.rule_id.startswith(blocking_prefixes))
    ]
    if blocking:
        summary = "; ".join(f"[{i.rule_id}] {i.message}" for i in blocking[:5])
        raise ValueError(f"Generated mod failed lint gate ({len(blocking)} error(s)): {summary}")
    return rep.to_dict()


def verify_squirrel_scripts(out_dir: str | Path) -> dict[str, Any]:
    """Run ``tools/quirrel_check/bin/sq_check`` on all ``script/**/*.nut`` files under ``out_dir``."""
    out_path = Path(out_dir)
    repo_root = Path(__file__).resolve().parents[2]
    sq_check = repo_root / "tools" / "quirrel_check" / "bin" / "sq_check"
    if not sq_check.is_file():
        return {
            "ok": True,
            "skipped": True,
            "reason": f"sq_check binary not found at {sq_check}",
            "checked": [],
            "errors": [],
        }

    script_dir = out_path / "script"
    nut_files = sorted(script_dir.rglob("*.nut")) if script_dir.is_dir() else []
    checked: list[str] = []
    errors: list[dict[str, Any]] = []
    for nut_path in nut_files:
        rel = nut_path.relative_to(out_path).as_posix()
        checked.append(rel)
        proc = subprocess.run(
            [str(sq_check), str(nut_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or f"sq_check exited with {proc.returncode}").strip()
            errors.append({"file": rel, "returncode": proc.returncode, "message": detail})

    return {
        "ok": len(errors) == 0,
        "skipped": False,
        "checked": checked,
        "errors": errors,
    }


def _extract_squirrel_handler_body(text: str, event: str) -> str:
    """Return the brace-matched body of ``::events.on("<event>", function(...) { ... })`` or ''."""
    m = re.search(r'::events\.on\(\s*"' + re.escape(event) + r'"\s*,\s*function\s*\([^)]*\)\s*\{', text)
    if not m:
        return ""
    depth, i = 1, m.end()
    while i < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return text[m.end():i - 1]


# Script API members that only exist from a later phase; using them earlier raises
# "out of phase" (see 2026-12-08 playtest: factionRecordCount inside unitDbParsed).
_SQUIRREL_PHASE_RULES: tuple[tuple[str, str, str], ...] = (
    ("unitDbParsed", r"factionRecord(?:Count)?\b", "DataBuild phase: ::game.factionRecord*/factionRecordCount are only available from CampaignStart; pre-resolve ids at export time"),
    ("unitDbParsed", r"::game\.campaign\s*\(", "DataBuild phase: ::game.campaign() is not available before CampaignStart"),
    ("unitDbParsed", r"\bhas(?:Era)?Ownership\s*\(", "DataBuild pre-finalize: hasOwnership/hasEraOwnership return false inside unitDbParsed because UnitRegistry::finalizeAll has not built ownership bitmasks yet; move ownership cloning to gameInit"),
)


def verify_squirrel_phase_safety(out_dir: str | Path) -> dict[str, Any]:
    """Static gate (no sq_check needed) for Squirrel mistakes learned from live playtests.

    Rules: (1) phase-restricted APIs inside early hooks; (2) ``::units.count`` used as a value
    instead of being called (``comparison between integer and function``).
    """
    out_path = Path(out_dir)
    script_dir = out_path / "script"
    errors: list[dict[str, str]] = []
    nut_files = sorted(script_dir.rglob("*.nut")) if script_dir.is_dir() else []
    for nut in nut_files:
        rel = nut.relative_to(out_path).as_posix()
        txt = nut.read_text(encoding="utf-8", errors="replace")
        if re.search(r"::units\.count(?!\s*\()", txt):
            errors.append({"file": rel, "rule": "units_count_not_called", "message": "::units.count must be called as ::units.count()"})
        if re.search(r"::units\.get\s*\(\s*\d+\s*\)", txt) or any(
            re.search(rf"::units\.get\s*\(\s*{re.escape(var)}\s*\)", txt)
            for var in re.findall(r"for\s*\(\s*(?:local\s+)?([A-Za-z_]\w*)\s*=\s*0\s*;", txt)
        ):
            errors.append({"file": rel, "rule": "units_get_expects_string", "message": "::units.get(name) expects a string; use ::units.at(index) for integer indices"})
        for event, pattern, msg in _SQUIRREL_PHASE_RULES:
            body = _extract_squirrel_handler_body(txt, event)
            if body and re.search(pattern, body):
                errors.append({"file": rel, "rule": f"phase_{event}", "message": msg})
    return {"ok": not errors, "skipped": False, "checked": [p.relative_to(out_path).as_posix() for p in nut_files], "errors": errors}


def verify_edu_modeldb_refs(spec: dict[str, Any], out_dir: str | Path) -> dict[str, Any]:
    """Verify custom EDU unit ``soldier_model`` and ``dismount_model`` refs exist in ``modeldb.models`` or ``mesh_syntheses``."""
    _ = Path(out_dir)
    models = (spec.get("modeldb") or {}).get("models") or {}
    if not models:
        return {
            "ok": True,
            "skipped": True,
            "checked": 0,
            "errors": [],
        }

    known_models_ci: set[str] = set()
    if isinstance(models, dict):
        for mkey, mdoc in models.items():
            if str(mkey).strip():
                known_models_ci.add(str(mkey).strip().lower())
            if isinstance(mdoc, dict) and str(mdoc.get("name") or "").strip():
                known_models_ci.add(str(mdoc["name"]).strip().lower())
    elif isinstance(models, list):
        for mdoc in models:
            if isinstance(mdoc, dict) and str(mdoc.get("name") or "").strip():
                known_models_ci.add(str(mdoc["name"]).strip().lower())
            elif isinstance(mdoc, str) and mdoc.strip():
                known_models_ci.add(mdoc.strip().lower())

    for msyn in spec.get("mesh_syntheses") or []:
        if isinstance(msyn, dict):
            mname = str(msyn.get("model_name") or msyn.get("name") or "").strip()
            if mname:
                known_models_ci.add(mname.lower())
        elif isinstance(msyn, str) and msyn.strip():
            known_models_ci.add(msyn.strip().lower())

    units_to_check: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, str]] = set()
    for u in list(spec.get("custom_units") or []) + list((spec.get("edu") or {}).get("units") or []):
        if not isinstance(u, dict) or u.get("raw_block"):
            continue
        key = (str(u.get("type") or ""), str(u.get("dictionary") or ""))
        if key != ("", "") and key in seen_keys:
            continue
        seen_keys.add(key)
        units_to_check.append(u)

    errors: list[dict[str, Any]] = []
    for u in units_to_check:
        unit_name = str(u.get("type") or u.get("dictionary") or "<unknown>").strip()
        soldier_spec = u.get("soldier")
        s_model = str(
            u.get("soldier_model")
            or (soldier_spec[0] if isinstance(soldier_spec, (list, tuple)) and soldier_spec else "")
        ).strip()
        if s_model and s_model.lower() not in known_models_ci:
            errors.append(
                {
                    "unit": unit_name,
                    "field": "soldier_model",
                    "model": s_model,
                    "message": f"Unit '{unit_name}' soldier_model '{s_model}' not found in modeldb.models or mesh_syntheses",
                }
            )

        dismount_cfg = u.get("dismount") if isinstance(u.get("dismount"), dict) else {}
        attrs = u.get("attributes") or []
        has_dismount = bool(u.get("can_dismount") or dismount_cfg.get("can_dismount") or ("can_dismount" in attrs))
        if has_dismount:
            d_model = str(u.get("dismount_model") or dismount_cfg.get("dismount_model") or "").strip()
            if d_model and d_model.lower() not in known_models_ci:
                errors.append(
                    {
                        "unit": unit_name,
                        "field": "dismount_model",
                        "model": d_model,
                        "message": f"Unit '{unit_name}' dismount_model '{d_model}' not found in modeldb.models or mesh_syntheses",
                    }
                )

    return {
        "ok": len(errors) == 0,
        "skipped": False,
        "checked": len(units_to_check),
        "errors": errors,
    }


def verify_faction_and_tag_switch_outputs(spec: dict[str, Any], out_dir: str | Path) -> dict[str, Any]:
    """Generic export gate enforcing all lessons learned from custom factions & tag-switch:
    win conditions, localized expanded.txt strings, choice event accept/decline buttons,
    and reincarnation leader/handover Squirrel hooks.
    """
    out_path = Path(out_dir)
    added = list(spec.get("new_factions") or []) + list(spec.get("reserve_factions") or [])
    rules = list(spec.get("reincarnation_rules") or [])
    hoi_events = list(spec.get("hoi_events") or [])
    if not added and not rules and not hoi_events:
        return {"ok": True, "skipped": True, "errors": []}

    errors: list[str] = []
    if added:
        wc_path = out_path / "data" / "world" / "maps" / "campaign" / "imperial_campaign" / "descr_win_conditions.txt"
        if wc_path.is_file():
            wc_txt = wc_path.read_text(encoding="utf-8", errors="replace").lower()
            for f in added:
                fn = str(f.get("faction") or "").strip().lower()
                if fn and fn not in wc_txt:
                    errors.append(f"descr_win_conditions.txt missing added/reserve faction '{fn}'")
        exp_path = out_path / "data" / "text" / "expanded.txt"
        if exp_path.is_file():
            exp_txt = exp_path.read_text(encoding="utf-16-le", errors="replace").lower()
            for f in added:
                fn = str(f.get("faction") or "").strip().lower()
                if fn and f"{{{fn}}}" not in exp_txt:
                    errors.append(f"expanded.txt missing localized key '{{{fn}}}'")
                for suffix in ("faction_leader_title", "former_faction_leader_title", "faction_heir_title"):
                    tkey = f"{{emt_{fn}_{suffix}}}"
                    if fn and tkey not in exp_txt:
                        errors.append(f"expanded.txt missing leader/heir title key '{tkey}'")
        acc_path = out_path / "data" / "descr_sounds_accents.txt"
        if acc_path.is_file():
            acc_txt = acc_path.read_text(encoding="utf-8", errors="replace").lower()
            acc_tokens = {t.strip() for t in re.split(r"[\s,]+", acc_txt) if t.strip()}
            for f in added:
                fn = str(f.get("faction") or "").strip().lower()
                if fn and fn not in acc_tokens:
                    errors.append(f"descr_sounds_accents.txt missing added/reserve faction '{fn}'")

    strat_path = out_path / "data" / "world" / "maps" / "campaign" / "imperial_campaign" / "descr_strat.txt"
    if strat_path.is_file():
        s_txt = strat_path.read_text(encoding="utf-8", errors="replace")
        if re.search(r"resource\s+timber,\s*199,\s*57\b", s_txt):
            errors.append("descr_strat.txt contains invalid resource coordinate (199, 57)")
        m_rag = re.search(r"region\s+Ragusa_Province\b[\s\S]*?\n\}", s_txt)
        if m_rag and re.search(r"\b(?:castle_port|port)\b", m_rag.group(0)):
            errors.append("descr_strat.txt specifies port on Ragusa_Province which is not allowed a port")

    has_choices = any(bool(ev.get("is_choice")) for ev in hoi_events if isinstance(ev, dict)) or any(
        bool(r.get("handover_player")) and r.get("ask_choice", True) for r in rules if isinstance(r, dict)
    )
    if has_choices:
        ei_path = out_path / "data" / "descr_event_images.txt"
        if ei_path.is_file():
            ei_txt = ei_path.read_text(encoding="utf-8", errors="replace").lower()
            if "accept" not in ei_txt or "decline" not in ei_txt:
                errors.append("descr_event_images.txt lacks accept/decline buttons for choice events")

    if rules:
        reinc_path = out_path / "script" / "modules" / "m2ex_reincarnation.nut"
        if not reinc_path.is_file():
            errors.append("reincarnation_rules specified but script/modules/m2ex_reincarnation.nut was not emitted")
        else:
            r_txt = reinc_path.read_text(encoding="utf-8", errors="replace")
            if "setLeader(" not in r_txt:
                errors.append("m2ex_reincarnation.nut missing fac.setLeader(...) for revived faction")
            if any(bool(r.get("handover_player")) for r in rules if isinstance(r, dict)) and 'runConsoleCommand("control"' not in r_txt:
                errors.append("m2ex_reincarnation.nut missing runConsoleCommand(\"control\", ...) for handover_player")

    return {"ok": len(errors) == 0, "skipped": False, "errors": errors}
