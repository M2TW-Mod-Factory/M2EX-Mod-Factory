"""Shared `.idx`/`.dat` archive reader for M2TW `pack.idx`+`pack.dat` and `skeletons.idx`+`skeletons.dat`."""

from __future__ import annotations

import struct
from pathlib import Path
from typing import Any


def _read_dat_slice(dat_path: Path, offset: int, size: int) -> bytes | None:
    if offset < 0 or size <= 0 or not dat_path.is_file():
        return None
    with dat_path.open("rb") as fp:
        fp.seek(offset)
        return fp.read(size)


def _normalize_pack_rel(target_cas_rel: str) -> bytes:
    needle = target_cas_rel.replace("\\", "/").lstrip("/").lower().encode("ascii", errors="ignore")
    if needle.startswith(b"mods/"):
        parts = needle.split(b"/", 2)
        if len(parts) == 3:
            needle = parts[2]
    return needle


def read_pack_anim_entry(anim_dir: Any, target_cas_rel: str) -> bytes | None:
    """Read a single `.cas` animation blob from M2TW `pack.idx` + `pack.dat`."""
    d = Path(anim_dir)
    idx_p = d / "pack.idx"
    dat_p = d / "pack.dat"
    if not idx_p.is_file() or not dat_p.is_file():
        return None
    pidx = idx_p.read_bytes()
    needle = _normalize_pack_rel(target_cas_rel)
    hit = pidx.lower().find(needle + b"\x00")
    if hit == -1 or hit < 21:
        return None
    _, off, sz, _, _, _, _ = struct.unpack_from("<3IfHHB", pidx, hit - 21)
    return _read_dat_slice(dat_p, off, sz)


def read_skeleton_dat_entry(anim_dir: Any, skeleton_name: str) -> bytes | None:
    """Read a single skeleton hierarchy blob from M2TW `skeletons.idx` + `skeletons.dat`."""
    d = Path(anim_dir)
    idx_p = d / "skeletons.idx"
    dat_p = d / "skeletons.dat"
    if not idx_p.is_file() or not dat_p.is_file():
        return None
    pidx = idx_p.read_bytes()
    needle = skeleton_name.strip().lower().encode("ascii", errors="ignore") + b"\x00"
    hit = pidx.lower().find(needle)
    if hit == -1 or hit < 12:
        return None
    name_len, off, sz = struct.unpack_from("<3I", pidx, hit - 12)
    if name_len != len(needle) or sz <= 0:
        return None
    return _read_dat_slice(dat_p, off, sz)
