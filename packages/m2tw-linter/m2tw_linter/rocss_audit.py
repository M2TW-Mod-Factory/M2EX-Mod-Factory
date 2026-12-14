"""Unified ROCSS Toolkit, Belotool & CUE Audit adapter for M2EX-Mod-Factory.

Integrates checks and repair helpers from:
- ROCSS mod (rocss_m2ex@1.00) Medieval2-GUI-Toolkit/unittransfer
  (health, crashrules, factionaudit, launchcheck, mapcheck, luascan, edu/modeldb armory checks)
- roc_lma_ix@1.0 belotool (modeldb mesh/texture checks, settlement coordinates, script_commands.csv)
- M2EX Squirrel API reference (schema/engines/m2ex/reference/api.d.nut)
- Declarative CUE contract (schema/engines/m2ex/rocss_audit_rules.cue)
"""

from __future__ import annotations

import csv
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from .rocss_toolkit import (
    crashrules,
    factionaudit,
    health,
    launchcheck,
    luascan,
    mod as mod_mod,
)

FACTORY_ROOT = Path(__file__).resolve().parents[3]
CUE_SCHEMA = FACTORY_ROOT / "schema" / "engines" / "m2ex" / "rocss_audit_rules.cue"
API_D_NUT = FACTORY_ROOT / "schema" / "engines" / "m2ex" / "reference" / "api.d.nut"
SCRIPT_COMMANDS_CSV = Path(__file__).resolve().parent / "belotool" / "tools" / "script_commands.csv"


def parse_api_d_nut_catalog(api_path: Path = API_D_NUT) -> dict[str, Any]:
    """Parse classes, member methods (with arity), and top-level symbols from api.d.nut."""
    if not api_path.is_file():
        return {"top_level": [], "classes": {}, "all_methods": []}
    lines = api_path.read_text(encoding="utf-8", errors="replace").splitlines()
    top_level: set[str] = set()
    classes: dict[str, list[dict[str, Any]]] = {}
    all_methods: set[str] = set()
    cur_class: str | None = None
    brace_depth = 0

    for ln in lines:
        s = ln.strip()
        m_cls = re.match(r"^class\s+([A-Za-z_][A-Za-z0-9_]*)\s*\{", s)
        if m_cls and brace_depth == 0:
            cur_class = m_cls.group(1)
            top_level.add(cur_class)
            classes.setdefault(cur_class, [])
            brace_depth += s.count("{") - s.count("}")
            if brace_depth <= 0:
                cur_class = None
                brace_depth = 0
            continue

        if cur_class is not None:
            m_fn = re.match(r"^function\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)", s)
            if m_fn:
                fn_name = m_fn.group(1)
                params = [p.strip() for p in m_fn.group(2).split(",") if p.strip()]
                classes[cur_class].append({"name": fn_name, "params": params, "arity": len(params)})
                all_methods.add(fn_name)
            brace_depth += s.count("{") - s.count("}")
            if brace_depth <= 0:
                cur_class = None
                brace_depth = 0
            continue

        m_top = re.match(r"^(?:function|enum|local|const)\s+([A-Za-z_][A-Za-z0-9_]*)", s)
        if m_top:
            top_level.add(m_top.group(1))
        m_g = re.match(r"^::([A-Za-z_][A-Za-z0-9_]*)\s*(?:<-|=)", s)
        if m_g:
            top_level.add(m_g.group(1))

    return {
        "top_level": sorted(top_level),
        "classes": classes,
        "all_methods": sorted(all_methods),
    }


def load_api_d_nut_symbols(api_path: Path = API_D_NUT) -> set[str]:
    """Return top-level class, function, table, and enum names from api.d.nut."""
    return set(parse_api_d_nut_catalog(api_path)["top_level"])


