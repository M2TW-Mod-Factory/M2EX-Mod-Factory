"""Environment and dependency readiness diagnostics (`factory doctor`)."""

from __future__ import annotations

import importlib.util
import os
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable

from m2tw_core.archive import find_7z
from m2tw_core.config import FactoryConfig


GUI_REQUIRED_PACKAGES: list[tuple[str, str]] = [
    ("fastapi", "fastapi"),
    ("uvicorn", "uvicorn"),
    ("webview", "pywebview"),
    ("PIL", "Pillow"),
    ("pydantic", "pydantic"),
]


@dataclass
class CheckItem:
    id: str
    category: str
    status: str  # "pass" | "warn" | "fail"
    message: str
    detail: str = ""

    def to_dict(self) -> dict[str, str]:
        return {
            "id": self.id,
            "category": self.category,
            "status": self.status,
            "message": self.message,
            "detail": str(self.detail) if self.detail else "",
        }


@dataclass
class DoctorReport:
    core_ready: bool
    gui_ready: bool
    checks: list[CheckItem] = field(default_factory=list)
    next_actions: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.core_ready and not any(c.status == "fail" for c in self.checks)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "core_ready": self.core_ready,
            "gui_ready": self.gui_ready,
            "checks": [c.to_dict() for c in self.checks],
            "next_actions": self.next_actions,
        }


def run_doctor(config: FactoryConfig, *, fix: bool = False) -> DoctorReport:
    """Validate Python runtime, requirements, external tools, config, vaults, and M2EX paths."""
    checks: list[CheckItem] = []
    actions: list[str] = []

    # 1. Python version >= 3.11
    ver = sys.version_info
    py_str = f"{ver.major}.{ver.minor}.{ver.micro}"
    if (ver.major, ver.minor) >= (3, 11):
        checks.append(CheckItem("python_version", "runtime", "pass", f"Python {py_str} (>= 3.11)", sys.executable))
        core_ready = True
    else:
        checks.append(CheckItem("python_version", "runtime", "fail", f"Python {py_str} is below required 3.11", sys.executable))
        actions.append("Install Python 3.11+ and re-run setup_env.bat")
        core_ready = False

    # 2. GUI & imaging packages from requirements.txt
    missing_pkgs: list[str] = []
    present_pkgs: list[str] = []
    for mod_name, pkg_name in GUI_REQUIRED_PACKAGES:
        if importlib.util.find_spec(mod_name) is not None:
            present_pkgs.append(pkg_name)
        else:
            missing_pkgs.append(pkg_name)
    if not missing_pkgs:
        checks.append(CheckItem("gui_packages", "dependencies", "pass", f"All GUI/imaging packages installed ({', '.join(present_pkgs)})"))
        gui_ready = True
    else:
        checks.append(
            CheckItem(
                "gui_packages",
                "dependencies",
                "warn",
                f"Missing GUI/imaging packages: {', '.join(missing_pkgs)}",
                "Run setup_env.bat or: pip install -r requirements.txt",
            )
        )
        actions.append("Run `setup_env.bat` or `pip install -r requirements.txt` to enable the Windows GUI")
        gui_ready = False

    # 3. Git & 7-Zip
    git_bin = shutil.which("git")
    if git_bin:
        checks.append(CheckItem("git_cli", "tools", "pass", "Git CLI found", git_bin))
    else:
        checks.append(CheckItem("git_cli", "tools", "warn", "Git CLI not found on PATH (needed for versioned vaults/projects)"))
        actions.append("Install Git for Windows")

    seven_z = find_7z()
    if seven_z:
        checks.append(CheckItem("seven_zip", "tools", "pass", "7-Zip CLI found", seven_z))
    else:
        checks.append(CheckItem("seven_zip", "tools", "warn", "7z.exe not found (needed for .7z/.rar/.exe archive ingestion & cloud backups)"))
        actions.append("Install 7-Zip (https://www.7-zip.org/)")

    # 4. Local configuration file
    local_cfg = config.factory_root / "factory.config.local.json"
    example_cfg = config.factory_root / "factory.config.example.json"
    if not local_cfg.is_file() and fix and example_cfg.is_file():
        local_cfg.write_text(example_cfg.read_text(encoding="utf-8"), encoding="utf-8")

    if local_cfg.is_file():
        checks.append(CheckItem("local_config", "config", "pass", "factory.config.local.json configured", str(local_cfg)))
    else:
        checks.append(
            CheckItem(
                "local_config",
                "config",
                "warn",
                "factory.config.local.json missing (using example/default paths)",
                f"Copy {example_cfg.name} -> {local_cfg.name} or run `python -m factory doctor --fix`",
            )
        )
        actions.append("Create factory.config.local.json with your local vault and M2EX paths (`python -m factory doctor --fix`)")

    # 5. Vault & workspace directories
    if fix:
        config.ensure_dirs()
        (config.media_vault / "fonts").mkdir(parents=True, exist_ok=True)

    dir_map = [
        ("data_vault", config.data_vault),
        ("media_vault", config.media_vault),
        ("inbox", config.inbox_dir),
        ("projects", config.projects_dir),
    ]
    missing_dirs = [f"{k} ({p})" for k, p in dir_map if not p.is_dir()]
    if not missing_dirs:
        checks.append(CheckItem("vault_dirs", "storage", "pass", "All 4 workspace/vault directories exist"))
    else:
        checks.append(
            CheckItem(
                "vault_dirs",
                "storage",
                "warn",
                f"Missing workspace directories: {len(missing_dirs)}",
                "; ".join(missing_dirs),
            )
        )
        actions.append("Run `python -m factory doctor --fix` to create missing vault/inbox/projects directories")

    # 6. Game root & M2EX.exe
    if config.game_root and (config.game_root / "packs").is_dir():
        checks.append(CheckItem("game_root", "m2ex", "pass", "Medieval II game root verified", str(config.game_root)))
    else:
        checks.append(
            CheckItem(
                "game_root",
                "m2ex",
                "warn",
                "game_root is not configured or missing packs/ directory",
                str(config.game_root or "(unset)"),
            )
        )
        actions.append("Set `game_root` via `python -m factory config set game_root <path>`")

    if config.m2ex_exe and config.m2ex_exe.is_file():
        checks.append(CheckItem("m2ex_exe", "m2ex", "pass", "M2EX.exe verified", str(config.m2ex_exe)))
    else:
        checks.append(
            CheckItem(
                "m2ex_exe",
                "m2ex",
                "warn",
                "M2EX.exe not found at configured path (one-click game launch disabled until set)",
                str(config.m2ex_exe or "(unset)"),
            )
        )
        actions.append("Set `m2ex_exe` via `python -m factory config set m2ex_exe <path-to-M2EX.exe>`")

    # 7. Indexes & unit catalog
    idx_count = len(list(config.indexes_dir.glob("*.json"))) if config.indexes_dir.is_dir() else 0
    cat_file = config.catalog_dir / "units_catalog.json"
    if idx_count > 0:
        checks.append(
            CheckItem(
                "vault_indexes",
                "catalog",
                "pass",
                f"{idx_count} mod index(es) ready; catalog={'present' if cat_file.is_file() else 'empty'}",
                str(config.indexes_dir),
            )
        )
    else:
        checks.append(
            CheckItem(
                "vault_indexes",
                "catalog",
                "warn",
                "No mod indexes found yet in m2ex-data-vault/indexes/",
                "Run `python -m factory ingest ... --commit` to populate your first base mod",
            )
        )
        actions.append("Ingest official packs & a base mod (see docs/mod_sources_guide.md)")

    return DoctorReport(core_ready=core_ready, gui_ready=gui_ready, checks=checks, next_actions=actions)


