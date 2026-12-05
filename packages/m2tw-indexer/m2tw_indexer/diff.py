"""Compare two ingested Mod Indexes (`factory diff <mod>@<v1> <mod>@<v2>`)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_indexer.reconstruct import load_mod_index


@dataclass
class DiffReport:
    from_mod: str
    to_mod: str
    added: list[str]
    removed: list[str]
    modified_data: list[str]
    modified_media: list[str]
    unchanged_count: int

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def diff_mod_indexes(mod_a: str, mod_b: str, config: FactoryConfig) -> DiffReport:
    """Compute exact file-level diff between two indexed mod versions."""
    idx_a = load_mod_index(mod_a, config)["files"]
    idx_b = load_mod_index(mod_b, config)["files"]

    keys_a = set(idx_a.keys())
    keys_b = set(idx_b.keys())

    added = sorted(keys_b - keys_a)
    removed = sorted(keys_a - keys_b)
    modified_data: list[str] = []
    modified_media: list[str] = []
    unchanged = 0

    for k in sorted(keys_a & keys_b):
        if idx_a[k]["sha256"] == idx_b[k]["sha256"]:
            unchanged += 1
        else:
            if idx_b[k]["vault"] == "data":
                modified_data.append(k)
            else:
                modified_media.append(k)

    return DiffReport(
        from_mod=mod_a,
        to_mod=mod_b,
        added=added,
        removed=removed,
        modified_data=modified_data,
        modified_media=modified_media,
        unchanged_count=unchanged,
    )
