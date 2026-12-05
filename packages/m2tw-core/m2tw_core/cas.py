"""Content-Addressable Storage (CAS) primitives for dual Data/Media vaults."""

from __future__ import annotations

import hashlib
import os
import shutil
from pathlib import Path
from typing import Literal

VaultKind = Literal["data", "media", "unit_cards"]

# Extensions classified into Private Git Data Vault (pure text / definitions / scripts)
DATA_EXTENSIONS: frozenset[str] = frozenset({
    ".txt",
    ".cfg",
    ".xml",
    ".json",
    ".yaml",
    ".yml",
    ".ini",
    ".csv",
    ".lua",
    ".nut",
    ".bat",
    ".cmd",
    ".py",
    ".md",
    ".modeldb",
    ".strings",
    ".sql",
    ".gitignore",
})

# Transient / runtime-generated files skipped during mod ingestion
IGNORED_FILENAMES: frozenset[str] = frozenset({
    "thumbs.db",
    "desktop.ini",
    ".ds_store",
    "map.rwm",
    "system.log.txt",
})

IGNORED_EXTENSIONS: frozenset[str] = frozenset({
    ".log",
    ".tmp",
    ".bak",
    ".dmp",
})

IGNORED_TOP_DIRS: frozenset[str] = frozenset({
    "saves",
    "logs",
    ".git",
    "__pycache__",
})

MAX_DATA_FILE_BYTES = 25 * 1024 * 1024  # 25 MB safety guard for Git Data Vault
HASH_CHUNK_BYTES = 1024 * 1024  # 1 MB streaming read buffer


def sha256_file(path: Path) -> str:
    """Compute hex SHA-256 of a file using streaming 1 MB chunks."""
    h = hashlib.sha256()
    with path.open("rb") as fp:
        while True:
            chunk = fp.read(HASH_CHUNK_BYTES)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def should_ignore(rel_posix: str) -> bool:
    """Return True if a relative POSIX path is runtime junk that should not enter the index."""
    low = rel_posix.lower()
    parts = low.split("/")
    if any(p in IGNORED_TOP_DIRS for p in parts[:-1]):
        return True
    name = parts[-1]
    if name in IGNORED_FILENAMES:
        return True
    ext = Path(name).suffix.lower()
    if ext in IGNORED_EXTENSIONS:
        return True
    return False


def is_derived_unit_card(rel_posix: str) -> bool:
    """Return True if ``rel_posix`` is an ingested tactical unit card under ``ui/units`` or ``ui/unit_info``."""
    low = rel_posix.replace("\\", "/").lower()
    if not low.endswith(".tga"):
        return False
    return "/ui/units/" in f"/{low}" or "/ui/unit_info/" in f"/{low}"


def classify_vault(rel_posix: str, size_bytes: int) -> VaultKind:
    """Classify a file into 'data' (text CAS) or 'media' (pure SHA-256 binary CAS)."""
    ext = Path(rel_posix).suffix.lower()
    if ext in DATA_EXTENSIONS and size_bytes <= MAX_DATA_FILE_BYTES:
        return "data"
    return "media"


def object_path(objects_root: Path, digest: str) -> Path:
    """Return sharded CAS object path: <objects_root>/<digest[:2]>/<digest>."""
    return objects_root / digest[:2] / digest


def store_object(src: Path, objects_root: Path, digest: str) -> bool:
    """Store file into CAS atomically if absent. Returns True if newly written, False if deduplicated."""
    dst = object_path(objects_root, digest)
    if dst.exists():
        # Verify size matches; if corrupted, overwrite
        if dst.stat().st_size == src.stat().st_size:
            return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(f".{digest}.{os.getpid()}.tmp")
    try:
        shutil.copy2(src, tmp)
        os.replace(tmp, dst)
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass
    return True


def verify_object(objects_root: Path, digest: str, expected_size: int | None = None) -> bool:
    """Verify a CAS object exists, matches expected size, and re-hashes to digest."""
    dst = object_path(objects_root, digest)
    if not dst.is_file():
        return False
    if expected_size is not None and dst.stat().st_size != expected_size:
        return False
    return sha256_file(dst) == digest
