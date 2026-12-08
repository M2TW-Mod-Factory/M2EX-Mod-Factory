"""Shared FastAPI dependencies & helpers for atomic web routers."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from fastapi import Request

from m2tw_core.config import FactoryConfig

STATIC_DIR = Path(__file__).resolve().parent / "static"
_ACTIVE_CONFIG_PATH: str | None = None


def set_active_config_path(config_path: str | None) -> None:
    global _ACTIVE_CONFIG_PATH
    _ACTIVE_CONFIG_PATH = config_path


def get_cfg(request: Request | None = None) -> FactoryConfig:
    if request is not None:
        getter = getattr(request.app.state, "get_cfg", None)
        if callable(getter):
            return getter()
    from shells.web.api import FactoryConfig as _FC

    cfg_path = getattr(request.app.state, "config_path", None) if request is not None else _ACTIVE_CONFIG_PATH
    return _FC.load(cfg_path)


def load_catalog(cfg: FactoryConfig) -> dict[str, Any]:
    p = cfg.catalog_dir / "units_catalog.json"
    if not p.is_file():
        return {"units": {}}
    return json.loads(p.read_text(encoding="utf-8"))


def resolve_app_mode() -> str:
    raw = (os.environ.get("M2EX_APP_MODE") or "").strip().lower()
    if raw in {"single_user", "single"}:
        return "single_user"
    if raw in {"multi_user", "multi", "team"}:
        return "multi_user"
    if raw in {"demo", "showcase"} or os.environ.get("M2EX_SHOWCASE_READONLY") == "1":
        return "demo"
    return "single_user"
