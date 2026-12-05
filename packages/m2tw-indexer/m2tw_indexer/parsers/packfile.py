"""Pure-Python Medieval II: Total War `.pack` (v3) archive reader with LZO1X decompression."""

from __future__ import annotations

import struct
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

PACK_MAGIC = b"PACK"
PACK_BLOCK_UNCOMPRESSED = 65536


@dataclass(frozen=True)
class PackEntry:
    rel_path: str
    data_offset: int
    start_block: int
    end_block: int
    uncompressed_size: int
    compressed_size: int
    block_sizes: tuple[int, ...]


def decompress_lzo1x(src: bytes, expected_len: int) -> bytes:
    """Pure-Python LZO1X-1 decompressor (compatible with M2TW PACK v3 blocks)."""
    out = bytearray()
    n = len(src)
    ip = 0

    def _copy_match(m_off: int, m_len: int) -> None:
        start = len(out) - m_off
        if start < 0:
            raise ValueError(f"LZO1X lookbehind out of bounds: {m_off} > {len(out)}")
        if m_off >= m_len:
            out.extend(out[start : start + m_len])
        elif m_off == 1:
            out.extend(bytes([out[start]]) * m_len)
        else:
            for k in range(m_len):
                out.append(out[start + k])

    if ip >= n:
        return bytes(out)

    t = src[ip]
    if t > 17:
        ip += 1
        t -= 17
        if t < 4:
            # match_next
            out.extend(src[ip : ip + t])
            ip += t
            t = src[ip]
            ip += 1
            goto_match = True
        else:
            out.extend(src[ip : ip + t])
            ip += t
            goto_first_literal = True
            goto_match = False
    else:
        goto_first_literal = False
        goto_match = False

    while True:
        if not goto_match and not goto_first_literal:
            t = src[ip]
            ip += 1
            if t < 16:
                if t == 0:
                    while src[ip] == 0:
                        t += 255
                        ip += 1
                    t += 15 + src[ip]
                    ip += 1
                lit_len = t + 3
                out.extend(src[ip : ip + lit_len])
                ip += lit_len
                goto_first_literal = True
            else:
                goto_match = True

        if goto_first_literal:
            goto_first_literal = False
            t = src[ip]
            ip += 1
            if t < 16:
                m_off = 1 + 0x0800 + (t >> 2) + (src[ip] << 2)
                ip += 1
                _copy_match(m_off, 3)
                # match_done
                t = src[ip - 2] & 3
                if t == 0:
                    continue
                out.extend(src[ip : ip + t])
                ip += t
                t = src[ip]
                ip += 1
                goto_match = True
            else:
                goto_match = True

        while goto_match:
            if t >= 64:
                m_off = 1 + ((t >> 2) & 7) + (src[ip] << 3)
                ip += 1
                m_len = (t >> 5) - 1 + 2
                _copy_match(m_off, m_len)
            elif t >= 32:
                t &= 31
                if t == 0:
                    while src[ip] == 0:
                        t += 255
                        ip += 1
                    t += 31 + src[ip]
                    ip += 1
                b0 = src[ip]
                b1 = src[ip + 1]
                ip += 2
                m_off = 1 + (b0 >> 2) + (b1 << 6)
                _copy_match(m_off, t + 2)
            elif t >= 16:
                m_off = (t & 8) << 11
                t &= 7
                if t == 0:
                    while src[ip] == 0:
                        t += 255
                        ip += 1
                    t += 7 + src[ip]
                    ip += 1
                b0 = src[ip]
                b1 = src[ip + 1]
                ip += 2
                m_off += (b0 >> 2) + (b1 << 6)
                if m_off == 0:
                    # EOF marker
                    return bytes(out)
                m_off += 0x4000
                _copy_match(m_off, t + 2)
            else:
                m_off = 1 + (t >> 2) + (src[ip] << 2)
                ip += 1
                _copy_match(m_off, 2)

            # match_done: check trailing 2 bits of the previous match token byte
            t_next = src[ip - 2] & 3
            if t_next == 0:
                goto_match = False
                break
            out.extend(src[ip : ip + t_next])
            ip += t_next
            t = src[ip]
            ip += 1

    return bytes(out)


def list_pack_entries(pack_path: Path) -> list[PackEntry]:
    """Read only the header and directory table of an M2TW .pack archive (fast, zero decompression)."""
    with pack_path.open("rb") as fp:
        hdr = fp.read(20)
        if len(hdr) < 20:
            raise ValueError(f"Invalid .pack header (too short): {pack_path}")
        magic, ver, count, tbl_size, num_blocks = struct.unpack("<4sIIII", hdr)
        if magic != PACK_MAGIC:
            raise ValueError(f"Not an M2TW PACK file (magic={magic!r}): {pack_path}")

        offs = struct.unpack(f"<{count}I", fp.read(count * 4))
        blks = struct.unpack(f"<{num_blocks}I", fp.read(num_blocks * 4))
        tbl = fp.read(tbl_size)

    entries: list[PackEntry] = []
    for i in range(count):
        o = offs[i]
        doff, sblk, usz, csz = struct.unpack("<IIII", tbl[o : o + 16])
        end_nul = tbl.find(b"\x00", o + 16)
        raw_path = tbl[o + 16 : end_nul].decode("latin-1").replace("\\", "/").lstrip("/")
        eblk = struct.unpack("<I", tbl[offs[i + 1] + 4 : offs[i + 1] + 8])[0] if i + 1 < count else num_blocks
        entries.append(
            PackEntry(
                rel_path=raw_path,
                data_offset=doff,
                start_block=sblk,
                end_block=eblk,
                uncompressed_size=usz,
                compressed_size=csz,
                block_sizes=tuple(blks[sblk:eblk]),
            )
        )
    return entries


def read_pack_entry_bytes(fp, entry: PackEntry) -> bytes:
    """Read and decompress a single PackEntry from an open binary file handle."""
    if entry.uncompressed_size == 0:
        return b""
    fp.seek(entry.data_offset)
    if entry.compressed_size == entry.uncompressed_size or not entry.block_sizes:
        return fp.read(entry.uncompressed_size)

    out = bytearray()
    remaining = entry.uncompressed_size
    for bsz in entry.block_sizes:
        chunk = fp.read(bsz)
        expected = min(PACK_BLOCK_UNCOMPRESSED, remaining)
        if bsz == expected:
            out.extend(chunk)
        else:
            dec = decompress_lzo1x(chunk, expected)
            out.extend(dec)
        remaining -= expected
    return bytes(out)


def iter_pack_files(pack_path: Path) -> Iterator[tuple[str, bytes]]:
    """Stream (rel_posix_path, uncompressed_bytes) for all entries in a .pack archive."""
    entries = list_pack_entries(pack_path)
    with pack_path.open("rb") as fp:
        for entry in entries:
            yield entry.rel_path, read_pack_entry_bytes(fp, entry)
