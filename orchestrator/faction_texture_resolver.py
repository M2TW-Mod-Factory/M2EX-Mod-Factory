"""Resolve or auto-synthesize per-faction `.texture` SHA-256s when binding a paperdoll recipe to factions."""

from __future__ import annotations

import hashlib
import io
import json
import sqlite3
from pathlib import Path
from typing import Any

from PIL import Image

from m2tw_atlas.faction_palette import decompose_faction_textures, synthesize_faction_texture
from m2tw_atlas.reskin import decode_texture_bytes, encode_image_to_m2tw_texture, list_unit_textures_from_cas
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig

_DEFAULT_FACTION_COLORS: dict[str, tuple[int, int, int]] = {
    "england": (185, 34, 34),
    "france": (36, 78, 168),
    "hre": (212, 175, 55),
    "spain": (215, 165, 35),
    "venice": (175, 42, 42),
    "sicily": (195, 195, 200),
    "milan": (46, 138, 68),
    "scotland": (42, 96, 178),
    "byzantium": (128, 36, 118),
    "russia": (42, 110, 68),
    "moors": (198, 128, 32),
    "turks": (38, 128, 72),
    "egypt": (210, 175, 48),
    "denmark": (165, 34, 42),
    "portugal": (220, 220, 225),
    "poland": (188, 38, 48),
    "hungary": (158, 42, 42),
    "papal_states": (225, 195, 72),
    "teutons": (225, 225, 230),
    "mongols": (140, 88, 46),
    "timurids": (110, 32, 48),
}


def _load_faction_colors(cfg: FactoryConfig) -> dict[str, tuple[int, int, int]]:
    colors = dict(_DEFAULT_FACTION_COLORS)
    db_path = cfg.data_vault / "db" / "factory.db"
    if not db_path.is_file():
        return colors
    try:
        con = sqlite3.connect(str(db_path))
        rows = con.execute("SELECT record_json FROM config_records WHERE kind = 'faction'").fetchall()
        con.close()
        for (rj,) in rows:
            doc = json.loads(rj or "{}")
            fid = str(doc.get("faction") or doc.get("name") or "").strip().lower()
            pc = doc.get("primary_colour") or doc.get("primary_color")
            if fid and isinstance(pc, (list, tuple)) and len(pc) >= 3:
                colors[fid] = (int(pc[0]), int(pc[1]), int(pc[2]))
    except Exception:
        pass
    return colors


def _read_cas_bytes(cfg: FactoryConfig, sha: str) -> bytes | None:
    if not sha:
        return None
    for root in (cfg.media_objects_dir, cfg.data_objects_dir):
        p = object_path(root, sha.lower())
        if p.is_file():
            return p.read_bytes()
    return None


def resolve_faction_textures_for_recipe(
    cfg: FactoryConfig,
    *,
    source_unit_id: str,
    skin_texture_sha: str,
    factions: list[str],
) -> dict[str, dict[str, Any]]:
    """Map each bound faction to a matched, synthesized, or fallback texture SHA-256."""
    if not factions:
        return {}

    existing_by_fac: dict[str, str] = {}
    if source_unit_id:
        try:
            utex = list_unit_textures_from_cas(source_unit_id, cfg)
            for item in utex.get("textures") or []:
                fac = str(item.get("faction") or "").strip().lower()
                sha = str(item.get("sha256") or "").strip().lower()
                if fac and sha and fac not in existing_by_fac:
                    existing_by_fac[fac] = sha
        except Exception:
            pass

    # Prepare palette decomposition lazily if any faction needs synthesis
    decomp: dict[str, Any] | None = None
    ref_header_48: bytes | None = None
    if any(f.lower() not in existing_by_fac for f in factions) and len(existing_by_fac) >= 2:
        raw_map: dict[str, bytes] = {}
        for fac, sha in existing_by_fac.items():
            raw = _read_cas_bytes(cfg, sha)
            if raw:
                raw_map[fac] = raw
                if ref_header_48 is None:
                    try:
                        _, hdr = decode_texture_bytes(raw)
                        ref_header_48 = hdr
                    except Exception:
                        pass
        if len(raw_map) >= 2:
            try:
                cand = decompose_faction_textures(raw_map)
                if cand.get("mode") == "palette_dedup" and cand.get("base_template_png_bytes") and cand.get("mask_png_bytes"):
                    decomp = cand
            except Exception:
                decomp = None

    faction_colors = _load_faction_colors(cfg)
    result: dict[str, dict[str, Any]] = {}
    for fid in factions:
        fl = fid.strip().lower()
        if not fl:
            continue
        if fl in existing_by_fac:
            result[fl] = {"sha256": existing_by_fac[fl], "mode": "matched"}
            continue
        if decomp is not None:
            rgb = faction_colors.get(fl, (140, 140, 145))
            try:
                synth_png = synthesize_faction_texture(
                    decomp["base_template_png_bytes"],
                    decomp["mask_png_bytes"],
                    rgb,
                )
                synth_im = Image.open(io.BytesIO(synth_png)).convert("RGBA")
                tex_bytes = encode_image_to_m2tw_texture(synth_im, header_48=ref_header_48)
                tex_sha = hashlib.sha256(tex_bytes).hexdigest()
                dst = object_path(cfg.media_objects_dir, tex_sha)
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.is_file():
                    dst.write_bytes(tex_bytes)
                result[fl] = {
                    "sha256": tex_sha,
                    "mode": "synthesized",
                    "color_rgb": list(rgb),
                }
                continue
            except Exception:
                pass
        result[fl] = {"sha256": skin_texture_sha, "mode": "fallback_base"}
    return result
