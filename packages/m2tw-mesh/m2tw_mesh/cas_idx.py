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


def _is_ascii_path(buf: bytes) -> bool:
    return bool(buf) and all(32 <= b < 127 for b in buf)


def iter_skeleton_dat_entries(idx_bytes: bytes, dat_bytes: bytes) -> list[tuple[str, bytes]]:
    """Extract all `(skeleton_name, cas_bytes)` entries from `skeletons.idx` + `skeletons.dat`."""
    dat_len = len(dat_bytes)
    idx_len = len(idx_bytes)
    start = -1
    for probe in range(0, min(64, max(0, idx_len - 14))):
        name_len, off, sz = struct.unpack_from("<3I", idx_bytes, probe)
        if 2 <= name_len <= 128 and probe + 12 + name_len <= idx_len and sz > 0 and off + sz <= dat_len:
            raw_name = idx_bytes[probe + 12 : probe + 12 + name_len]
            if raw_name.endswith(b"\x00") and _is_ascii_path(raw_name[:-1]):
                start = probe
                break
    if start < 0:
        return []

    out: list[tuple[str, bytes]] = []
    pos = start
    while pos + 12 < idx_len:
        name_len, off, sz = struct.unpack_from("<3I", idx_bytes, pos)
        if name_len < 2 or pos + 12 + name_len > idx_len:
            break
        raw_name = idx_bytes[pos + 12 : pos + 12 + name_len]
        name = raw_name.rstrip(b"\x00").decode("ascii", errors="ignore").strip()
        if name and sz > 0 and off + sz <= dat_len:
            out.append((name, dat_bytes[off : off + sz]))
        pos += 12 + name_len
    return out


def iter_pack_anim_entries(idx_bytes: bytes, dat_bytes: bytes) -> list[tuple[str, bytes]]:
    """Extract all `(cas_rel_path, cas_bytes)` entries from `pack.idx` + `pack.dat`."""
    dat_len = len(dat_bytes)
    idx_len = len(idx_bytes)
    start = -1
    for probe in range(0, min(64, max(0, idx_len - 25))):
        _, off, sz, _, _, _, _ = struct.unpack_from("<3IfHHB", idx_bytes, probe)
        if sz <= 0 or off + sz > dat_len:
            continue
        nul = idx_bytes.find(b"\x00", probe + 21, min(idx_len, probe + 280))
        if nul > probe + 21:
            cand = idx_bytes[probe + 21 : nul]
            if cand.lower().endswith(b".cas") and _is_ascii_path(cand):
                start = probe
                break
    if start < 0:
        return []

    out: list[tuple[str, bytes]] = []
    pos = start
    while pos + 21 < idx_len:
        _, off, sz, _, _, _, _ = struct.unpack_from("<3IfHHB", idx_bytes, pos)
        nul = idx_bytes.find(b"\x00", pos + 21, min(idx_len, pos + 512))
        if nul == -1:
            break
        rel = idx_bytes[pos + 21 : nul].decode("ascii", errors="ignore").replace("\\", "/").lstrip("/")
        if rel and sz > 0 and off + sz <= dat_len:
            out.append((rel, dat_bytes[off : off + sz]))
        pos = nul + 1
    return out