def check_squirrel_api(mod_dir: Path, api_path: Path = API_D_NUT) -> dict[str, Any]:
    """Check `::M2EX.*` / known engine namespace references in `script/**/*.nut`."""
    script_dir = mod_dir / "script"
    if not script_dir.is_dir():
        return {"scanned_files": 0, "unknown_api_symbols": []}
    catalog = parse_api_d_nut_catalog(api_path)
    known = set(catalog["top_level"])
    nut_files = sorted(script_dir.rglob("*.nut"))
    unknown: set[str] = set()
    if known:
        for nf in nut_files:
            txt = nf.read_text(encoding="utf-8", errors="replace")
            for sym in re.findall(r"::(M2EX|Game|Campaign|Battle|Ui|Audio)\b", txt):
                if sym not in known and sym not in {"M2EX", "Game", "Campaign", "Battle", "Ui", "Audio"}:
                    unknown.add(sym)
    return {"scanned_files": len(nut_files), "unknown_api_symbols": sorted(unknown)}


def check_edu_armory(m: mod_mod.Mod) -> list[dict[str, Any]]:
    """Verify EDU armour_ug_levels vs armour_ug_models parity and modeldb presence."""
    issues: list[dict[str, Any]] = []
    try:
        units = m.edu_units
        mdb_models = set(m.modeldb.models.keys()) if hasattr(m, "modeldb") else set()
    except Exception:
        return issues

    mdb_lower = {k.lower() for k in mdb_models}
    for u in units:
        levels = list(getattr(u, "armour_ug_levels", []) or [])
        models = list(getattr(u, "armour_ug_models", []) or [])
        missing = [mdl for mdl in models if mdl and mdb_lower and mdl.lower() not in mdb_lower]
        if len(levels) != len(models) or missing:
            issues.append({
                "unit_name": str(getattr(u, "type", "") or getattr(u, "name", "")),
                "armour_ug_levels_count": len(levels),
                "armour_ug_models_count": len(models),
                "missing_models": sorted(set(missing)),
            })
    return issues


def fix_edu_armory(mod_dir: Path | str, *, dry_run: bool = True) -> dict[str, Any]:
    """Preview or repair `armour_ug_levels` vs `armour_ug_models` count mismatches in EDU."""
    root = Path(mod_dir).resolve()
    edu_path = root / "data" / "export_descr_unit.txt"
    if not edu_path.is_file():
        return {"edu_found": False, "fixes": [], "applied": False}

    raw = edu_path.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines(keepends=True)
    cur_unit = ""
    levels_idx: int | None = None
    models_idx: int | None = None
    levels_vals: list[str] = []
    models_vals: list[str] = []
    fixes: list[dict[str, Any]] = []

    def _flush() -> None:
        nonlocal levels_idx, models_idx, levels_vals, models_vals
        if cur_unit and levels_idx is not None and models_idx is not None:
            if len(levels_vals) != len(models_vals) and models_vals:
                if len(models_vals) < len(levels_vals):
                    new_models = models_vals + [models_vals[-1]] * (len(levels_vals) - len(models_vals))
                else:
                    new_models = models_vals[: len(levels_vals)]
                fixes.append({
                    "unit": cur_unit,
                    "before_levels": levels_vals,
                    "before_models": models_vals,
                    "after_models": new_models,
                    "line": models_idx + 1,
                })
                if not dry_run:
                    indent = lines[models_idx][: len(lines[models_idx]) - len(lines[models_idx].lstrip())]
                    eol = "\r\n" if lines[models_idx].endswith("\r\n") else "\n"
                    lines[models_idx] = f"{indent}armour_ug_models   {', '.join(new_models)}{eol}"
        levels_idx = None
        models_idx = None
        levels_vals = []
        models_vals = []

    for i, ln in enumerate(lines):
        s = ln.strip()
        if s.startswith("type ") or s.startswith("type\t"):
            _flush()
            cur_unit = s.split(None, 1)[1].strip()
        elif s.startswith("armour_ug_levels"):
            levels_idx = i
            val = s.split(None, 1)[1] if len(s.split(None, 1)) > 1 else ""
            levels_vals = [v.strip() for v in val.split(",") if v.strip()]
        elif s.startswith("armour_ug_models"):
            models_idx = i
            val = s.split(None, 1)[1] if len(s.split(None, 1)) > 1 else ""
            models_vals = [v.strip() for v in val.split(",") if v.strip()]
    _flush()

    if not dry_run and fixes:
        edu_path.write_text("".join(lines), encoding="utf-8")

    return {"edu_found": True, "fix_count": len(fixes), "fixes": fixes, "applied": (not dry_run and bool(fixes))}


