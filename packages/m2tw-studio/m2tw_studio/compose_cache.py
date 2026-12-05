"""Joint-key cache for composited UI images (card/heraldry) so Pillow runs only when inputs change.

Cache key = SHA-256 of (base_sha256, foreground_sha256, canonical params). Identical inputs always
map to the same cache file; unchanged inputs never invoke the compose function again.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Callable

from m2tw_core.canonical import canonical_sha256
from m2tw_core.config import FactoryConfig


def compose_cache_dir(config: FactoryConfig) -> Path:
    return config.media_vault / "cache" / "compose"


def compose_key(base_sha256: str, fg_sha256: str, params: dict[str, Any] | None = None) -> str:
    return canonical_sha256({"base": base_sha256, "fg": fg_sha256, "params": params or {}})


def composite_cached(
    config: FactoryConfig,
    base_sha256: str,
    fg_sha256: str,
    compose_fn: Callable[[], bytes],
    params: dict[str, Any] | None = None,
    *,
    ext: str = ".png",
) -> tuple[Path, bool]:
    """Return (cache_path, was_cache_hit). `compose_fn` is invoked only on a miss."""
    key = compose_key(base_sha256, fg_sha256, params)
    path = compose_cache_dir(config) / key[:2] / f"{key}{ext}"
    if path.is_file() and path.stat().st_size > 0:
        return path, True
    data = compose_fn()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{key}.{os.getpid()}.tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)
    return path, False
