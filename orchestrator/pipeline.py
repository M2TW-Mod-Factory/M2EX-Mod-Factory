"""Pipeline coordinator bridging Isolated Asset Capsules and Mod Integrator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from m2tw_core.contracts import DiagnosticReport
from m2tw_linter.limits_audit import audit_mod_limits
from m2tw_linter.linter import lint_mod_dir


def verify_mod_capsule(
    mod_dir: Path | str,
    *,
    fallback_paths: list[str] | None = None,
    target_runtime: str | None = None,
    m2ex_version: str | None = None,
) -> DiagnosticReport:
    """Run zero-SQLite lint checks on an assembled capsule or mod directory."""
    return lint_mod_dir(
        mod_dir,
        fallback_paths=fallback_paths or (),
        target_runtime=target_runtime,
        m2ex_version=m2ex_version,
    )


def audit_capsule_limits(
    mod_spec: dict[str, Any] | Path | str,
    *,
    target_runtime: str = "vanilla",
    m2ex_version: str | None = None,
) -> DiagnosticReport:
    """Audit a mod spec or directory against Vanilla M2TW or M2EX engine limits."""
    return audit_mod_limits(mod_spec, target_runtime=target_runtime, m2ex_version=m2ex_version)


def build_project_mod(project_dir: Path | str, *, profile: str = "dev", out_dir: Path | str | None = None) -> dict[str, Any]:
    """Assemble a playable M2EX mod via `orchestrator.project.build_project`."""
    from m2tw_core.config import FactoryConfig
    from orchestrator.project import build_project

    cfg = FactoryConfig.load()
    res = build_project(Path(project_dir), cfg, profile_name=profile, out_dir=Path(out_dir) if out_dir else None)
    return res.__dict__ if hasattr(res, "__dict__") else dict(res)
