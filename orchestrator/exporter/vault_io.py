"""Vault CAS reading and path resolution helpers for mod export."""

from __future__ import annotations

import gzip
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb
from m2tw_indexer.parsers.campaign_data import parse_descr_regions_text, parse_descr_strat_text


def _read_vault_bytes(cfg: FactoryConfig, sha256: str, vault: str) -> bytes | None:
    """Read raw bytes of a CAS blob from ``cfg``'s data or media vault."""
    root = cfg.data_objects_dir if vault == "data" else cfg.media_objects_dir
    p = object_path(root, sha256)
    if not p.is_file():
        p = p.with_suffix(".gz")
    if not p.is_file():
        return None
    raw = p.read_bytes()
    return gzip.decompress(raw) if p.suffix == ".gz" else raw


def _read_vault_text(cfg: FactoryConfig, sha256: str, vault: str) -> str | None:
    """Read and decode a CAS blob from ``cfg``'s data or media vault."""
    data = _read_vault_bytes(cfg, sha256, vault)
    return data.decode("utf-8", errors="replace") if data is not None else None


def _resolve_region_settlement_tiles(conn, cfg: FactoryConfig, base_mod: str) -> dict[str, tuple[int, int]]:
    """Resolve ``{region_name: (x, y)}`` settlement coordinates from ``descr_regions.txt`` + ``map_regions.tga``."""
    import io
    from PIL import Image

    mods_to_try = [base_mod] if base_mod == "vanilla@m2tw" else [base_mod, "vanilla@m2tw"]
    reg_txt: str | None = None
    tga_bytes: bytes | None = None
    for mid in mods_to_try:
        if reg_txt is None:
            r_row = conn.execute(
                "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                "WHERE f.mod_id = ? AND lower(f.rel_path) LIKE '%descr_regions.txt' LIMIT 1",
                (mid,),
            ).fetchone()
            if r_row:
                reg_txt = _read_vault_text(cfg, r_row[0], r_row[1])
        if tga_bytes is None:
            t_row = conn.execute(
                "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                "WHERE f.mod_id = ? AND lower(f.rel_path) LIKE '%map_regions.tga' LIMIT 1",
                (mid,),
            ).fetchone()
            if t_row:
                tga_bytes = _read_vault_bytes(cfg, t_row[0], t_row[1])
        if reg_txt and tga_bytes:
            break

    if not reg_txt or not tga_bytes:
        return {}

    parsed = parse_descr_regions_text(reg_txt)
    rgb_to_region: dict[tuple[int, int, int], str] = {}
    for reg in (parsed.get("regions") or {}).values():
        rname = str(reg.get("region") or reg.get("region_name") or "").strip()
        rgb = reg.get("rgb") or {}
        if rname and isinstance(rgb, dict):
            key = (int(rgb.get("r", 0)), int(rgb.get("g", 0)), int(rgb.get("b", 0)))
            if key != (0, 0, 0):
                rgb_to_region[key] = rname

    im = Image.open(io.BytesIO(tga_bytes)).convert("RGB")
    w, h = im.size
    px = im.load()
    out: dict[str, tuple[int, int]] = {}
    for iy in range(h):
        for ix in range(w):
            if px[ix, iy] != (0, 0, 0):
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = ix + dx, iy + dy
                if 0 <= nx < w and 0 <= ny < h:
                    rname = rgb_to_region.get(px[nx, ny])
                    if rname and rname not in out:
                        out[rname] = (ix, h - 1 - iy)
                        break
    return out


def _strip_data_prefix(rel_path: str) -> str:
    norm = rel_path.strip().replace("\\", "/").lstrip("/")
    if norm.lower().startswith("data/"):
        return norm[5:]
    return norm