_DEFAULT_GAME_CANDIDATES: tuple[str, ...] = (
    r"C:\Program Files (x86)\Steam\steamapps\common\Medieval II Total War",
    r"C:\Program Files\Steam\steamapps\common\Medieval II Total War",
    r"D:\SteamLibrary\steamapps\common\Medieval II Total War",
    r"E:\SteamLibrary\steamapps\common\Medieval II Total War",
    r"F:\SteamLibrary\steamapps\common\Medieval II Total War",
    r"C:\GOG Games\Medieval II Total War",
    r"D:\GOG Games\Medieval II Total War",
)


def _steam_library_candidates() -> list[Path]:
    """Parse Steam libraryfolders.vdf (if present) for additional Medieval II install paths."""
    vdf = Path(r"C:\Program Files (x86)\Steam\steamapps\libraryfolders.vdf")
    if not vdf.is_file():
        return []
    try:
        text = vdf.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return []
    paths: list[Path] = []
    for match in re.finditer(r'"path"\s+"([^"]+)"', text):
        lib_raw = match.group(1).replace("\\\\", "\\")
        paths.append(Path(lib_raw) / "steamapps" / "common" / "Medieval II Total War")
    return paths


def _find_m2ex_exe(game_root: Path) -> Path | None:
    """Locate M2EX.exe (case-insensitive on Windows/Linux) inside `game_root`."""
    for name in ("M2EX.exe", "m2ex.exe"):
        candidate = game_root / name
        if candidate.is_file():
            return candidate
    return None


