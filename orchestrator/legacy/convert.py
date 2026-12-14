"""One-click Legacy Medieval II Mod -> M2EX x64 Converter (`factory convert-m2ex`).

Safely transforms messy loose folders, nested `.zip/.7z/.rar/.exe` archives, or indexed CAS mods
into a clean, launch-ready M2EX x64 mod directory:
  1. Auto-aligns nested folder wrappers to `<out_dir>/data/...` and strips runtime junk (`map.rwm`, `*.log`).
  2. Quarantines 32-bit incompatible DLLs/EXEs/EOP folders into `_legacy_backup/` (never destructively deletes)
     and inventories any EOP `.lua` scripts that would need manual porting to M2EX Squirrel (`.nut`).
  3. Generates or patches `configuration.cfg` (sets `mod = mods/<name>`, comments out `disable_file_cache`,
     downgrades `level = * info/trace` -> `warning` + `level = sound info` to prevent slow startup hangs).
  4. Converts non-UTF-16LE `data/text/*.txt` files to strict M2TW UTF-16LE with BOM + CRLF.
  5. Optionally installs cached open-source FreeType fonts (`--lang zh-TW|ja`) into `data/descr_font_db.txt`.
  6. Generates `Launch_M2EX.bat` and (if `data/sounds/events.dat` is missing) `Build_Sound_Cache.bat`.
  7. Runs `validate_mod_dir()` and writes `M2EX_MIGRATION_REPORT.md` inside the converted mod folder.
"""

from __future__ import annotations

import os
import re
import shutil
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.archive import ARCHIVE_EXTENSIONS, auto_detect_mod_root, extract_archive
from m2tw_core.cas import should_ignore
from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import resolve_case_insensitive
from m2tw_core.fonts import install_locale_fonts_to_mod
from m2tw_core.i18n import decode_m2tw_text, encode_m2tw_utf16le
from m2tw_indexer.reconstruct import reconstruct_mod, register_m2ex_normalizer
from m2tw_linter.validate import validate_mod_dir

# 32-bit M2TW / M2TWEOP legacy files or folders that conflict with 64-bit M2EX.exe
INCOMPATIBLE_32BIT_NAMES: frozenset[str] = frozenset({
    "d3d9.dll",
    "m2tweoplibrary.dll",
    "m2tweop gui.exe",
    "m2tweoplauncher.exe",
    "kingdoms.exe",
    "medieval2.exe",
    "youneuoy_data",
    "eopdata",
})


