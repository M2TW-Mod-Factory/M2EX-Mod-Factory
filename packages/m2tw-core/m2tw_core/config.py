"""First-class Factory configuration managing all external vaults, repos, and M2EX paths."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any


def _find_factory_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "pyproject.toml").is_file() or (parent / "schema").is_dir():
            return parent
    return here.parent.parent


@dataclass(frozen=True)
class FactoryConfig:
    """Resolved paths and defaults controlled by M2EX-Mod-Factory."""

    factory_root: Path
    data_vault: Path
    media_vault: Path
    inbox_dir: Path
    projects_dir: Path
    game_root: Path | None = None
    m2ex_exe: Path | None = None
    catalog_db: Path | None = None
    db_backend: str = "sqlite"
    workers: int = 8
    min_grade_a_texture_px: int = 1024
    min_grade_b_texture_px: int = 512
    config_source: Path | None = None

    @classmethod
    def default(cls, dev_root: Path | str | None = None) -> "FactoryConfig":
        froot = _find_factory_root()
        root = Path(dev_root or os.environ.get("M2EX_DEV_ROOT") or froot.parent).resolve()
        return cls(
            factory_root=froot,
            data_vault=root / "m2ex-data-vault",
            media_vault=root / "asset-vault",
            inbox_dir=root / "inbox",
            projects_dir=root / "projects",
            game_root=None,
            m2ex_exe=None,
        )

    @classmethod
    def from_file(cls, config_path: Path | str) -> "FactoryConfig":
        cpath = Path(config_path).resolve()
        raw = json.loads(cpath.read_text(encoding="utf-8"))
        paths = raw.get("paths", raw)
        defaults = raw.get("defaults", {})
        froot = Path(paths.get("factory_root", _find_factory_root())).resolve()
        base_parent = froot.parent

        def _p(key: str, fallback: Path | None) -> Path | None:
            val = paths.get(key)
            if not val:
                return fallback
            p = Path(val)
            if not p.is_absolute():
                p = cpath.parent / p
            return p.resolve()

        return cls(
            factory_root=froot,
            data_vault=_p("data_vault", base_parent / "m2ex-data-vault"),  # type: ignore[arg-type]
            media_vault=_p("media_vault", base_parent / "asset-vault"),  # type: ignore[arg-type]
            inbox_dir=_p("inbox", base_parent / "inbox"),  # type: ignore[arg-type]
            projects_dir=_p("projects", base_parent / "projects"),  # type: ignore[arg-type]
            game_root=_p("game_root", None),
            m2ex_exe=_p("m2ex_exe", None),
            catalog_db=_p("catalog_db", None),
            db_backend=str(defaults.get("db_backend", "sqlite")).strip().lower() or "sqlite",
            workers=int(defaults.get("workers", 8)),
            min_grade_a_texture_px=int(defaults.get("min_grade_a_texture_px", 1024)),
            min_grade_b_texture_px=int(defaults.get("min_grade_b_texture_px", 512)),
            config_source=cpath,
        )

    @classmethod
    def load(cls, explicit_path: Path | str | None = None) -> "FactoryConfig":
        """Load config by priority: --config > env M2EX_FACTORY_CONFIG > factory.config.local.json > example > default."""
        if explicit_path:
            return cls.from_file(explicit_path)
        env_cfg = os.environ.get("M2EX_FACTORY_CONFIG")
        if env_cfg and Path(env_cfg).is_file():
            return cls.from_file(env_cfg)
        froot = _find_factory_root()
        for candidate in (
            froot / "factory.config.local.json",
            froot / "factory.config.example.json",
        ):
            if candidate.is_file():
                return cls.from_file(candidate)
        return cls.default()

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": "m2ex-factory-config/v1",
            "config_source": str(self.config_source) if self.config_source else None,
            "paths": {
                "factory_root": str(self.factory_root),
                "data_vault": str(self.data_vault),
                "media_vault": str(self.media_vault),
                "inbox": str(self.inbox_dir),
                "projects": str(self.projects_dir),
                "game_root": str(self.game_root) if self.game_root else None,
                "m2ex_exe": str(self.m2ex_exe) if self.m2ex_exe else None,
            },
            "defaults": {
                "workers": self.workers,
                "min_grade_a_texture_px": self.min_grade_a_texture_px,
                "min_grade_b_texture_px": self.min_grade_b_texture_px,
            },
        }

    def save_local(self, target_path: Path | str | None = None) -> Path:
        out = Path(target_path) if target_path else (self.factory_root / "factory.config.local.json")
        payload = self.to_dict()
        payload.pop("config_source", None)
        payload["paths"].pop("factory_root", None)
        out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return out

    @property
    def indexes_dir(self) -> Path:
        return self.data_vault / "indexes"

    @property
    def catalog_dir(self) -> Path:
        return self.data_vault / "catalog"

    @property
    def data_objects_dir(self) -> Path:
        return self.data_vault / "objects"

    @property
    def media_objects_dir(self) -> Path:
        return self.media_vault / "objects"

    @property
    def unit_cards_dir(self) -> Path:
        return self.media_vault / "unit_cards"

    def objects_dir_for_vault(self, vault: str) -> Path:
        if vault == "data":
            return self.data_objects_dir
        if vault == "unit_cards":
            return self.unit_cards_dir
        return self.media_objects_dir

    def ensure_dirs(self) -> None:
        for p in (
            self.indexes_dir,
            self.catalog_dir,
            self.data_objects_dir,
            self.media_objects_dir,
            self.unit_cards_dir,
            self.media_vault / "cloud_backups",
            self.inbox_dir,
            self.projects_dir,
        ):
            p.mkdir(parents=True, exist_ok=True)
