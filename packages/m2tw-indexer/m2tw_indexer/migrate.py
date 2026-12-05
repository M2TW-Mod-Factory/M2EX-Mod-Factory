"""M0/M1 migration helpers: CAS preflight (no re-hashing), vault snapshot tag, and index v1 -> v2 upgrade."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig


def preflight_cas(config: FactoryConfig) -> dict[str, Any]:
    """Light CAS integrity check: every indexed object exists with the expected size (no SHA-256 recompute)."""
    checked = 0
    missing: list[str] = []
    size_mismatch: list[str] = []
    per_index: dict[str, dict[str, int]] = {}
    seen: set[tuple[str, str]] = set()
    for idx_path in sorted(config.indexes_dir.glob("*.json")):
        idx = json.loads(idx_path.read_text(encoding="utf-8"))
        tier = idx.get("tier", "")
        stat = {"files": 0, "missing": 0, "size_mismatch": 0, "skipped_official_index_only": 0}
        for rel, meta in idx.get("files", {}).items():
            stat["files"] += 1
            key = (meta["vault"], meta["sha256"])
            if key in seen:
                continue
            seen.add(key)
            root = config.data_objects_dir if meta["vault"] == "data" else config.media_objects_dir
            p = object_path(root, meta["sha256"])
            checked += 1
            try:
                st = p.stat()
            except OSError:
                if tier == "official_base":
                    stat["skipped_official_index_only"] += 1
                    continue
                stat["missing"] += 1
                missing.append(f"{idx_path.stem}:{rel}")
                continue
            if st.st_size != meta["size"]:
                stat["size_mismatch"] += 1
                size_mismatch.append(f"{idx_path.stem}:{rel}")
        per_index[idx_path.stem] = stat
    return {
        "unique_objects_checked": checked,
        "missing": len(missing),
        "size_mismatch": len(size_mismatch),
        "missing_sample": missing[:10],
        "size_mismatch_sample": size_mismatch[:10],
        "per_index": per_index,
        "ok": not missing and not size_mismatch,
    }


def snapshot_vault(config: FactoryConfig, tag: str = "pre-v2-migration") -> dict[str, Any]:
    """Tag the private data-vault git repo (after committing any pending state) so M1 is reversible."""
    repo = config.data_vault
    if not (repo / ".git").exists():
        return {"tagged": False, "reason": "data vault is not a git repository"}

    def git(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=False)

    git("add", "-A")
    commit = git("commit", "-m", f"snapshot before v2 migration ({tag})")
    tagged = git("tag", "-f", tag)
    head = git("rev-parse", "--short", "HEAD")
    return {
        "tagged": tagged.returncode == 0,
        "tag": tag,
        "head": head.stdout.strip(),
        "committed_pending": commit.returncode == 0,
    }


def migrate_indexes_to_v2(config: FactoryConfig, *, commit: bool = False) -> dict[str, Any]:
    """Add `schema_version=2` and `engine='m2ex'` to v1 indexes. Never modifies file entries."""
    changed: list[str] = []
    already: list[str] = []
    for idx_path in sorted(config.indexes_dir.glob("*.json")):
        idx = json.loads(idx_path.read_text(encoding="utf-8"))
        if idx.get("schema_version") == 2 and idx.get("engine"):
            already.append(idx_path.stem)
            continue
        upgraded: dict[str, Any] = {}
        for k, v in idx.items():
            if k == "schema":
                upgraded["schema"] = "m2ex-mod-index/v2"
                upgraded["schema_version"] = 2
                upgraded["engine"] = idx.get("engine", "m2ex")
            elif k in ("schema_version", "engine"):
                continue
            else:
                upgraded[k] = v
        changed.append(idx_path.stem)
        if commit:
            tmp = idx_path.with_name(f".{idx_path.name}.{os.getpid()}.tmp")
            tmp.write_text(json.dumps(upgraded, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            os.replace(tmp, idx_path)
    return {"mode": "commit" if commit else "dry-run", "upgraded": changed, "already_v2": already}