@dataclass
class ConvertReport:
    source: str
    mod_name: str
    output_dir: str
    files_copied: int = 0
    junk_skipped: int = 0
    quarantined_32bit: list[str] = field(default_factory=list)
    eop_lua_scripts: list[str] = field(default_factory=list)
    cfg_actions: list[str] = field(default_factory=list)
    text_files_fixed: list[str] = field(default_factory=list)
    fonts_installed: list[str] = field(default_factory=list)
    generated_scripts: list[str] = field(default_factory=list)
    needs_sound_cache: bool = False
    validation: dict[str, Any] = field(default_factory=dict)
    report_path: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _patch_or_create_cfg(out_dir: Path, mod_name: str) -> list[str]:
    actions: list[str] = []
    cfg_hit = resolve_case_insensitive(out_dir, "configuration.cfg")
    cfg_path = cfg_hit if (cfg_hit and cfg_hit.is_file()) else (out_dir / "configuration.cfg")
    # If another legacy .cfg exists (e.g. `mymod.cfg`), adopt it as base
    if not cfg_path.is_file():
        other_cfgs = sorted(p for p in out_dir.glob("*.cfg") if p.name.lower() != "medieval2.preference.cfg")
        if other_cfgs:
            shutil.copy2(other_cfgs[0], cfg_path)
            actions.append(f"Adopted legacy config `{other_cfgs[0].name}` -> `configuration.cfg`")

    mod_rel = f"mods/{mod_name}"
    if not cfg_path.is_file():
        cfg_text = (
            "[features]\n"
            f"mod = {mod_rel}\n\n"
            "[io]\n"
            "file_first = true\n\n"
            "[log]\n"
            "to = system.log.txt\n"
            "level = * warning\n"
            "level = sound info\n\n"
            "[video]\n"
            "movies = true\n"
            "borderless_window = true\n"
        )
        cfg_path.write_text(cfg_text, encoding="utf-8")
        actions.append(f"Generated clean M2EX `configuration.cfg` (`mod = {mod_rel}`)")
        return actions

    raw = cfg_path.read_text(encoding="latin-1", errors="ignore")
    lines = raw.splitlines()
    new_lines: list[str] = []
    saw_mod = False
    saw_file_first = False
    saw_sound_info = False

    for ln in lines:
        stripped = ln.strip()
        low = stripped.lower()
        # Update `mod = ...` to exact target folder
        if re.match(r"^mod\s*=", low):
            new_lines.append(f"mod = {mod_rel}")
            saw_mod = True
            if stripped != f"mod = {mod_rel}":
                actions.append(f"Updated `mod =` path to `{mod_rel}`")
            continue
        # Comment out unknown M2EX directive `disable_file_cache`
        if re.match(r"^disable_file_cache\s*=", low):
            new_lines.append(f"; {ln} ; disabled by M2EX-Mod-Factory (unused in M2EX)")
            actions.append("Commented out legacy `disable_file_cache`")
            continue
        # Downgrade verbose `level = * info` / `level = * trace` to `warning`
        if re.match(r"^level\s*=\s*\*\s*(info|trace)\b", low):
            new_lines.append("level = * warning")
            actions.append("Downgraded `level = * info/trace` -> `level = * warning` (fixes slow startup)")
            continue
        if re.match(r"^file_first\s*=", low):
            saw_file_first = True
        if re.match(r"^level\s*=\s*sound\s+info\b", low):
            saw_sound_info = True
        new_lines.append(ln)

    if not saw_mod:
        new_lines = ["[features]", f"mod = {mod_rel}", ""] + new_lines
        actions.append(f"Added missing `[features] mod = {mod_rel}`")
    if not saw_file_first:
        new_lines += ["", "[io]", "file_first = true"]
        actions.append("Added `[io] file_first = true`")
    if not saw_sound_info:
        new_lines += ["", "[log]", "level = sound info"]

    cfg_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    return actions


def _fix_text_encodings(out_dir: Path) -> list[str]:
    fixed: list[str] = []
    tdir = resolve_case_insensitive(out_dir, "data/text")
    if not tdir or not tdir.is_dir():
        return fixed
    for tf in sorted(tdir.glob("*.txt")):
        raw = tf.read_bytes()
        if len(raw) == 0:
            continue
        if raw[:2] != b"\xff\xfe":
            decoded = decode_m2tw_text(raw)
            tf.write_bytes(encode_m2tw_utf16le(decoded))
            fixed.append(f"data/text/{tf.name}")
    return fixed


def _generate_launch_bats(out_dir: Path, mod_name: str, needs_sound_cache: bool) -> list[str]:
    generated: list[str] = []
    launch_bat = out_dir / "Launch_M2EX.bat"
    launch_bat.write_text(
        "@echo off\r\n"
        "del /q \"%~dp0data\\text\\*.strings.bin\" 2>nul\r\n"
        "del /q \"%~dp0data\\world\\maps\\campaign\\imperial_campaign\\map.rwm\" 2>nul\r\n"
        "del /q \"%~dp0data\\world\\maps\\campaign\\custom\\world_a\\map.rwm\" 2>nul\r\n"
        "cd /d \"%~dp0..\\..\"\r\n"
        f"M2EX.exe @mods\\{mod_name}\\configuration.cfg\r\n",
        encoding="utf-8",
    )
    generated.append("Launch_M2EX.bat")

    if needs_sound_cache:
        snd_bat = out_dir / "Build_Sound_Cache.bat"
        snd_bat.write_text(
            "@echo off\r\n"
            "echo Building M2EX sound cache (events.dat / events.idx)...\r\n"
            "echo Wait for the main menu to appear, then exit the game cleanly.\r\n"
            "cd /d \"%~dp0..\\..\"\r\n"
            f"M2EX.exe @mods\\{mod_name}\\configuration.cfg --debug.snd_save_events=1\r\n",
            encoding="utf-8",
        )
        generated.append("Build_Sound_Cache.bat")
    return generated


