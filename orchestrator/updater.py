"""Runtime environment detection (Docker vs raw repo) and two-track GitHub updater."""

from __future__ import annotations

import json
import os
import subprocess
import urllib.request
from pathlib import Path
from typing import Any

GITHUB_REPO = "M2TW-Mod-Factory/M2EX-Mod-Factory"
ASSET_PREFIXES = ("schema/", "configs/", "orchestrator/squirrel_", "data/")


def detect_runtime_env(repo_root: Path | str) -> dict[str, Any]:
    """Detect whether the factory is running inside Docker or a raw git checkout."""
    root = Path(repo_root)
    in_docker = (
        os.environ.get("M2EX_RUNTIME", "").lower() == "docker"
        or Path("/.dockerenv").exists()
        or _cgroup_has_docker()
    )
    has_git = (root / ".git").exists()
    local_commit = ""
    if has_git:
        try:
            local_commit = subprocess.check_output(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=str(root),
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
        except Exception:
            pass
    return {
        "runtime": "docker" if in_docker else "raw_repo",
        "in_docker": in_docker,
        "has_git": has_git,
        "local_commit": local_commit or "unknown",
        "repo": GITHUB_REPO,
    }


def _cgroup_has_docker() -> bool:
    try:
        p = Path("/proc/1/cgroup")
        if p.is_file():
            txt = p.read_text(encoding="utf-8", errors="replace")
            return "docker" in txt or "containerd" in txt
    except Exception:
        pass
    return False


def check_github_updates(repo_root: Path | str, *, timeout: float = 5.0) -> dict[str, Any]:
    """Compare local commit against GitHub main and classify asset-only vs core-code updates."""
    env = detect_runtime_env(repo_root)
    url = f"https://api.github.com/repos/{GITHUB_REPO}/commits/main"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "M2EX-Mod-Factory-Updater"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        remote_sha = str(data.get("sha") or "")[:7]
        files = [str(f.get("filename") or "") for f in (data.get("files") or [])]
        has_update = bool(remote_sha and env["local_commit"] != "unknown" and remote_sha != env["local_commit"])
        core_changed = any(not f.startswith(ASSET_PREFIXES) for f in files) if files else has_update
        asset_changed = any(f.startswith(ASSET_PREFIXES) for f in files)
        return {
            "ok": True,
            **env,
            "remote_commit": remote_sha,
            "has_update": has_update,
            "asset_script_update": has_update and asset_changed,
            "core_code_update": has_update and core_changed,
            "changed_files": files[:30],
            "recommendation": _recommend_action(env["in_docker"], has_update, core_changed),
        }
    except Exception as exc:
        return {
            "ok": False,
            **env,
            "remote_commit": "",
            "has_update": False,
            "asset_script_update": False,
            "core_code_update": False,
            "error": str(exc),
            "recommendation": "Unable to reach GitHub right now.",
        }


def _recommend_action(in_docker: bool, has_update: bool, core_changed: bool) -> str:
    if not has_update:
        return "Already up to date."
    if in_docker:
        return (
            "New Docker image available on GHCR (ghcr.io/m2tw-mod-factory/m2ex-mod-factory:main). "
            "Run: docker compose pull && docker compose up -d"
        )
    if core_changed:
        return "Core code changed in raw repo: pull latest main and restart server."
    return "Only script/schema assets changed: safe for hot online update."


def apply_hot_update(repo_root: Path | str) -> dict[str, Any]:
    """Apply an online update when safe (raw_repo, or asset-only updates)."""
    root = Path(repo_root)
    status = check_github_updates(root)
    if not status.get("ok"):
        return {"ok": False, "error": status.get("error", "GitHub check failed"), **status}
    if not status.get("has_update"):
        return {"ok": True, "updated": False, "message": "Already up to date."}
    if status.get("in_docker") and status.get("core_code_update"):
        return {
            "ok": False,
            "updated": False,
            "action_required": "rebuild_docker_image",
            "message": "Core code changed in Docker runtime. Please rebuild Docker image.",
        }
    if not status.get("has_git"):
        return {"ok": False, "updated": False, "message": "No .git directory available for pull."}
    try:
        out = subprocess.check_output(
            ["git", "pull", "--ff-only", "origin", "main"],
            cwd=str(root),
            text=True,
            stderr=subprocess.STDOUT,
        )
        return {"ok": True, "updated": True, "output": out.strip()}
    except Exception as exc:
        return {"ok": False, "updated": False, "error": str(exc)}
