"""Structured SHA-256 registry, override, and CAS reconstruction for secondary M2TW asset domains.

Covers the 6 remaining data/ domains defined in Section 5 of
``docs/specs/01_SHARED_CORE_AND_DATA_MODEL.md``:
- ``settlements``: ``data/settlements/**``, ``data/blockset/**``
- ``strat_models``: ``data/models_strat/**``, ``data/banners/**``, ``data/models_off_map/**``, ``data/models/**``
- ``siege_engines``: ``data/siege_engines/**``
- ``environment``: ``data/terrain/**``, ``data/vegetation/**``, ``data/new_vegetation/**``, ``data/battlefield/**``, ``data/models_terrain_blocks/**``, ``data/models_landscape/**``, ``data/overlaytextures/**``, ``data/textures/**``
- ``lighting_fx``: ``data/globallighting/**``, ``data/shaders/**``, ``data/models_effects/**``, ``data/cameras/**``
- ``media_fonts``: ``data/fmv/**``, ``data/cursors/**``, ``data/fonts/**``
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any, Iterable

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.ingest import load_mod_index

_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

VALID_ASSET_DOMAINS: tuple[str, ...] = (
    "settlements",
    "strat_models",
    "siege_engines",
    "environment",
    "lighting_fx",
    "media_fonts",
)

_DOMAIN_PREFIXES: tuple[tuple[str, str], ...] = (
    ("data/settlements/", "settlements"),
    ("data/blockset/", "settlements"),
    ("data/models_strat/", "strat_models"),
    ("data/banners/", "strat_models"),
    ("data/models_off_map/", "strat_models"),
    ("data/models/", "strat_models"),
    ("data/siege_engines/", "siege_engines"),
    ("data/terrain/", "environment"),
    ("data/vegetation/", "environment"),
    ("data/new_vegetation/", "environment"),
    ("data/battlefield/", "environment"),
    ("data/models_terrain_blocks/", "environment"),
    ("data/models_landscape/", "environment"),
    ("data/overlaytextures/", "environment"),
    ("data/textures/", "environment"),
    ("data/globallighting/", "lighting_fx"),
    ("data/shaders/", "lighting_fx"),
    ("data/models_effects/", "lighting_fx"),
    ("data/cameras/", "lighting_fx"),
    ("data/fmv/", "media_fonts"),
    ("data/cursors/", "media_fonts"),
    ("data/fonts/", "media_fonts"),
)


def is_valid_sha256(val: str | None) -> bool:
    return bool(val and _SHA256_RE.match(str(val).strip().lower()))


def normalize_domain_rel_path(rel_path: str) -> str:
    norm = str(rel_path or "").replace("\\", "/").strip().lstrip("/")
    while "//" in norm:
        norm = norm.replace("//", "/")
    return norm


def classify_asset_domain(rel_path: str) -> tuple[str, str] | None:
    """Return ``(domain, sub_type)`` for secondary asset paths, or ``None``."""
    norm = normalize_domain_rel_path(rel_path).lower()
    if not norm:
        return None
    # Strip optional mods/<name>/ prefix
    if norm.startswith("mods/"):
        parts = norm.split("/", 2)
        if len(parts) == 3 and parts[2].startswith("data/"):
            norm = parts[2]
    for prefix, domain in _DOMAIN_PREFIXES:
        if norm.startswith(prefix):
            sub_type = prefix.rstrip("/").split("/", 1)[-1]
            return domain, sub_type
    return None


def build_domain_registry_from_index(
    cfg: FactoryConfig,
    *,
    mod_id: str = "vanilla@m2tw",
) -> dict[str, dict[str, Any]]:
    """Build ``{rel_path: entry_dict}`` for all secondary asset domains in ``mod_id``."""
    idx = load_mod_index(mod_id, cfg)
    files = idx.get("files") or {}
    registry: dict[str, dict[str, Any]] = {}
    for rel_path, meta in sorted(files.items()):
        classified = classify_asset_domain(rel_path)
        if classified is None:
            continue
        domain, sub_type = classified
        norm = normalize_domain_rel_path(rel_path)
        sha = str((meta or {}).get("sha256") or "").strip().lower()
        vault = str((meta or {}).get("vault") or "media").strip() or "media"
        size = int((meta or {}).get("size") or 0)
        registry[norm] = {
            "rel_path": norm,
            "domain": domain,
            "sub_type": sub_type,
            "source_sha256": sha,
            "replacement_sha256": "",
            "effective_sha256": sha,
            "vault": vault,
            "replacement_vault": "",
            "size": size,
            "overridden": False,
            "notes": "",
        }
    return registry


def apply_domain_overrides(
    registry: dict[str, dict[str, Any]],
    overrides: dict[str, dict[str, Any]] | Iterable[dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    """Return a new registry dict with ``overrides`` applied by ``rel_path``."""
    out: dict[str, dict[str, Any]] = {k: dict(v) for k, v in registry.items()}
    by_low = {k.lower(): k for k in out.keys()}
    items = list(overrides.values()) if isinstance(overrides, dict) else list(overrides)
    for item in items:
        if not isinstance(item, dict):
            continue
        rel = normalize_domain_rel_path(str(item.get("rel_path") or ""))
        if not rel:
            continue
        rep_sha = str(item.get("replacement_sha256") or "").strip().lower()
        if not is_valid_sha256(rep_sha):
            raise ValueError(f"Invalid replacement_sha256 for {rel!r}: {rep_sha!r}")
        key = by_low.get(rel.lower(), rel)
        base = dict(out.get(key) or {})
        if not base:
            classified = classify_asset_domain(key)
            domain, sub_type = classified if classified else (str(item.get("domain") or "environment"), "custom")
            base = {
                "rel_path": key,
                "domain": domain,
                "sub_type": sub_type,
                "source_sha256": str(item.get("source_sha256") or "").strip().lower(),
                "vault": "media",
                "size": 0,
            }
        base["replacement_sha256"] = rep_sha
        base["effective_sha256"] = rep_sha
        base["replacement_vault"] = str(item.get("replacement_vault") or "media").strip() or "media"
        base["overridden"] = True
        if item.get("notes") is not None:
            base["notes"] = str(item.get("notes"))
        out[key] = base
        by_low[key.lower()] = key
    return out


def summarize_domain_registry(registry: dict[str, dict[str, Any]]) -> dict[str, Any]:
    by_domain: dict[str, dict[str, int]] = {d: {"total": 0, "overridden": 0} for d in VALID_ASSET_DOMAINS}
    overridden = 0
    for item in registry.values():
        dom = str(item.get("domain") or "environment")
        if dom not in by_domain:
            by_domain[dom] = {"total": 0, "overridden": 0}
        by_domain[dom]["total"] += 1
        if item.get("overridden"):
            by_domain[dom]["overridden"] += 1
            overridden += 1
    return {
        "total": len(registry),
        "overridden": overridden,
        "by_domain": by_domain,
    }


def _overrides_file(cfg: FactoryConfig, mod_id: str) -> Path:
    safe_mod = re.sub(r"[^a-zA-Z0-9_@.-]+", "_", str(mod_id or "vanilla@m2tw"))
    return cfg.data_vault / "asset_domains" / f"{safe_mod}.overrides.json"


def load_domain_overrides(cfg: FactoryConfig, *, mod_id: str = "vanilla@m2tw") -> dict[str, dict[str, Any]]:
    p = _overrides_file(cfg, mod_id)
    if not p.is_file():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return {str(k): dict(v) for k, v in data.items() if isinstance(v, dict)}
    except Exception:
        pass
    return {}


def save_domain_overrides(
    cfg: FactoryConfig,
    overrides: dict[str, dict[str, Any]],
    *,
    mod_id: str = "vanilla@m2tw",
) -> Path:
    p = _overrides_file(cfg, mod_id)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(overrides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return p


def reconstruct_domain_assets_from_registry(
    cfg: FactoryConfig,
    registry: dict[str, dict[str, Any]],
    out_dir: Path | str,
    *,
    only_overridden: bool = True,
) -> dict[str, Any]:
    """Copy effective SHA-256 objects from CAS into ``out_dir/<rel_path>``."""
    root = Path(out_dir)
    written: list[str] = []
    missing: list[dict[str, str]] = []
    for rel_path, entry in sorted(registry.items()):
        if only_overridden and not entry.get("overridden"):
            continue
        sha = str(entry.get("effective_sha256") or entry.get("replacement_sha256") or entry.get("source_sha256") or "").strip().lower()
        if not is_valid_sha256(sha):
            missing.append({"rel_path": rel_path, "sha256": sha, "reason": "invalid_sha256"})
            continue
        vault_hint = str(entry.get("replacement_vault") or entry.get("vault") or "media")
        src = object_path(cfg.objects_dir_for_vault(vault_hint), sha)
        if not src.is_file():
            alt_vault = "data" if vault_hint == "media" else "media"
            src = object_path(cfg.objects_dir_for_vault(alt_vault), sha)
        if not src.is_file():
            missing.append({"rel_path": rel_path, "sha256": sha, "reason": "missing_cas_object"})
            continue
        dst = root / rel_path
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        written.append(rel_path)
    return {
        "written_count": len(written),
        "missing_count": len(missing),
        "written": written,
        "missing": missing,
    }
