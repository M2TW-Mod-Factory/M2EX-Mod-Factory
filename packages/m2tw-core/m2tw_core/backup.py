"""Incremental chunked 7-Zip cloud backup packer (`factory pack`).

Backs up `asset-vault/objects/` (strictly excluding official Steam `official_base` objects)
into incremental multi-volume `.7z` archives (<= 2 GB per volume by default) inside
`asset-vault/cloud_backups/`, plus optional M2EX engine snapshot.
"""

from __future__ import annotations

import json
import subprocess
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.archive import find_7z
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig


@dataclass
class BackupReport:
    mode: str  # "dry_run" | "packed"
    backup_dir: str
    total_third_party_objects: int
    already_backed_up: int
    new_objects_count: int
    new_objects_bytes: int
    volume_mb: int
    archive_files: list[str] = field(default_factory=list)
    m2ex_archive: str | None = None
    manifest_path: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _manifest_path(config: FactoryConfig) -> Path:
    d = config.media_vault / "cloud_backups"
    d.mkdir(parents=True, exist_ok=True)
    return d / "backup_manifest.json"


def load_backup_manifest(config: FactoryConfig) -> dict[str, Any]:
    mp = _manifest_path(config)
    if not mp.is_file():
        return {"schema": "m2ex-cloud-backup/v1", "backed_up_sha256": [], "batches": []}
    return json.loads(mp.read_text(encoding="utf-8"))


def collect_third_party_media_objects(config: FactoryConfig) -> tuple[dict[str, int], int]:
    """Return ({sha256: size_bytes}, official_excluded_count) across all indexed mods.

    Strictly excludes objects belonging solely to `tier == "official_base"` indexes.
    """
    official_hashes: set[str] = set()
    mod_hashes: dict[str, int] = {}

    if config.indexes_dir.is_dir():
        for idx_p in sorted(config.indexes_dir.glob("*.json")):
            try:
                raw = json.loads(idx_p.read_text(encoding="utf-8"))
            except Exception:
                continue
            tier = raw.get("tier", "mod")
            for meta in raw.get("files", {}).values():
                if meta.get("vault") != "media":
                    continue
                sha = meta.get("sha256")
                if not sha:
                    continue
                if tier == "official_base":
                    official_hashes.add(sha)
                else:
                    obj_p = object_path(config.media_objects_dir, sha)
                    if obj_p.is_file():
                        mod_hashes[sha] = int(meta.get("size") or obj_p.stat().st_size)

    # Also include any loose binary files placed directly in asset-vault/objects not in official_hashes
    # (only keep objects that exist on disk)
    filtered = {sha: sz for sha, sz in mod_hashes.items() if sha not in official_hashes}
    return filtered, len(official_hashes)


def pack_cloud_backup(
    config: FactoryConfig,
    *,
    dry_run: bool = False,
    volume_mb: int = 2000,
    include_m2ex: bool = False,
    compression_level: int = 1,
) -> BackupReport:
    """Create an incremental chunked `.7z` backup of new non-official CAS media objects."""
    bdir = config.media_vault / "cloud_backups"
    bdir.mkdir(parents=True, exist_ok=True)
    mp = _manifest_path(config)
    manifest = load_backup_manifest(config)
    already = set(manifest.get("backed_up_sha256", []))

    mod_objs, _ = collect_third_party_media_objects(config)
    pending = {sha: sz for sha, sz in mod_objs.items() if sha not in already}
    pending_bytes = sum(pending.values())

    if dry_run or (not pending and not include_m2ex):
        return BackupReport(
            mode="dry_run" if dry_run else "packed",
            backup_dir=str(bdir),
            total_third_party_objects=len(mod_objs),
            already_backed_up=len(already),
            new_objects_count=len(pending),
            new_objects_bytes=pending_bytes,
            volume_mb=volume_mb,
            manifest_path=str(mp),
        )

    seven_z = find_7z()
    if not seven_z:
        raise RuntimeError("7z executable not found. Install 7-Zip (Windows) or p7zip-full (Linux) to run `factory pack`.")

    stamp = datetime.now(timezone.utc).astimezone().strftime("%Y%m%d_%H%M%S")
    batch_num = len(manifest.get("batches", [])) + 1
    archive_files: list[str] = []

    if pending:
        base_archive = bdir / f"asset_vault_inc_{batch_num:03d}_{stamp}.7z"
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".lst", delete=False) as tf:
            list_file = Path(tf.name)
            for sha in sorted(pending.keys()):
                tf.write(f"objects/{sha[:2]}/{sha}\n")
        try:
            cmd = [
                seven_z,
                "a",
                f"-mx={compression_level}",
                f"-v{volume_mb}m",
                "-y",
                str(base_archive),
                f"@{list_file}",
            ]
            res = subprocess.run(cmd, cwd=str(config.media_vault), capture_output=True, text=True)
            if res.returncode != 0:
                raise RuntimeError(f"7z failed (code {res.returncode}): {res.stderr or res.stdout}")
        finally:
            list_file.unlink(missing_ok=True)

        # Collect generated volume files (.7z or .7z.001, .7z.002...)
        archive_files = sorted(str(p) for p in bdir.glob(f"{base_archive.name}*"))
        already.update(pending.keys())
        manifest["backed_up_sha256"] = sorted(already)
        manifest.setdefault("batches", []).append({
            "batch": batch_num,
            "created_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
            "objects_count": len(pending),
            "bytes": pending_bytes,
            "archives": [Path(a).name for a in archive_files],
        })
        mp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    m2ex_arc_str: str | None = None
    if include_m2ex and config.m2ex_exe and config.m2ex_exe.is_file():
        groot = config.m2ex_exe.parent
        m2ex_out = bdir / f"M2EX_engine_{stamp}.7z"
        # Pack top-level M2EX binaries & DLLs (never giant vanilla .pack or mods/)
        candidates = [
            p.name
            for p in groot.iterdir()
            if p.is_file() and p.suffix.lower() in {".exe", ".dll", ".pdb", ".nut", ".ini", ".cfg", ".txt"}
            and p.stat().st_size < 100 * 1024 * 1024
        ]
        if candidates:
            cmd = [seven_z, "a", "-mx=5", "-y", str(m2ex_out), *candidates]
            res = subprocess.run(cmd, cwd=str(groot), capture_output=True, text=True)
            if res.returncode == 0:
                m2ex_arc_str = str(m2ex_out)

    return BackupReport(
        mode="packed",
        backup_dir=str(bdir),
        total_third_party_objects=len(mod_objs),
        already_backed_up=len(already) - len(pending),
        new_objects_count=len(pending),
        new_objects_bytes=pending_bytes,
        volume_mb=volume_mb,
        archive_files=archive_files,
        m2ex_archive=m2ex_arc_str,
        manifest_path=str(mp),
    )