def detect_game_install(extra_candidates: Iterable[Path | str] | None = None) -> dict[str, Any]:
    """Auto-detect Medieval II: Total War game root and M2EX.exe."""
    candidates: list[Path] = []
    if extra_candidates:
        candidates.extend(Path(p) for p in extra_candidates)
    for env_key in ("M2TW_GAME_ROOT", "M2EX_GAME_ROOT"):
        env_val = os.environ.get(env_key)
        if env_val:
            candidates.append(Path(env_val))
    candidates.extend(_steam_library_candidates())
    candidates.extend(Path(p) for p in _DEFAULT_GAME_CANDIDATES)

    seen: set[str] = set()
    checked: list[str] = []
    for cand in candidates:
        key = str(cand)
        if key in seen:
            continue
        seen.add(key)
        checked.append(key)
        if not cand.is_dir():
            continue
        has_packs = (cand / "packs").is_dir()
        has_exe = (cand / "medieval2.exe").is_file() or _find_m2ex_exe(cand) is not None
        if has_packs or has_exe:
            m2ex = _find_m2ex_exe(cand)
            return {
                "found": True,
                "game_root": str(cand.resolve()),
                "m2ex_exe": str(m2ex.resolve()) if m2ex else None,
                "has_packs": has_packs,
                "candidates_checked": checked,
            }

    return {
        "found": False,
        "game_root": None,
        "m2ex_exe": None,
        "has_packs": False,
        "candidates_checked": checked,
    }


def check_optional_tools(
    *,
    which_fn: Callable[[str], str | None] | None = None,
    find_spec_fn: Callable[[str], Any] | None = None,
    find_7z_fn: Callable[[], str | None] | None = None,
) -> dict[str, dict[str, Any]]:
    """Check availability of optional CLI/TTS tools: 7z, ffmpeg, piper, kokoro, edge-tts."""
    which = which_fn or shutil.which
    find_spec = find_spec_fn or importlib.util.find_spec
    lookup_7z = find_7z_fn or find_7z

    def _has_mod(name: str) -> bool:
        try:
            return find_spec(name) is not None
        except (ImportError, ValueError):
            return False

    seven_z_raw = lookup_7z()
    seven_z = str(seven_z_raw) if seven_z_raw else None
    ffmpeg = which("ffmpeg")
    piper_bin = which("piper")
    piper_mod = _has_mod("piper")
    kokoro_bin = which("kokoro")
    kokoro_mod = _has_mod("kokoro") or _has_mod("kokoro_onnx")
    edge_bin = which("edge-tts")
    edge_mod = _has_mod("edge_tts")

    return {
        "7z": {
            "available": bool(seven_z),
            "path": seven_z,
            "kind": "binary",
            "purpose": "Archive extraction & chunked cloud backups",
            "install_hint": "Install 7-Zip (https://www.7-zip.org/) or `winget install 7zip.7zip`",
        },
        "ffmpeg": {
            "available": bool(ffmpeg),
            "path": ffmpeg,
            "kind": "binary",
            "purpose": "Audio transcoding & normalization for voice studio",
            "install_hint": "Install FFmpeg (`winget install Gyan.FFmpeg`)",
        },
        "piper": {
            "available": bool(piper_bin or piper_mod),
            "path": piper_bin or ("python:piper" if piper_mod else None),
            "kind": "tts_offline",
            "purpose": "Offline neural TTS voice synthesis ($0)",
            "install_hint": f"{sys.executable} -m pip install piper-tts",
        },
        "kokoro": {
            "available": bool(kokoro_bin or kokoro_mod),
            "path": kokoro_bin or ("python:kokoro" if kokoro_mod else None),
            "kind": "tts_offline",
            "purpose": "Offline high-quality Kokoro TTS ($0)",
            "install_hint": f"{sys.executable} -m pip install kokoro soundfile",
        },
        "edge-tts": {
            "available": bool(edge_bin or edge_mod),
            "path": edge_bin or ("python:edge_tts" if edge_mod else None),
            "kind": "tts_online_optional",
            "purpose": "Optional online Edge TTS fallback ($0)",
            "install_hint": f"{sys.executable} -m pip install edge-tts",
        },
    }