def apply_m2ex_normalization(
    out_dir: Path | str,
    mod_name: str,
    config: FactoryConfig,
    *,
    source_label: str = "",
    ui_lang: str | None = None,
    fix_text_encoding: bool = True,
) -> ConvertReport:
    """Apply deterministic M2EX x64 normalization in-place onto an already-assembled/reconstructed mod folder.

    Used by BOTH `factory reconstruct --mode m2ex` and `factory convert-m2ex`:
      - Quarantines 32-bit incompatible files/folders into `_legacy_backup/` & inventories EOP `.lua` scripts
      - Removes stray runtime junk (`map.rwm`, `*.log`, etc.)
      - Generates/patches `configuration.cfg`
      - Fixes non-UTF-16LE `data/text/*.txt`
      - Optionally installs cached FreeType fonts
      - Generates `Launch_M2EX.bat` & `Build_Sound_Cache.bat`
      - Runs `validate_mod_dir()` & writes `M2EX_MIGRATION_REPORT.md`
    """
    target = Path(out_dir).resolve()
    safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", mod_name.strip()).strip("_") or target.name
    rep = ConvertReport(source=source_label or str(target), mod_name=safe_name, output_dir=str(target))
    quarantine_dir = target / "_legacy_backup"

    # In-place scan for 32-bit conflicting folders/files & runtime junk
    for root, dirs, files in os.walk(target):
        rpath = Path(root)
        rel_dir = rpath.relative_to(target)
        if rel_dir.parts and rel_dir.parts[0].lower() == "_legacy_backup":
            dirs[:] = []
            continue

        kept_dirs = []
        for d in dirs:
            dl = d.lower()
            if dl in {"_legacy_backup", ".git", "__pycache__"}:
                continue
            if dl in INCOMPATIBLE_32BIT_NAMES:
                src_sub = rpath / d
                rel_sub = (rel_dir / d).as_posix() if str(rel_dir) != "." else d
                rep.quarantined_32bit.append(rel_sub + "/")
                for lf in src_sub.rglob("*.lua"):
                    rep.eop_lua_scripts.append(lf.relative_to(target).as_posix())
                dst_q = quarantine_dir / Path(*rel_sub.split("/"))
                dst_q.parent.mkdir(parents=True, exist_ok=True)
                if dst_q.exists():
                    shutil.rmtree(dst_q)
                shutil.move(str(src_sub), str(dst_q))
                continue
            kept_dirs.append(d)
        dirs[:] = kept_dirs

        for fn in files:
            fp = rpath / fn
            rel_posix = fp.relative_to(target).as_posix()
            if should_ignore(rel_posix):
                fp.unlink(missing_ok=True)
                rep.junk_skipped += 1
                continue
            if fn.lower() in INCOMPATIBLE_32BIT_NAMES:
                rep.quarantined_32bit.append(rel_posix)
                dst_q = quarantine_dir / Path(*rel_posix.split("/"))
                dst_q.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(fp), str(dst_q))
                continue
            rep.files_copied += 1

    rep.cfg_actions = _patch_or_create_cfg(target, safe_name)
    if fix_text_encoding:
        rep.text_files_fixed = _fix_text_encodings(target)
    if ui_lang in {"zh-TW", "ja"}:
        rep.fonts_installed = install_locale_fonts_to_mod(config, target, ui_lang)

    sounds_dir = resolve_case_insensitive(target, "data/sounds")
    events_dat = resolve_case_insensitive(target, "data/sounds/events.dat")
    rep.needs_sound_cache = bool(sounds_dir and sounds_dir.is_dir() and not (events_dat and events_dat.is_file()))
    rep.generated_scripts = _generate_launch_bats(target, safe_name, rep.needs_sound_cache)

    vrep = validate_mod_dir(target, config)
    rep.validation = vrep.to_dict()

    report_file = target / "M2EX_MIGRATION_REPORT.md"
    stamp = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    md_lines = [
        f"# M2EX Normalization Report — `{safe_name}`",
        "",
        f"- **Normalized At**: {stamp}",
        f"- **Source**: `{rep.source}`",
        f"- **Output Directory**: `{rep.output_dir}`",
        f"- **Files Retained**: {rep.files_copied} (stripped {rep.junk_skipped} runtime junk files)",
        f"- **Static Validation**: {'✅ PASS' if vrep.ok else f'⚠️ {len(vrep.errors)} error(s)'} ({len(vrep.warnings)} warning(s))",
        "",
        "## 1. Configuration Fixes (`configuration.cfg`)",
        *([f"- {a}" for a in rep.cfg_actions] or ["- No changes required."]),
        "",
        "## 2. UTF-16LE Text Encoding Fixes",
        *([f"- Converted `{t}` to UTF-16LE BOM + CRLF" for t in rep.text_files_fixed[:40]] or ["- All `data/text/*.txt` files were already valid UTF-16LE BOM."]),
        "",
        "## 3. Quarantined 32-bit / EOP Files (`_legacy_backup/`)",
        *([f"- `{q}`" for q in rep.quarantined_32bit] or ["- None detected."]),
    ]
    if rep.eop_lua_scripts:
        md_lines += [
            "",
            "### EOP Lua Scripts Requiring Manual Porting to M2EX Squirrel (`script/modules/*.nut`)",
            *[f"- `{ls}`" for ls in rep.eop_lua_scripts[:50]],
        ]
    md_lines += [
        "",
        "## 4. Next Steps to Launch",
        *(["1. Run `Build_Sound_Cache.bat` once, wait for the main menu, then exit cleanly."] if rep.needs_sound_cache else []),
        f"{'2' if rep.needs_sound_cache else '1'}. Run `Launch_M2EX.bat` to play on 64-bit M2EX!",
        "",
    ]
    report_file.write_text("\n".join(md_lines), encoding="utf-8")
    rep.report_path = str(report_file)
    return rep