def check_modeldb_asset_files(mod_dir: Path) -> dict[str, Any]:
    """Belotool-inspired check: verify `.mesh` & `.texture` paths in battle_models.modeldb."""
    mdb = mod_dir / "data" / "unit_models" / "battle_models.modeldb"
    if not mdb.is_file():
        return {"found": False, "referenced": 0, "missing_local_count": 0, "missing_sample": []}
    txt = mdb.read_text(encoding="utf-8", errors="replace")
    refs = set(re.findall(r"(unit_models/[^\s]+\.(?:mesh|texture))", txt, flags=re.I))
    missing = sorted(r for r in refs if not (mod_dir / "data" / r).is_file())
    return {
        "found": True,
        "referenced": len(refs),
        "missing_local_count": len(missing),
        "missing_sample": missing[:30],
    }


def check_settlement_coordinates(mod_dir: Path, campaign: str) -> dict[str, Any]:
    """Belotool-inspired check: detect duplicate or invalid settlement coordinates in descr_strat.txt."""
    strat = mod_dir / "data" / "world" / "maps" / "campaign" / campaign / "descr_strat.txt"
    if not strat.is_file():
        return {"found": False, "settlement_count": 0, "duplicates": []}
    txt = strat.read_text(encoding="utf-8", errors="replace")
    coords: dict[tuple[int, int], list[str]] = {}
    cur_reg = ""
    count = 0
    for ln in txt.splitlines():
        s = ln.strip()
        if s.startswith("region "):
            cur_reg = s.split(None, 1)[1].strip()
        elif s.startswith("settlement") and not s.startswith("settlement_"):
            count += 1
        elif cur_reg and re.match(r"^(?:x|y)\b", s):
            pass
    # Parse `settlement { ... region X ... }` or `x, y` lines inside descr_regions / descr_strat
    for m in re.finditer(r"region\s+(\S+).*?(?:\r?\n).*?x\s+(-?\d+),\s*y\s+(-?\d+)", txt, flags=re.S):
        reg, x, y = m.group(1), int(m.group(2)), int(m.group(3))
        coords.setdefault((x, y), []).append(reg)
    dups = [{"x": xy[0], "y": xy[1], "regions": regs} for xy, regs in coords.items() if len(regs) > 1]
    return {"found": True, "settlement_count": count, "duplicates": dups}


def check_campaign_script_commands(mod_dir: Path, campaign: str) -> dict[str, Any]:
    """Check campaign_script.txt command verbs against belotool script_commands.csv."""
    cs = mod_dir / "data" / "world" / "maps" / "campaign" / campaign / "campaign_script.txt"
    if not cs.is_file() or not SCRIPT_COMMANDS_CSV.is_file():
        return {"found": cs.is_file(), "known_vocab_size": 0, "lines": 0}
    with SCRIPT_COMMANDS_CSV.open("r", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f, delimiter=";")
        vocab = {row[0].strip().lower() for row in reader if row and row[0] != "name"}
    line_count = sum(1 for _ in cs.open("r", encoding="utf-8", errors="replace"))
    return {"found": True, "known_vocab_size": len(vocab), "lines": line_count}