def build_install_plan(
    doctor_report: DoctorReport | None = None,
    tools: dict[str, dict[str, Any]] | None = None,
    config: FactoryConfig | None = None,
) -> dict[str, Any]:
    """Build a free-first install plan for missing Python GUI packages and optional tools."""
    report = doctor_report or run_doctor(config or FactoryConfig.load(), fix=False)
    tool_map = tools if tools is not None else check_optional_tools()

    missing_pip: list[str] = []
    for mod_name, pkg_name in GUI_REQUIRED_PACKAGES:
        if importlib.util.find_spec(mod_name) is None:
            missing_pip.append(pkg_name)

    steps: list[dict[str, str]] = []
    if missing_pip:
        pip_cmd = f"{sys.executable} -m pip install {' '.join(missing_pip)}"
        steps.append(
            {
                "id": "gui_packages",
                "kind": "pip",
                "target": ", ".join(missing_pip),
                "command": pip_cmd,
                "reason": "Enable Windows Desktop & Web Studio GUI",
            }
        )
    else:
        pip_cmd = ""

    optional_pip_tools: list[str] = []
    system_tools: list[str] = []
    for name in ("7z", "ffmpeg", "piper", "kokoro", "edge-tts"):
        info = tool_map.get(name, {})
        if info.get("available"):
            continue
        kind = info.get("kind", "binary")
        if kind == "binary":
            system_tools.append(name)
            step_kind = "system"
        else:
            optional_pip_tools.append(name)
            step_kind = "optional_pip"
        steps.append(
            {
                "id": f"tool_{name}",
                "kind": step_kind,
                "target": name,
                "command": str(info.get("install_hint", "")),
                "reason": str(info.get("purpose", "")),
            }
        )

    return {
        "all_core_satisfied": report.core_ready and not missing_pip,
        "missing_pip_packages": missing_pip,
        "pip_command": pip_cmd,
        "missing_system_tools": system_tools,
        "missing_optional_tts": optional_pip_tools,
        "missing_count": len(missing_pip) + len(system_tools) + len(optional_pip_tools),
        "steps": steps,
    }


def run_configure(
    config: FactoryConfig,
    *,
    workspace_root: Path | str | None = None,
    game_root: Path | str | None = None,
    m2ex_exe: Path | str | None = None,
    output_path: Path | str | None = None,
    apply: bool = True,
    extra_game_candidates: Iterable[Path | str] | None = None,
) -> dict[str, Any]:
    """Run `factory configure`: detect game, check tools, build install plan, and write factory.config.json."""
    ws = Path(workspace_root).resolve() if workspace_root else config.factory_root.parent.resolve()
    detected = detect_game_install(extra_candidates=extra_game_candidates)

    resolved_game = (
        Path(game_root).resolve()
        if game_root
        else (Path(detected["game_root"]).resolve() if detected.get("game_root") else config.game_root)
    )
    resolved_exe: Path | None
    if m2ex_exe:
        resolved_exe = Path(m2ex_exe).resolve()
    elif game_root:
        resolved_exe = _find_m2ex_exe(resolved_game) if resolved_game else None
    elif detected.get("m2ex_exe"):
        resolved_exe = Path(detected["m2ex_exe"]).resolve()
    elif resolved_game:
        resolved_exe = _find_m2ex_exe(resolved_game) or config.m2ex_exe
    else:
        resolved_exe = config.m2ex_exe

    # Unified workspace UX: hide internal dual-vault layout behind a single workspace root.
    new_cfg = FactoryConfig(
        factory_root=config.factory_root,
        data_vault=ws / "m2ex-data-vault",
        media_vault=ws / "asset-vault",
        inbox_dir=ws / "inbox",
        projects_dir=ws / "projects",
        game_root=resolved_game,
        m2ex_exe=resolved_exe,
        workers=config.workers,
        min_grade_a_texture_px=config.min_grade_a_texture_px,
        min_grade_b_texture_px=config.min_grade_b_texture_px,
    )

    out_file = Path(output_path).resolve() if output_path else (config.factory_root / "factory.config.json")
    written = False
    if apply:
        new_cfg.ensure_dirs()
        (new_cfg.media_vault / "fonts").mkdir(parents=True, exist_ok=True)
        new_cfg.save_local(out_file)
        written = True

    doctor_rep = run_doctor(new_cfg, fix=False)
    tools = check_optional_tools()
    plan = build_install_plan(doctor_rep, tools=tools, config=new_cfg)

    return {
        "ok": doctor_rep.core_ready,
        "workspace": str(ws),
        "config_path": str(out_file) if written else None,
        "written": written,
        "game_install": detected,
        "optional_tools": tools,
        "install_plan": plan,
        "doctor": doctor_rep.to_dict(),
    }
