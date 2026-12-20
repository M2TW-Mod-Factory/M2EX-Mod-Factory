"""Atomic `.texture` orphan-pruning and SHA256 deduplication for M2TW/M2EX mods.

- `audit_mod_textures(mod_dir)`: read-only audit finding orphan `.texture` files
  not referenced in `data/unit_models/battle_models.modeldb` and byte-identical
  SHA256 duplicate groups.
- `dedup_mod_textures(mod_dir, ...)`: removes orphans, rewrites Boost length-prefixed
  path tokens in `battle_models.modeldb` to point duplicates at a single canonical
  file, removes duplicate files, and validates the updated `modeldb`.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from .linter import lint_modeldb_char_counts


def _replace_boost_path_token(blob: bytes, old_rel: str, new_rel: str) -> tuple[bytes, int]:
    """Replace exact Boost length-prefixed `<len> <path>` tokens inside `battle_models.modeldb`."""
    old_tok = f"{len(old_rel)} {old_rel}".encode("ascii")
    new_tok = f"{len(new_rel)} {new_rel}".encode("ascii")
    count = blob.count(old_tok)
    if count == 0:
        return blob, 0
    return blob.replace(old_tok, new_tok), count


def audit_mod_textures(mod_dir: Path | str) -> dict[str, Any]:
    """Read-only audit of `.texture` orphans and exact SHA256 duplicates inside `mod_dir`."""
    root = Path(mod_dir)
    data_dir = root / "data"
    modeldb_path = data_dir / "unit_models" / "battle_models.modeldb"
    if not data_dir.is_dir() or not modeldb_path.is_file():
        return {
            "total_textures": 0,
            "total_bytes": 0,
            "orphans": [],
            "duplicate_groups": [],
            "reclaimable_bytes": 0,
        }

    db_bytes = modeldb_path.read_bytes()
    db_low = db_bytes.lower()
    orphans: list[dict[str, Any]] = []
    by_sha: dict[str, list[dict[str, Any]]] = {}
    total_bytes = 0
    total_count = 0

    for path in sorted(data_dir.rglob("*.texture")):
        raw = path.read_bytes()
        rel = path.relative_to(data_dir).as_posix()
        size = len(raw)
        total_bytes += size
        total_count += 1
        sha = hashlib.sha256(raw).hexdigest()
        is_used = rel.lower().encode("ascii") in db_low
        rec = {"rel": rel, "size_bytes": size, "sha256": sha}
        if not is_used:
            orphans.append(rec)
        else:
            by_sha.setdefault(sha, []).append(rec)

    dup_groups = [
        {"sha256": sha, "canonical": recs[0]["rel"], "duplicates": [r["rel"] for r in recs[1:]], "size_bytes": recs[0]["size_bytes"]}
        for sha, recs in by_sha.items()
        if len(recs) > 1
    ]
    reclaimable = sum(o["size_bytes"] for o in orphans) + sum(
        g["size_bytes"] * len(g["duplicates"]) for g in dup_groups
    )
    return {
        "total_textures": total_count,
        "total_bytes": total_bytes,
        "orphans": orphans,
        "duplicate_groups": dup_groups,
        "reclaimable_bytes": reclaimable,
    }


def dedup_mod_textures(
    mod_dir: Path | str,
    *,
    remove_orphans: bool = True,
    merge_duplicates: bool = True,
) -> dict[str, Any]:
    """Prune orphan `.texture` files and collapse SHA256 duplicates safely in `mod_dir`."""
    root = Path(mod_dir)
    data_dir = root / "data"
    modeldb_path = data_dir / "unit_models" / "battle_models.modeldb"
    audit = audit_mod_textures(root)
    if not modeldb_path.is_file():
        return {**audit, "removed_files": [], "rewritten_refs": 0}

    removed: list[str] = []
    rewritten_refs = 0
    if merge_duplicates and audit["duplicate_groups"]:
        db_bytes = modeldb_path.read_bytes()
        for grp in audit["duplicate_groups"]:
            canon = grp["canonical"]
            for dup_rel in grp["duplicates"]:
                db_bytes, n = _replace_boost_path_token(db_bytes, dup_rel, canon)
                rewritten_refs += n
                dup_path = data_dir / dup_rel
                if dup_path.is_file():
                    dup_path.unlink()
                    removed.append(dup_rel)
        issues = lint_modeldb_char_counts(db_bytes.decode("latin1"))
        if issues:
            raise ValueError(f"battle_models.modeldb failed validation after texture dedup: {issues[0].message}")
        modeldb_path.write_bytes(db_bytes)

    if remove_orphans and audit["orphans"]:
        for orph in audit["orphans"]:
            op = data_dir / orph["rel"]
            if op.is_file():
                op.unlink()
                removed.append(orph["rel"])

    return {
        **audit,
        "removed_files": removed,
        "rewritten_refs": rewritten_refs,
    }
