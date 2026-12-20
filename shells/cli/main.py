"""Command-line interface for M2EX-Mod-Factory (`factory`)."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from m2tw_core.backup import pack_cloud_backup
from m2tw_indexer.catalog import enrich_units_catalog_from_cas
from m2tw_core.config import FactoryConfig
from orchestrator.convert import convert_mod_to_m2ex
from m2tw_indexer.diff import diff_mod_indexes
from m2tw_core.doctor import run_configure, run_doctor
from m2tw_indexer.fetch_url import download_mod_url
from m2tw_core.fonts import setup_fonts
from m2tw_indexer.gc import gc_orphaned_objects, remove_mod_index
from m2tw_indexer.ingest import ingest_mod, ingest_packs_dir
from orchestrator.project import build_project, init_project
from m2tw_indexer.reconstruct import reconstruct_mod
from m2tw_atlas.reskin import (
    extract_texture_to_png,
    generate_ug_reskin_bundle,
    make_tga_unit_card,
    pack_png_to_texture,
)
from m2tw_linter.validate import validate_mod_dir


def _emit(payload: dict[str, Any], as_json: bool, human_lines: list[str]) -> None:
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for line in human_lines:
            print(line)


def _cmd_config(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    if args.config_action == "show":
        d = cfg.to_dict()
        lines = [
            f"Config source : {d['config_source'] or '(built-in default)'}",
            f"factory_root  : {d['paths']['factory_root']}",
            f"data_vault    : {d['paths']['data_vault']}",
            f"media_vault   : {d['paths']['media_vault']}",
            f"inbox         : {d['paths']['inbox']}",
            f"projects      : {d['paths']['projects']}",
            f"game_root     : {d['paths']['game_root']}",
            f"m2ex_exe      : {d['paths']['m2ex_exe']}",
            f"workers       : {d['defaults']['workers']}",
        ]
        _emit(d, args.json, lines)
        return 0

    if args.config_action == "set":
        data = cfg.to_dict()
        key = args.key
        val = args.value
        if key in data["paths"] and key != "factory_root":
            data["paths"][key] = val
        elif key in data["defaults"]:
            data["defaults"][key] = int(val)
        else:
            print(f"ERROR: Unknown config key '{key}'", file=sys.stderr)
            return 2
        out_path = cfg.factory_root / "factory.config.local.json"
        data.pop("config_source", None)
        data["paths"].pop("factory_root", None)
        out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        _emit({"saved": str(out_path), "key": key, "value": val}, args.json, [f"Saved {key} = {val} -> {out_path}"])
        return 0

    return 1


def _cmd_ingest(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    if args.from_packs:
        report = ingest_packs_dir(
            packs_dir=args.source,
            mod_name=args.name,
            version=args.ver,
            config=cfg,
            commit=args.commit,
            official_base=args.official_base or True,
            index_only=args.index_only,
            notes=args.notes or "",
        )
    else:
        report = ingest_mod(
            source_dir=args.source,
            mod_name=args.name,
            version=args.ver,
            config=cfg,
            commit=args.commit,
            purge=args.purge,
            patch_of=args.patch_of,
            delete_paths=args.delete or [],
            official_base=args.official_base,
            notes=args.notes or "",
            workers=args.workers or cfg.workers,
        )
    mb = report.total_bytes / (1024 * 1024)
    saved_mb = report.dedup_saved_bytes / (1024 * 1024)
    lines = [
        f"=== factory ingest ({report.mode}, tier={report.tier}) : {report.mod_id} ===",
        f"Source       : {report.source_dir}",
    ]
    if report.parent_mod_id:
        lines.append(
            f"Patch lineage: {report.parent_mod_id} -> {report.mod_id} "
            f"(+{report.patch_added} added, ~{report.patch_overwritten} overwritten, -{report.patch_deleted} deleted)"
        )
    lines += [
        f"Scanned      : {report.total_scanned} files ({mb:.1f} MB), ignored {report.ignored_files}",
        f"Split        : data={report.data_files} | media={report.media_files}",
        f"CAS Objects  : new={report.new_objects} | dedup={report.dedup_objects} (saved {saved_mb:.1f} MB)",
        f"Unit Quality : total={report.units_total} | Grade A={report.units_grade_a} | B={report.units_grade_b} | C={report.units_grade_c}",
    ]
    if report.index_path:
        lines.append(f"Index written: {report.index_path} (verified {report.verified_objects} objects)")
    if report.purged_source:
        lines.append("Source purged: YES (verified 100% in CAS before removal)")
    _emit(report.to_dict(), args.json, lines)
    return 0


def _cmd_reconstruct(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    report = reconstruct_mod(
        mod_id=args.mod_id,
        output_dir=args.out,
        config=cfg,
        clean_stray=args.clean_stray,
        verify=args.verify,
        workers=args.workers or cfg.workers,
        mode=args.mode,
        ui_lang=args.lang,
    )
    if report.missing_objects:
        lines = [
            f"ERROR: Cannot reconstruct {report.mod_id} — missing {len(report.missing_objects)} CAS object(s):",
            *[f"  - {m}" for m in report.missing_objects[:10]],
        ]
        _emit(report.to_dict(), args.json, lines)
        return 1
    lines = [
        f"=== factory reconstruct ({report.mode}) : {report.mod_id} ===",
        f"Output   : {report.output_dir}",
        f"Restored : {report.total_files} total (written={report.written_files}, unchanged={report.skipped_unchanged}, removed_stray={report.removed_stray_files})",
    ]
    if report.m2ex_report:
        mr = report.m2ex_report
        lines += [
            f"M2EX Fix : quarantined={len(mr.get('quarantined_32bit', []))}, utf16_fixed={len(mr.get('text_files_fixed', []))}, scripts={', '.join(mr.get('generated_scripts', []))}",
            f"Validate : {'PASS' if mr.get('validation', {}).get('ok') else 'FAIL'} | Report: {mr.get('report_path')}",
        ]
    _emit(report.to_dict(), args.json, lines)
    return 0


def _cmd_init(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    res = init_project(
        project_dir=args.project_dir,
        base_mod_id=args.base,
        config=cfg,
        profile_name=args.profile,
        git_init=not args.no_git,
    )
    lines = [
        f"=== factory init : {res['project_dir']} ===",
        f"Base index     : {res['base_index']}",
        f"Default profile: {res['default_profile']}",
        f"Default output : {res['default_output_dir']}",
        f"Git initialized: {res['git_initialized']}",
    ]
    _emit(res, args.json, lines)
    return 0


def _cmd_build(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    res = build_project(
        project_dir=args.project_dir,
        profile_name=args.profile,
        config=cfg,
        output_override=args.out,
        workers=args.workers or cfg.workers,
    )
    lines = [
        f"=== factory build : {res.profile_name} ===",
        f"Base     : {res.base_index} (written={res.base_written}, unchanged={res.base_skipped})",
        f"Layers   : {', '.join(res.layers_applied) or '(none)'} (written={res.layer_files_written}, unchanged={res.layer_files_skipped})",
        f"Output   : {res.output_dir} (removed_stray={res.removed_stray_files})",
    ]
    _emit(res.to_dict(), args.json, lines)
    return 0


def _cmd_validate(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    res = validate_mod_dir(args.mod_dir, cfg)
    lines = [
        f"=== factory validate : {res.mod_dir} ===",
        f"Status   : {'PASS' if res.ok else 'FAIL'} (errors={len(res.errors)}, warnings={len(res.warnings)}, official_fallback={res.official_fallback_entries})",
    ]
    for e in res.errors[:20]:
        lines.append(f"  [ERROR]   ({e['category']}) {e['message']}")
    for w in res.warnings[:20]:
        lines.append(f"  [WARNING] ({w['category']}) {w['message']}")
    _emit(res.to_dict(), args.json, lines)
    return 0 if res.ok else 1


def _cmd_diff(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    report = diff_mod_indexes(args.mod_a, args.mod_b, cfg)
    lines = [
        f"=== factory diff : {report.from_mod} -> {report.to_mod} ===",
        f"Unchanged      : {report.unchanged_count}",
        f"Added          : {len(report.added)}",
        f"Removed        : {len(report.removed)}",
        f"Modified data  : {len(report.modified_data)}",
        f"Modified media : {len(report.modified_media)}",
    ]
    for label, items in (("Modified data", report.modified_data), ("Added", report.added), ("Removed", report.removed)):
        if items:
            lines.append(f"  [{label}] sample: {', '.join(items[:8])}")
    _emit(report.to_dict(), args.json, lines)
    return 0


def _cmd_list_indexes(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    idx_files = sorted(cfg.indexes_dir.glob("*.json")) if cfg.indexes_dir.is_dir() else []
    mods = [p.stem for p in idx_files]
    _emit({"indexes": mods}, args.json, [f"Indexed mods ({len(mods)}):"] + [f"  - {m}" for m in mods])
    return 0


def _cmd_doctor(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    rep = run_doctor(cfg, fix=args.fix)
    status_tag = {"pass": "PASS", "warn": "WARN", "fail": "FAIL"}
    lines = [
        "=== factory doctor : Environment Readiness ===",
        f"Core CLI : {'READY' if rep.core_ready else 'NOT READY'} | Windows GUI : {'READY' if rep.gui_ready else 'MISSING DEPS'}",
    ]
    for c in rep.checks:
        detail = f" ({c.detail})" if c.detail else ""
        lines.append(f"  [{status_tag.get(c.status, c.status)}] {c.category:<12} | {c.message}{detail}")
    if rep.next_actions:
        lines.append("Recommended next steps:")
        for act in rep.next_actions:
            lines.append(f"  -> {act}")
    _emit(rep.to_dict(), args.json, lines)
    if args.strict:
        return 0 if (rep.ok and rep.gui_ready and not any(c.status == "warn" for c in rep.checks)) else 1
    return 0 if rep.ok else 1


def _cmd_configure(args: argparse.Namespace, cfg: FactoryConfig) -> int:
    import subprocess

    res = run_configure(
        cfg,
        workspace_root=args.workspace,
        game_root=args.game_root,
        m2ex_exe=args.m2ex_exe,
        output_path=args.out,
        apply=not args.dry_run,
    )
    if args.install and not args.dry_run:
        missing_pip = res["install_plan"].get("missing_pip_packages", [])
        if missing_pip:
            subprocess.run([sys.executable, "-m", "pip", "install", *missing_pip], check=False)
            res = run_configure(
                cfg,
                workspace_root=args.workspace,
                game_root=args.game_root,
                m2ex_exe=args.m2ex_exe,
                output_path=args.out,
                apply=True,
            )

    gi = res["game_install"]
    tools = res["optional_tools"]
    plan = res["install_plan"]
    lines = [
        "=== factory configure : Unified Workspace Setup ===",
        f"Workspace    : {res['workspace']}",
        f"Game Install : {gi['game_root'] or '(not detected)'}",
        f"M2EX.exe     : {gi['m2ex_exe'] or '(not detected)'}",
        f"Config File  : {res['config_path'] or '(dry-run, not written)'}",
        "Optional Tools:",
    ]
    for name, info in tools.items():
        tag = "READY" if info["available"] else "MISSING"
        detail = f" ({info['path']})" if info["path"] else ""
        lines.append(f"  [{tag:<7}] {name:<10} - {info['purpose']}{detail}")
    if plan["steps"]:
        lines.append(f"Install Plan ({plan['missing_count']} missing):")
        for step in plan["steps"]:
            lines.append(f"  -> [{step['kind']}] {step['target']}: {step['command']}")
    else:
        lines.append("Install Plan : All core packages and optional tools are ready.")
    _emit(res, args.json, lines)
    return 0 if res["ok"] else 1


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="factory", description="M2EX-Mod-Factory CLI")
    p.add_argument("--config", help="Path to factory.config.json")
    p.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    sub = p.add_subparsers(dest="command", required=True)

    # config
    pc = sub.add_parser("config", help="Show or edit M2EX-Mod-Factory paths configuration")
    csub = pc.add_subparsers(dest="config_action", required=True)
    csub.add_parser("show", help="Display resolved paths and config source")
    pcs = csub.add_parser("set", help="Set a config key in factory.config.local.json")
    pcs.add_argument("key")
    pcs.add_argument("value")

    # ingest
    pi = sub.add_parser("ingest", help="Dissect a mod folder, .zip/.7z/.rar/.exe archive, patch, or .pack dir")
    pi.add_argument("source", help="Path to source mod folder, archive/.exe, or packs/ dir")
    pi.add_argument("--name", required=True, help="Logical mod name (e.g., ROCSS, 1648, vanilla)")
    pi.add_argument("--ver", required=True, help="Version tag (e.g., 2026-11-25, 2.1)")
    pi.add_argument("--commit", action="store_true", help="Write objects and index (omit for safe dry-run)")
    pi.add_argument("--purge", action="store_true", help="Delete source after 100%% CAS verification")
    pi.add_argument("--patch-of", help="Parent mod_id to apply this patch on top of (e.g., 1648@2.0)")
    pi.add_argument("--delete", action="append", help="Relative file path removed by this patch (repeatable)")
    pi.add_argument("--from-packs", action="store_true", help="Stream-ingest directly from M2TW .pack files")
    pi.add_argument("--index-only", action="store_true", help="With --from-packs: index paths only without copying binary bytes")
    pi.add_argument("--official-base", action="store_true", help="Mark as official Steam base (excluded from cloud backup)")
    pi.add_argument("--notes", default="", help="Optional notes stored in index")
    pi.add_argument("--workers", type=int, default=0, help="Parallel hashing threads")

    # reconstruct
    pr = sub.add_parser("reconstruct", help="Reconstruct an indexed mod in raw (bit-for-bit) or m2ex (normalized) mode")
    pr.add_argument("mod_id")
    pr.add_argument("--out", required=True)
    pr.add_argument("--mode", choices=["raw", "m2ex"], default="raw", help="raw: exact original restore; m2ex: apply M2EX x64 normalization")
    pr.add_argument("--lang", choices=["zh-TW", "ja", "en"], help="With --mode m2ex: optionally install cached FreeType fonts")
    pr.add_argument("--clean-stray", action="store_true")
    pr.add_argument("--verify", action="store_true")
    pr.add_argument("--workers", type=int, default=0)

    # init
    pinit = sub.add_parser("init", help="Scaffold a new Private Mod Project from an indexed base")
    pinit.add_argument("project_dir")
    pinit.add_argument("--base", required=True, help="Base mod_id (e.g., ROCSS@2026-11-25)")
    pinit.add_argument("--profile", default="dev", help="Initial profile name")
    pinit.add_argument("--no-git", action="store_true")

    # build
    pb = sub.add_parser("build", help="Incrementally assemble a playable M2EX mod from a project profile")
    pb.add_argument("project_dir")
    pb.add_argument("--profile", default="dev")
    pb.add_argument("--out", help="Optional output directory override")
    pb.add_argument("--workers", type=int, default=0)

    # validate
    pv = sub.add_parser("validate", help="Run pre-launch static checks on an assembled mod directory")
    pv.add_argument("mod_dir")

    # lint (standalone zero-SQLite linter)
    plint = sub.add_parser("lint", help="Run stateless, zero-SQLite static lint checks on a mod directory")
    plint.add_argument("mod_dir")

    # diff
    pd = sub.add_parser("diff", help="Diff two ingested mod indexes")
    pd.add_argument("mod_a")
    pd.add_argument("mod_b")

    # list
    sub.add_parser("list", help="List all ingested mod indexes in m2ex-data-vault")

    # doctor
    pdoc = sub.add_parser("doctor", help="Verify Python runtime, requirements.txt packages, tools, config, and vaults")
    pdoc.add_argument("--fix", action="store_true", help="Create missing vault directories and local config from example")
    pdoc.add_argument("--strict", action="store_true", help="Return non-zero exit code if any warning is present")

    # configure
    pconf = sub.add_parser("configure", help="Guided setup wizard: detect game, check tools, and write factory.config.json")
    pconf.add_argument("--workspace", help="Unified workspace root directory (hides internal vault layout)")
    pconf.add_argument("--game-root", help="Override auto-detected Medieval II: Total War directory")
    pconf.add_argument("--m2ex-exe", help="Override auto-detected M2EX.exe path")
    pconf.add_argument("--out", help="Output path for factory.config.json")
    pconf.add_argument("--dry-run", action="store_true", help="Inspect environment and install plan without writing files")
    pconf.add_argument("--install", action="store_true", help="Install missing required Python GUI packages via pip")

    # catalog
    pcat = sub.add_parser("catalog", help="Manage semantic unit/art catalog")
    catsub = pcat.add_subparsers(dest="catalog_action", required=True)
    catsub.add_parser("enrich", help="Enrich & dual-grade units_catalog.json (.mesh polycounts, stats, cards) from CAS")

    # setup-fonts
    pfnt = sub.add_parser("setup-fonts", help="Download open-source Noto Serif/Sans TC & JP fonts into asset-vault/fonts/")
    pfnt.add_argument("--force", action="store_true", help="Re-download fonts even if already cached")

    # fetch-url
    pfu = sub.add_parser("fetch-url", help="Download a direct Mod archive URL into inbox/ and optionally ingest into CAS")
    pfu.add_argument("url", help="Direct archive URL (.zip/.7z/.rar/.exe)")
    pfu.add_argument("--name", required=True, help="Logical mod name")
    pfu.add_argument("--ver", default="1.0", help="Version tag")
    pfu.add_argument("--no-ingest", action="store_true", help="Download to inbox/ only without auto-ingesting")
    pfu.add_argument("--purge", action="store_true", help="Purge downloaded archive after 100%% CAS verification")
    pfu.add_argument("--patch-of", help="Parent mod_id if this archive is a patch")

    # pack (cloud incremental backup)
    ppk = sub.add_parser("pack", help="Incrementally pack non-official asset-vault objects into chunked .7z cloud backups")
    ppk.add_argument("--dry-run", action="store_true", help="Report pending objects & size without creating archives")
    ppk.add_argument("--volume-mb", type=int, default=2000, help="Max volume size in MB (default: 2000)")
    ppk.add_argument("--include-m2ex", action="store_true", help="Also snapshot M2EX.exe & engine DLLs")

    # harvest-official (extract missing vanilla + 4 DLC assets from .pack)
    pho = sub.add_parser("harvest-official", help="Extract vanilla + 4 DLC .mesh/.texture/.cas assets from official .pack archives")
    pho.add_argument("--kinds", default="mesh,texture", help="Comma-separated extensions to harvest (default: mesh,texture)")
    pho.add_argument("--scope", choices=["referenced", "all"], default="referenced", help="referenced: only indexed missing assets; all: every matching asset in official packs")
    pho.add_argument("--dry-run", action="store_true", help="Report file count and MB size without writing to asset-vault")
    pho.add_argument("--rebuild-db", action="store_true", help="Rebuild factory.db after harvesting")

    # reskin (texture <-> png, ug0/ug1/ug2, TGA card)
    prs = sub.add_parser("reskin", help="M2TW .texture <-> .png, ug0/ug1/ug2 armour reskinning, and TGA unit cards")
    rsub = prs.add_subparsers(dest="reskin_action", required=True)
    r_ext = rsub.add_parser("extract", help="Convert M2TW .texture/.dds to editable .png")
    r_ext.add_argument("source")
    r_ext.add_argument("--out", required=True)
    r_pk = rsub.add_parser("pack", help="Pack edited .png back into M2TW .texture")
    r_pk.add_argument("source")
    r_pk.add_argument("--out", required=True)
    r_pk.add_argument("--template", help="Optional original .texture to copy 48-byte M2TW header from")
    r_ug = rsub.add_parser("make-ug", help="Generate ug0/ug1/ug2 armour-upgrade .texture variants")
    r_ug.add_argument("source", help="Source .texture/.dds/.png file")
    r_ug.add_argument("--out-dir", required=True)
    r_ug.add_argument("--name", required=True, help="Output slug name")
    r_ug.add_argument("--tint", default="#1d3557", help="Faction tint hex colour (e.g. #1d3557)")
    r_ug.add_argument("--strength", type=float, default=0.30, help="Tint strength 0.0-0.85")
    r_ug.add_argument("--heraldry", help="Optional transparent PNG coat-of-arms to composite")
    r_cd = rsub.add_parser("make-card", help="Format artwork PNG/JPG into M2EX 32-bit RGBA .tga unit card")
    r_cd.add_argument("source")
    r_cd.add_argument("--out", required=True)

    # convert-m2ex
    pcv = sub.add_parser("convert-m2ex", help="Convert a legacy M2TW folder, archive, or CAS mod_id into an M2EX-ready mod")
    pcv.add_argument("source", help="Path to legacy mod folder, .zip/.7z/.rar/.exe archive, or CAS mod_id")
    pcv.add_argument("--name", required=True, help="Target M2EX mod folder name (e.g., 1648_M2EX)")
    pcv.add_argument("--out", help="Optional output directory override (default: <game_root>/mods/<name>)")
    pcv.add_argument("--lang", choices=["zh-TW", "ja", "en"], help="Optional locale to install cached FreeType fonts")
    pcv.add_argument("--no-fix-text", action="store_true", help="Skip converting non-UTF-16LE data/text/*.txt")

    # remove-mod & gc (storage cleanup)
    prm = sub.add_parser("remove-mod", help="Remove an unwanted Mod Index & catalog entries and reclaim orphaned CAS objects")
    prm.add_argument("mod_id", help="Indexed mod_id to remove (e.g., DLV_ext@local)")
    prm.add_argument("--commit", action="store_true", help="Actually delete index & orphaned objects (default is safe dry-run)")
    prm.add_argument("--force", action="store_true", help="Force removal even if referenced by a project")
    prm.add_argument("--no-gc", action="store_true", help="Skip orphaned CAS object garbage collection")

    pgc = sub.add_parser("gc", help="Garbage-collect orphaned CAS objects not referenced by any remaining index")
    pgc.add_argument("--commit", action="store_true", help="Actually delete orphaned objects (default is safe dry-run)")

    # migrate (M0/M1 data-layer migration)
    pmg = sub.add_parser("migrate", help="v2 data-layer migration: preflight, snapshot, indexes")
    mgsub = pmg.add_subparsers(dest="migrate_action", required=True)
    mgsub.add_parser("preflight", help="M0: verify every indexed CAS object exists with expected size (no re-hash)")
    pms = mgsub.add_parser("snapshot", help="M0: commit + tag the private data-vault repo so M1 is reversible")
    pms.add_argument("--tag", default="pre-v2-migration")
    pmi = mgsub.add_parser("indexes", help="M1: upgrade mod indexes v1 -> v2 (schema_version, engine); dry-run by default")
    pmi.add_argument("--commit", action="store_true")

    # db (derived SQLite layer)
    pdb = sub.add_parser("db", help="Derived SQLite layer (rebuildable): rebuild, stats, query, reverse, recommend")
    dbsub = pdb.add_subparsers(dest="db_action", required=True)
    dbsub.add_parser("rebuild", help="Drop and rebuild db/factory.db from indexes (+ transitional catalog units)")
    dbsub.add_parser("stats", help="Row counts and dedup statistics")
    pdq = dbsub.add_parser("query", help="Run a read-only SQL query")
    pdq.add_argument("sql")
    pdr = dbsub.add_parser("reverse", help="Which files/atoms/units use this sha256?")
    pdr.add_argument("sha256")
    pdc = dbsub.add_parser("recommend", help="Recommend donor units: hard animation-set filter, soft culture score")
    pdc.add_argument("--anim", action="append", required=True, help="Required animation/skeleton name, e.g. fs_swordsman (repeatable)")
    pdc.add_argument("--culture", action="append", default=[], help="Preferred culture tag (repeatable)")
    pdc.add_argument("--limit", type=int, default=20)

    # ingest-m2ex
    pm2ex = sub.add_parser("ingest-m2ex", help="Ingest M2EX engine & extension files into m2ex@<version> and manifests/m2ex_version.json")
    pm2ex.add_argument("--game-root", help="Path to M2TW/M2EX game root (defaults to config game_root)")
    pm2ex.add_argument("--release", help="Official release label (default: REX/M2EX HD Hotfix #1)")
    pm2ex.add_argument("--remark", help="Optional changelog remark override")
    pm2ex.add_argument("--dry-run", action="store_true", help="Inspect and report without writing CAS objects, index, or manifest")

    # upgrade-textures
    pupg = sub.add_parser("upgrade-textures", help="Auto-export material-upgraded `.texture` files strictly by SHA-256")
    pupg.add_argument("--out", required=True, help="Output mod overlay directory")
    pupg.add_argument("--scope", choices=("unit_relations", "all_vanilla"), default="unit_relations", help="Texture selection scope")
    pupg.add_argument("--size", type=int, default=0, help="Target square resolution (e.g. 1024, 2048, 4096; 0 = keep native)")
    pupg.add_argument("--normal-strength", type=float, default=1.35, help="Normal map slope multiplier")
    pupg.add_argument("--specular-boost", type=float, default=1.35, help="Normal map alpha specular multiplier")
    pupg.add_argument("--limit", type=int, default=0, help="Process at most N unique SHA blobs (for benchmark)")
    pupg.add_argument("--workers", type=int, default=4, help="Parallel worker threads")
    pupg.add_argument("--dry-run", action="store_true", help="Benchmark/process in memory without writing files")

    # pack-attachments
    ppa = sub.add_parser("pack-attachments", help="Compile a JSON recipe of weapon/shield patches into 1-2 shared AttachmentSets .texture atlases")
    ppa.add_argument("recipe", help="Path to attachment recipe JSON")
    ppa.add_argument("--out", required=True, help="Output directory for .texture atlases and manifest JSON")
    ppa.add_argument("--compression", choices=("DXT1", "DXT5", "RGBA8"), default="DXT5", help="DDS compression format (default: DXT5)")
    ppa.add_argument("--atlas-width", type=int, default=1024, help="Initial atlas width (default: 1024)")
    ppa.add_argument("--max-size", type=int, default=2048, help="Max atlas dimension before spillover (default: 2048)")

    # gui
    pgui = sub.add_parser("gui", help="Launch M2EX-Mod-Factory Desktop or LAN Web GUI")
    pgui.add_argument("--browser", action="store_true", help="Open in local default web browser instead of pywebview")
    pgui.add_argument("--web", action="store_true", help="Run headless web server mode (ideal for LAN/tablet or Linux server)")
    pgui.add_argument("--host", default="127.0.0.1", help="Bind host (use 0.0.0.0 for LAN/tablet access)")
    pgui.add_argument("--port", type=int, default=0, help="HTTP port (default: 8765 in --web mode, random free port otherwise)")

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    cfg = FactoryConfig.load(args.config)

    if args.command == "config":
        return _cmd_config(args, cfg)
    if args.command == "ingest":
        return _cmd_ingest(args, cfg)
    if args.command == "reconstruct":
        return _cmd_reconstruct(args, cfg)
    if args.command == "init":
        return _cmd_init(args, cfg)
    if args.command == "build":
        return _cmd_build(args, cfg)
    if args.command == "validate":
        return _cmd_validate(args, cfg)
    if args.command == "diff":
        return _cmd_diff(args, cfg)
    if args.command == "list":
        return _cmd_list_indexes(args, cfg)
    if args.command == "doctor":
        return _cmd_doctor(args, cfg)
    if args.command == "configure":
        return _cmd_configure(args, cfg)
    if args.command == "catalog":
        if args.catalog_action == "enrich":
            res = enrich_units_catalog_from_cas(cfg)
            _emit(
                res,
                args.json,
                [
                    f"Enriched {res.get('enriched', 0)} units ({res.get('cards_found', 0)} TGA cards matched)",
                    f"Mesh grades (3D polycount): {res.get('mesh_grades')}",
                    f"Skin grades (textures)    : {res.get('skin_grades')} | Reskin candidates: {res.get('reskin_candidates')}",
                ],
            )
            return 0
    if args.command == "setup-fonts":
        res = setup_fonts(cfg, force=args.force)
        lines = [
            f"Fonts directory: {res['fonts_dir']}",
            f"Downloaded     : {', '.join(res['downloaded']) or '(none)'}",
            f"Already cached : {', '.join(res['skipped']) or '(none)'}",
        ]
        if res["errors"]:
            lines.append(f"Errors         : {res['errors']}")
        _emit(res, args.json, lines)
        return 0 if not res["errors"] else 1
    if args.command == "fetch-url":
        try:
            saved = download_mod_url(args.url, cfg.inbox_dir)
            payload: dict[str, Any] = {"saved_path": str(saved)}
            lines = [f"Downloaded: {saved}"]
            if not args.no_ingest:
                rep = ingest_mod(
                    source_dir=saved,
                    mod_name=args.name,
                    version=args.ver,
                    config=cfg,
                    commit=True,
                    purge=args.purge,
                    patch_of=args.patch_of,
                    notes=f"Fetched from {args.url}",
                    workers=cfg.workers,
                )
                cat_res = enrich_units_catalog_from_cas(cfg)
                payload["ingest"] = rep.to_dict()
                payload["catalog"] = cat_res
                lines.append(f"Ingested {rep.mod_id}: {rep.total_scanned} files, {rep.units_total} units")
            _emit(payload, args.json, lines)
            return 0
        except Exception as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
    if args.command == "pack":
        rep = pack_cloud_backup(
            cfg,
            dry_run=args.dry_run,
            volume_mb=args.volume_mb,
            include_m2ex=args.include_m2ex,
        )
        mb = rep.new_objects_bytes / (1024 * 1024)
        lines = [
            f"=== factory pack ({rep.mode}) ===",
            f"Third-party objects : {rep.total_third_party_objects} (already backed up: {rep.already_backed_up})",
            f"Pending new objects : {rep.new_objects_count} ({mb:.1f} MB)",
            f"Backup directory    : {rep.backup_dir}",
        ]
        if rep.archive_files:
            lines.append(f"Archives created    : {', '.join(rep.archive_files)}")
        if rep.m2ex_archive:
            lines.append(f"M2EX snapshot       : {rep.m2ex_archive}")
        _emit(rep.to_dict(), args.json, lines)
        return 0
    if args.command == "harvest-official":
        from m2tw_indexer.pack_harvest import harvest_official_packs

        kinds = tuple(k.strip().lower() for k in args.kinds.split(",") if k.strip())
        res = harvest_official_packs(
            cfg,
            kinds=kinds,
            scope=args.scope,
            dry_run=args.dry_run,
            rebuild=args.rebuild_db,
        )
        lines = [
            f"{'[DRY-RUN] ' if res['dry_run'] else ''}Official harvest ({res['scope']}, {','.join(res['kinds'])}): "
            f"{res['total_extracted']} files ({res['total_mb']} MB), skipped={res['total_skipped_existing']}"
        ]
        for mid, mstat in res["per_mod"].items():
            lines.append(f"  {mid}: {mstat['extracted']} files ({mstat['bytes']/(1024*1024):.2f} MB)")
        _emit(res, args.json, lines)
        return 0
    if args.command == "reskin":
        if args.reskin_action == "extract":
            res = extract_texture_to_png(args.source, args.out)
            _emit(res, args.json, [f"Extracted {res['width']}x{res['height']} -> {res['output_png']}"])
            return 0
        if args.reskin_action == "pack":
            res = pack_png_to_texture(args.source, args.out, template_texture=args.template)
            _emit(res, args.json, [f"Packed {res['width']}x{res['height']} ({res['bytes']} B) -> {res['output_texture']}"])
            return 0
        if args.reskin_action == "make-ug":
            from pathlib import Path

            res = generate_ug_reskin_bundle(
                Path(args.source).read_bytes(),
                args.out_dir,
                args.name,
                tint_hex=args.tint,
                tint_strength=args.strength,
                heraldry_path=args.heraldry,
            )
            _emit(res, args.json, [f"Generated ug0/ug1/ug2 for {res['base_name']} -> {args.out_dir}"])
            return 0
        if args.reskin_action == "make-card":
            res = make_tga_unit_card(args.source, args.out)
            _emit(res, args.json, [f"Created TGA unit card ({res['width']}x{res['height']}) -> {res['output_tga']}"])
            return 0
    if args.command == "convert-m2ex":
        rep = convert_mod_to_m2ex(
            source=args.source,
            mod_name=args.name,
            config=cfg,
            output_dir=args.out,
            ui_lang=args.lang,
            fix_text_encoding=not args.no_fix_text,
        )
        lines = [
            f"=== factory convert-m2ex : {rep.mod_name} ===",
            f"Output dir        : {rep.output_dir}",
            f"Copied / Junk     : {rep.files_copied} copied, {rep.junk_skipped} junk skipped",
            f"Quarantined 32bit : {len(rep.quarantined_32bit)} ({len(rep.eop_lua_scripts)} EOP Lua script(s))",
            f"Text UTF-16 fixed : {len(rep.text_files_fixed)} file(s)",
            f"Generated scripts : {', '.join(rep.generated_scripts)}",
            f"Validation        : {'PASS' if rep.validation.get('ok') else 'FAIL'} (errors={len(rep.validation.get('errors', []))}, warnings={len(rep.validation.get('warnings', []))})",
            f"Migration report  : {rep.report_path}",
        ]
        _emit(rep.to_dict(), args.json, lines)
        return 0 if rep.validation.get("ok") else 1
    if args.command == "remove-mod":
        try:
            rep = remove_mod_index(
                args.mod_id,
                cfg,
                dry_run=not args.commit,
                force=args.force,
                run_gc=not args.no_gc,
            )
            lines = [
                f"=== factory remove-mod ({rep.mode}) : {rep.mod_id} ===",
                f"Catalog units to remove : {rep.catalog_units_removed}",
            ]
            if rep.gc_report:
                g = rep.gc_report
                mb = g["total_reclaimed_bytes"] / (1024 * 1024)
                lines.append(
                    f"Orphan CAS GC           : data={g['orphan_data_objects']}, media={g['orphan_media_objects']} ({mb:.1f} MB reclaimable)"
                )
            _emit(rep.to_dict(), args.json, lines)
            return 0
        except Exception as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
    if args.command == "gc":
        rep = gc_orphaned_objects(cfg, dry_run=not args.commit)
        mb = rep.total_reclaimed_bytes / (1024 * 1024)
        lines = [
            f"=== factory gc ({rep.mode}) ===",
            f"Live objects   : data={rep.live_data_objects}, media={rep.live_media_objects}",
            f"Orphan objects : data={rep.orphan_data_objects} ({rep.orphan_data_bytes / 1048576:.1f} MB) | "
            f"media={rep.orphan_media_objects} ({rep.orphan_media_bytes / 1048576:.1f} MB) | total={mb:.1f} MB",
        ]
        _emit(rep.to_dict(), args.json, lines)
        return 0
    if args.command == "migrate":
        from m2tw_indexer.migrate import migrate_indexes_to_v2, preflight_cas, snapshot_vault

        if args.migrate_action == "preflight":
            res = preflight_cas(cfg)
            lines = [
                f"=== factory migrate preflight : {'OK' if res['ok'] else 'PROBLEMS'} ===",
                f"Unique objects checked : {res['unique_objects_checked']}",
                f"Missing / size mismatch: {res['missing']} / {res['size_mismatch']}",
            ]
            lines += [f"  {k}: files={v['files']} missing={v['missing']} size_mismatch={v['size_mismatch']} official_index_only={v['skipped_official_index_only']}" for k, v in res["per_index"].items()]
            _emit(res, args.json, lines)
            return 0 if res["ok"] else 1
        if args.migrate_action == "snapshot":
            res = snapshot_vault(cfg, args.tag)
            _emit(res, args.json, [f"Snapshot tag {res.get('tag')} -> {res.get('head')} (tagged={res['tagged']})"])
            return 0 if res["tagged"] else 1
        if args.migrate_action == "indexes":
            res = migrate_indexes_to_v2(cfg, commit=args.commit)
            _emit(res, args.json, [f"Index migration ({res['mode']}): upgrade={len(res['upgraded'])} already_v2={len(res['already_v2'])}"] + [f"  - {m}" for m in res["upgraded"]])
            return 0
    if args.command == "db":
        from m2tw_indexer import db as fdb

        if args.db_action == "rebuild":
            res = fdb.rebuild_db(cfg)
            _emit(res, args.json, [f"=== factory db rebuild ===", *[f"{k}: {v}" for k, v in res.items()]])
            return 0
        conn = fdb.connect(cfg, readonly=True)
        try:
            if args.db_action == "stats":
                res = fdb.stats(conn)
                _emit(res, args.json, [f"{k}: {v}" for k, v in res.items()])
            elif args.db_action == "query":
                rows = [dict(r) for r in conn.execute(args.sql).fetchall()]
                _emit({"rows": rows}, args.json, [json.dumps(r, ensure_ascii=False) for r in rows])
            elif args.db_action == "reverse":
                res = fdb.reverse_lookup(conn, args.sha256.lower())
                _emit(res, args.json, [json.dumps(res, ensure_ascii=False, indent=2)])
            elif args.db_action == "recommend":
                res = fdb.recommend_assets(conn, anim_set=args.anim, culture_tags=args.culture, limit=args.limit)
                _emit({"results": res}, args.json, [f"{r['score']:>5.1f}  {r['mesh_grade'] or '?'}  {r['unit_key']}  {r['unit_id'][:12]}" for r in res])
        finally:
            conn.close()
        return 0
    if args.command == "lint":
        from m2tw_linter.linter import lint_mod_dir

        rep = lint_mod_dir(args.mod_dir)
        lines = [
            f"=== factory lint : {'PASS' if rep.is_valid else 'FAIL'} ===",
            f"Target : {rep.target_path}",
            f"Issues : {len(rep.issues)}",
        ] + [
            f"  [{i.severity.upper()}] {i.rule_id} | {i.source_file}"
            + (f":{i.line_number}" if i.line_number else "")
            + f" | {i.message}"
            for i in rep.issues
        ]
        _emit(rep.to_dict(), args.json, lines)
        return 0 if rep.is_valid else 1
    if args.command == "ingest-m2ex":
        from m2tw_indexer.m2ex_ingest import (
            DEFAULT_CHANGELOG_REMARK,
            DEFAULT_OFFICIAL_RELEASE,
            ingest_m2ex,
        )

        game_root = args.game_root or (str(cfg.game_root) if cfg.game_root else r"E:\SteamLibrary\steamapps\common\Medieval II Total War")
        res = ingest_m2ex(
            game_root=game_root,
            config=cfg,
            commit=not args.dry_run,
            official_release=args.release or DEFAULT_OFFICIAL_RELEASE,
            remark=args.remark or DEFAULT_CHANGELOG_REMARK,
        )
        lines = [
            f"=== factory ingest-m2ex ({res['mode']}, tier={res['source_tier']}) : {res['mod_id']} ===",
            f"Game root    : {res['game_root']}",
            f"Release      : {res['official_release']} (v{res['file_version']})",
            f"Files        : total={res['total_files']} (data={res['data_files']}, media={res['media_files']}, ex={res['ex_files_count']}, ui_hd={res['ui_hd_count']})",
            f"CAS Objects  : new={res['new_objects']} | dedup={res['dedup_objects']}",
        ]
        if res["index_path"]:
            lines.append(f"Index written: {res['index_path']}")
        if res["manifest_path"]:
            lines.append(f"Manifest     : {res['manifest_path']}")
        if res["diff_from_previous"]:
            d = res["diff_from_previous"]
            lines.append(
                f"Diff vs prev : {d['from_version']} -> {d['to_version']} (has_changes={d['has_changes']}, exe_changed={d['exe_changed']}, xdb_changed={d['xdb_changed']})"
            )
        _emit(res, args.json, lines)
        return 0
    if args.command == "upgrade-textures":
        from m2tw_atlas.material_upgrade import export_upgraded_textures

        res = export_upgraded_textures(
            cfg,
            args.out,
            scope=args.scope,
            target_size=(args.size if args.size > 0 else None),
            normal_strength=args.normal_strength,
            specular_boost=args.specular_boost,
            limit=(args.limit if args.limit > 0 else None),
            workers=max(1, args.workers),
            dry_run=args.dry_run,
        )
        lines = [
            f"=== factory upgrade-textures ({res['scope']}, size={res['target_size'] or 'native'}, workers={res['workers']}) ===",
            f"Processed    : {res['processed_blobs']}/{res['total_unique_blobs_in_scope']} unique blobs ({res['written_files']} files written)",
            f"Elapsed      : {res['elapsed_sec']}s ({res['avg_ms_per_blob']} ms/blob)",
            f"Est. Scope   : {res['estimated_scope_sec']}s | Est. All Vanilla (5516 blobs): {res['estimated_all_vanilla_5516_blobs_sec']}s",
        ]
        _emit(res, args.json, lines)
        return 0
    if args.command == "pack-attachments":
        from pathlib import Path
        from orchestrator.project_atlas import compile_attachment_recipe_json

        res = compile_attachment_recipe_json(
            Path(args.recipe),
            Path(args.out),
            compression=args.compression,
            atlas_width=args.atlas_width,
            max_atlas_size=args.max_size,
        )
        lines = [
            f"=== factory pack-attachments ({args.compression}) ===",
            f"Atlases      : {res['atlas_count']} (packed {res['unique_items_packed']} unique items, skipped={len(res['skipped'])})",
            f"Manifest     : {res['manifest_path']}",
        ]
        for atl in res["atlases"]:
            lines.append(
                f"  {atl['name']}: {atl['size'][0]}x{atl['size'][1]} "
                f"(used_h={atl['used_height']}, items={len(atl['item_ids'])}, diff={atl['diffuse_bytes']:,}B)"
            )
        _emit(res, args.json, lines)
        return 0
    if args.command == "gui":
        from shells.web.app import launch_gui

        return launch_gui(
            config_path=args.config,
            browser_only=args.browser,
            web_server=args.web,
            host=args.host,
            port=args.port,
        )
    return 1