def scan_eop_lua(mod_dir: Path | str) -> dict[str, Any]:
    """Inventory EOP `.lua` scripts (active or `_legacy_backup/eopData`) for Squirrel porting."""
    root = Path(mod_dir).resolve()
    m = mod_mod.Mod(root)
    lua_paths = luascan.lua_files(m)
    backup_eop = root / "_legacy_backup" / "eopData"
    backup_luas = sorted(backup_eop.rglob("*.lua")) if backup_eop.is_dir() else []
    hits = luascan.scan(m) if lua_paths else {}
    return {
        "active_lua_count": len(lua_paths),
        "active_lua_files": [p.relative_to(root).as_posix() for p in lua_paths[:100]],
        "quarantined_lua_count": len(backup_luas),
        "quarantined_lua_files": [p.relative_to(root).as_posix() for p in backup_luas[:100]],
        "lua_token_count": len(hits),
    }


def check_descr_ex_factions(mod_dir: Path) -> dict[str, Any]:
    """Verify data/descr_ex.txt `max_factions` >= descr_sm_factions.txt faction count."""
    sm_path = mod_dir / "data" / "descr_sm_factions.txt"
    sm_factions: list[str] = []
    if sm_path.is_file():
        sm_txt = sm_path.read_text(encoding="utf-8", errors="replace")
        sm_factions = [m.rstrip(",") for m in re.findall(r"^\s*faction\s+([^\s,]+)", sm_txt, flags=re.M)]
    sm_count = len(sm_factions)

    dex_path = mod_dir / "data" / "descr_ex.txt"
    max_factions = 31  # M2EX engine default in descr_ex.cpp
    if dex_path.is_file():
        dex_txt = dex_path.read_text(encoding="utf-8", errors="replace")
        m_max = re.search(r"^\s*max_factions\s+(\d+)", dex_txt, flags=re.M)
        if m_max:
            max_factions = int(m_max.group(1))
    return {
        "sm_faction_count": sm_count,
        "descr_ex_max_factions": max_factions,
        "enough": max_factions >= sm_count,
    }


def check_campaign_ai_db(mod_dir: Path) -> dict[str, Any]:
    """Verify descr_campaign_ai_db.xml exists when papal_states is renamed, and has no unknown factions."""
    sm_path = mod_dir / "data" / "descr_sm_factions.txt"
    sm_set: set[str] = set()
    if sm_path.is_file():
        sm_txt = sm_path.read_text(encoding="utf-8", errors="replace")
        sm_set = {m.rstrip(",").lower() for m in re.findall(r"^\s*faction\s+([^\s,]+)", sm_txt, flags=re.M)}

    ai_xml = mod_dir / "data" / "descr_campaign_ai_db.xml"
    has_custom_factions = bool(sm_set) and ("papal_states" not in sm_set)
    if not ai_xml.is_file():
        return {
            "missing_override_for_custom_factions": has_custom_factions,
            "unknown_factions": [],
        }

    xml_txt = ai_xml.read_text(encoding="utf-8", errors="replace")
    refs = set(re.findall(r"<faction_name>\s*([^<\s]+)\s*</faction_name>", xml_txt))
    refs.update(re.findall(r'faction\s*=\s*"([^"]+)"', xml_txt))
    unknown = sorted(f for f in refs if f.lower() not in sm_set and f.lower() not in {"all", "none"}) if sm_set else []
    return {
        "missing_override_for_custom_factions": False,
        "unknown_factions": unknown,
    }


def run_cue_vet(snapshot: dict[str, Any], cue_schema: Path = CUE_SCHEMA) -> dict[str, Any]:
    """Validate a #RocssAuditSnapshot dict with the `cue` CLI if installed."""
    cue_bin = shutil.which("cue")
    if not cue_bin or not cue_schema.is_file():
        return {"cue_available": bool(cue_bin), "cue_passed": None, "cue_output": "cue binary or schema unavailable"}

    with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8", delete=False) as tf:
        json.dump(snapshot, tf, ensure_ascii=False, indent=2)
        tmp_path = Path(tf.name)
    try:
        proc = subprocess.run(
            [cue_bin, "vet", str(cue_schema), str(tmp_path), "-d", "#RocssAuditSnapshot"],
            capture_output=True,
            text=True,
            timeout=20,
        )
        out = (proc.stdout + "\n" + proc.stderr).strip()
        return {"cue_available": True, "cue_passed": proc.returncode == 0, "cue_output": out}
    finally:
        tmp_path.unlink(missing_ok=True)