register_m2ex_normalizer(apply_m2ex_normalization)


def convert_mod_to_m2ex(
    source: Path | str,
    mod_name: str,
    config: FactoryConfig,
    *,
    output_dir: Path | str | None = None,
    ui_lang: str | None = None,
    fix_text_encoding: bool = True,
) -> ConvertReport:
    """Convert a legacy M2TW folder, archive (`.zip/.7z/.rar/.exe`), or CAS `mod_id` into an M2EX-ready mod."""
    safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", mod_name.strip()).strip("_") or "M2EX_Converted"
    if output_dir:
        out_dir = Path(output_dir).resolve()
    elif config.game_root:
        out_dir = (config.game_root / "mods" / safe_name).resolve()
    else:
        out_dir = (config.projects_dir / "_converted_m2ex" / safe_name).resolve()

    temp_dir: Path | None = None
    try:
        src_str = str(source).strip()
        src_path = Path(src_str)

        if not src_path.exists() and (config.indexes_dir / f"{src_str}.json").is_file():
            rec = reconstruct_mod(src_str, out_dir, config, workers=config.workers)
            if rec.missing_objects:
                raise RuntimeError(f"Cannot convert '{src_str}': missing {len(rec.missing_objects)} CAS objects.")
            return apply_m2ex_normalization(
                out_dir,
                safe_name,
                config,
                source_label=src_str,
                ui_lang=ui_lang,
                fix_text_encoding=fix_text_encoding,
            )

        src_resolved = src_path.resolve()
        if not src_resolved.exists():
            raise FileNotFoundError(f"Source not found: {src_resolved}")
        if src_resolved.is_file():
            if src_resolved.suffix.lower() not in ARCHIVE_EXTENSIONS:
                raise ValueError(f"Unsupported archive format: {src_resolved.name}")
            temp_dir = Path(tempfile.mkdtemp(prefix="m2ex_conv_arc_"))
            aligned_src = extract_archive(src_resolved, temp_dir)
        else:
            aligned_src = auto_detect_mod_root(src_resolved)

        out_dir.mkdir(parents=True, exist_ok=True)
        for root, dirs, files in os.walk(aligned_src):
            dirs[:] = [d for d in dirs if d.lower() not in {".git", "__pycache__", "saves", "logs"}]
            rpath = Path(root)
            for fn in files:
                src_f = rpath / fn
                rel_posix = src_f.relative_to(aligned_src).as_posix()
                dst_f = out_dir / Path(*rel_posix.split("/"))
                dst_f.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_f, dst_f)

        return apply_m2ex_normalization(
            out_dir,
            safe_name,
            config,
            source_label=str(source),
            ui_lang=ui_lang,
            fix_text_encoding=fix_text_encoding,
        )
    finally:
        if temp_dir and temp_dir.exists():
            shutil.rmtree(temp_dir, ignore_errors=True)
