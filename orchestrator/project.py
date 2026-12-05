"""Project scaffolding (`factory init`) and Layered Mod Builder (`factory build`)."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.cas import sha256_file
from m2tw_core.config import FactoryConfig
from m2tw_core.fonts import install_locale_fonts_to_mod
from m2tw_indexer.reconstruct import load_mod_index, reconstruct_mod
from orchestrator.unit_compiler import compile_unit_specs


@dataclass
class BuildReport:
    project_dir: str
    profile_name: str
    base_index: str
    output_dir: str
    base_written: int
    base_skipped: int
    layers_applied: list[str]
    layer_files_written: int
    layer_files_skipped: int
    removed_stray_files: int
    unit_compile: dict[str, Any] = field(default_factory=dict)
    fonts_installed: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def init_project(
    project_dir: Path | str,
    base_mod_id: str,
    config: FactoryConfig,
    *,
    profile_name: str = "dev",
    git_init: bool = True,
) -> dict[str, Any]:
    """Scaffold a new Private Mod Project pre-wired to an indexed Base Mod."""
    base_idx = load_mod_index(base_mod_id, config)
    pdir = Path(project_dir).resolve()
    pdir.mkdir(parents=True, exist_ok=True)

    proj_name = pdir.name
    default_out = (
        str((config.game_root / "mods" / f"{proj_name}_{profile_name}").resolve())
        if config.game_root
        else str((pdir / "build" / profile_name).resolve())
    )

    for sub in (
        "docs",
        "profiles",
        "layers/01_core_tuning",
    ):
        (pdir / sub).mkdir(parents=True, exist_ok=True)

    project_meta = {
        "schema": "m2ex-project/v1",
        "name": proj_name,
        "created_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "default_base": base_mod_id,
        "base_stats": base_idx.get("stats", {}),
    }
    (pdir / "project.json").write_text(json.dumps(project_meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    profile_obj = {
        "schema": "m2ex-profile/v1",
        "name": profile_name,
        "base_index": base_mod_id,
        "output_dir": default_out,
        "clean_stray": False,
        "i18n": {"ui_lang": "zh-TW", "title_mode": "native", "detail_prefix_localized_name": True},
        "layers": [
            {
                "id": "01_core_tuning",
                "path": "layers/01_core_tuning",
                "enabled": True,
                "description": "Core M2EX configuration overrides and custom Squirrel scripts",
            }
        ],
    }
    (pdir / "profiles" / f"{profile_name}.json").write_text(
        json.dumps(profile_obj, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    (pdir / ".gitignore").write_text(
        "build/\n*.log\n*.rwm\n.factory_build_state.json\nThumbs.db\n",
        encoding="utf-8",
    )
    (pdir / "README.md").write_text(
        f"# {proj_name}\n\n"
        f"- **Base Foundation**: `{base_mod_id}`\n"
        f"- **Build Command**: `python -m factory build \"{pdir}\" --profile {profile_name}`\n",
        encoding="utf-8",
    )
    (pdir / "docs" / "00_design_notes.md").write_text(
        f"# {proj_name} 魔改規格文件\n\n- 基底版本：`{base_mod_id}`\n- 建立時間：{project_meta['created_at']}\n",
        encoding="utf-8",
    )

    git_initialized = False
    if git_init and not (pdir / ".git").exists():
        try:
            subprocess.run(["git", "init", "-b", "main"], cwd=pdir, check=True, capture_output=True)
            git_initialized = True
        except Exception:
            git_initialized = False

    return {
        "project_dir": str(pdir),
        "base_index": base_mod_id,
        "default_profile": str(pdir / "profiles" / f"{profile_name}.json"),
        "default_output_dir": default_out,
        "git_initialized": git_initialized,
    }


def build_project(
    project_dir: Path | str,
    profile_name: str,
    config: FactoryConfig,
    *,
    output_override: Path | str | None = None,
    workers: int | None = None,
) -> BuildReport:
    """Assemble a playable M2EX mod folder incrementally from Base Index + ordered Project Layers + Unit Specs."""
    pdir = Path(project_dir).resolve()
    prof_path = pdir / "profiles" / f"{profile_name}.json"
    if not prof_path.is_file():
        raise FileNotFoundError(f"Profile not found: {prof_path}")

    prof = json.loads(prof_path.read_text(encoding="utf-8"))
    base_index = prof["base_index"]
    out_dir = Path(output_override or prof["output_dir"]).resolve()
    clean_stray = bool(prof.get("clean_stray", False))
    i18n_cfg = prof.get("i18n") or {"ui_lang": "zh-TW", "title_mode": "native", "detail_prefix_localized_name": True}

    # Step 1: Incrementally reconstruct base layer from CAS
    rec = reconstruct_mod(
        mod_id=base_index,
        output_dir=out_dir,
        config=config,
        clean_stray=False,
        verify=False,
        workers=workers or config.workers,
    )
    if rec.missing_objects:
        raise RuntimeError(
            f"Cannot build profile '{profile_name}': base index '{base_index}' is missing "
            f"{len(rec.missing_objects)} CAS object(s)."
        )

    # Step 2: Apply enabled overlay layers in exact order & collect declarative `units_spec.json` files
    layers_applied: list[str] = []
    layer_written = 0
    layer_skipped = 0
    layered_rel_paths: set[str] = set()
    unit_spec_paths: list[Path] = []

    for layer in prof.get("layers", []):
        if not layer.get("enabled", True):
            continue
        lid = layer["id"]
        lpath = (pdir / layer["path"]).resolve()
        if not lpath.is_dir():
            continue
        layers_applied.append(lid)
        for root, dirs, files in os.walk(lpath):
            dirs[:] = [d for d in dirs if d.lower() not in {".git", "__pycache__"}]
            for fn in files:
                src_f = Path(root) / fn
                if fn.lower() == "units_spec.json":
                    unit_spec_paths.append(src_f)
                    continue
                rel = src_f.relative_to(lpath).as_posix()
                layered_rel_paths.add(rel.lower())
                dst_f = out_dir / Path(*rel.split("/"))
                src_sz = src_f.stat().st_size
                src_hash = sha256_file(src_f)
                if dst_f.is_file() and dst_f.stat().st_size == src_sz and sha256_file(dst_f) == src_hash:
                    layer_skipped += 1
                    continue
                dst_f.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_f, dst_f)
                layer_written += 1

    # Step 2.5: Compile declarative `units_spec.json` layers (EDU + modeldb + EDB + UTF-16 i18n + CAS assets)
    unit_compile_rep = compile_unit_specs(unit_spec_paths, out_dir, config, i18n_cfg=i18n_cfg)

    # Step 2.6: Install cached open-source FreeType fonts for zh-TW / ja if present
    fonts_installed = install_locale_fonts_to_mod(config, out_dir, i18n_cfg.get("ui_lang", "zh-TW"))

    # Step 3: Optionally remove stray files not in base index or any enabled layer
    removed_stray = 0
    if clean_stray and not unit_spec_paths:
        base_idx_files = {k.lower() for k in load_mod_index(base_index, config)["files"].keys()}
        allowed = base_idx_files | layered_rel_paths | {f.lower() for f in fonts_installed} | {".factory_build_state.json"}
        for root, _, files in os.walk(out_dir):
            for fn in files:
                fp = Path(root) / fn
                rel = fp.relative_to(out_dir).as_posix().lower()
                if rel not in allowed:
                    fp.unlink()
                    removed_stray += 1

    state = {
        "schema": "m2ex-build-state/v2",
        "built_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "project_dir": str(pdir),
        "profile_name": profile_name,
        "base_index": base_index,
        "layers_applied": layers_applied,
        "i18n": i18n_cfg,
        "unit_compile": unit_compile_rep.to_dict(),
        "fonts_installed": fonts_installed,
    }
    (out_dir / ".factory_build_state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")

    return BuildReport(
        project_dir=str(pdir),
        profile_name=profile_name,
        base_index=base_index,
        output_dir=str(out_dir),
        base_written=rec.written_files,
        base_skipped=rec.skipped_unchanged,
        layers_applied=layers_applied,
        layer_files_written=layer_written,
        layer_files_skipped=layer_skipped,
        removed_stray_files=removed_stray,
        unit_compile=unit_compile_rep.to_dict(),
        fonts_installed=fonts_installed,
    )