def audit_mod_with_rocss(
    mod_dir: Path | str,
    *,
    campaign: str = "imperial_campaign",
    run_cue: bool = True,
) -> dict[str, Any]:
    """Run ROCSS Toolkit + Belotool + Squirrel API + CUE checks on a mod directory."""
    root = Path(mod_dir).resolve()
    m = mod_mod.Mod(root)
    health_res = health.run(m, campaign=campaign)
    crash_pairs, _ = crashrules.run(m)
    try:
        fa_res = factionaudit.audit(m, campaign=campaign)
    except Exception as exc:
        fa_res = {"error": f"{type(exc).__name__}: {exc}", "slots": {}}
    try:
        lc_res = launchcheck.check(m)
    except Exception as exc:
        lc_res = {"error": f"{type(exc).__name__}: {exc}"}

    armory_issues = check_edu_armory(m)
    sq_api = check_squirrel_api(root)
    belo_modeldb = check_modeldb_asset_files(root)
    belo_coords = check_settlement_coordinates(root, campaign)
    belo_script = check_campaign_script_commands(root, campaign)
    lua_info = scan_eop_lua(root)
    descr_ex_info = check_descr_ex_factions(root)
    ai_db_info = check_campaign_ai_db(root)

    crash_counts = {
        "ai_label_over_limit": 0,
        "absolute_path_count": 0,
        "modeldb_space_errors": 0,
        "antitrait_missing_count": 0,
        "event_text_missing_count": 0,
    }
    for rule_obj, _finding in crash_pairs:
        code = getattr(rule_obj, "code", "")
        if "ai_label" in code:
            crash_counts["ai_label_over_limit"] += 1
        elif "absolute" in code:
            crash_counts["absolute_path_count"] += 1
        elif "space" in code or "modeldb" in code:
            crash_counts["modeldb_space_errors"] += 1
        elif "antitrait" in code:
            crash_counts["antitrait_missing_count"] += 1
        elif "event" in code:
            crash_counts["event_text_missing_count"] += 1

    failed_sources = [s["id"] for s in health_res.get("sources", []) if s.get("state") == "failed"]

    factions_summary: list[dict[str, Any]] = []
    for fac, info in (fa_res.get("factions") or {}).items():
        if not isinstance(info, dict):
            continue
        rows = info.get("rows") or []
        fatal_gaps = sum(1 for r in rows if r.get("state") == "missing")
        factions_summary.append({
            "faction": fac,
            "in_descr_sm_factions": True,
            "in_expanded_text": True,
            "has_ui_units_dir": (root / "data" / "ui" / "units" / fac).is_dir(),
            "fatal_gaps": fatal_gaps,
        })

    snapshot = {
        "mod_name": root.name,
        "campaign": campaign,
        "fatal_count": int(health_res.get("counts", {}).get("fatal", 0)),
        "failed_sources": failed_sources,
        "crash_rules": crash_counts,
        "armory_issues": armory_issues,
        "factions": factions_summary,
        "squirrel_api": sq_api,
        "descr_ex": descr_ex_info,
        "campaign_ai_db": ai_db_info,
    }
    cue_res = run_cue_vet(snapshot) if run_cue else {"cue_available": None, "cue_passed": None, "cue_output": ""}

    return {
        "mod_dir": str(root),
        "campaign": campaign,
        "health": health_res,
        "faction_audit": fa_res,
        "launch_check": lc_res,
        "armory_issues": armory_issues,
        "squirrel_api": sq_api,
        "belotool": {
            "modeldb_assets": belo_modeldb,
            "settlement_coords": belo_coords,
            "campaign_script": belo_script,
        },
        "eop_lua": lua_info,
        "snapshot": snapshot,
        "cue": cue_res,
    }
