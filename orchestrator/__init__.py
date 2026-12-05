"""Orchestrator package."""

from __future__ import annotations

import sys
from pathlib import Path

_PACKAGES_DIR = Path(__file__).resolve().parent.parent / "packages"
if _PACKAGES_DIR.is_dir():
    for _pkg_root in sorted(_PACKAGES_DIR.iterdir()):
        if _pkg_root.is_dir():
            _s = str(_pkg_root)
            if _s not in sys.path:
                sys.path.insert(0, _s)

from .pipeline import build_project_mod, verify_mod_capsule

__all__ = ["build_project_mod", "verify_mod_capsule"]
