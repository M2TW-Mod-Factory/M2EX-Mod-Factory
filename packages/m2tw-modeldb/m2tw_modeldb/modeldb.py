"""Parser for Medieval II `battle_models.modeldb` (Boost serialization::archive 3)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

# Matches length-prefixed asset paths inside battle_models.modeldb (supports spaces inside paths!)
_PATH_PREFIX_RE = re.compile(r"^\s*(\d+)\s+(unit_models/|unit_sprites/|models_unit/)", re.I)
_ASSET_EXT_RE = re.compile(r"(?:unit_models|unit_sprites|models_unit)/.+?\.(?:mesh|texture|dds|tga|spr)(?=\s|$)", re.I)

# Matches model entry header in either single-line Boost archive or multi-line format:
# `<len> <name> <float_scale_or_flag> [0 0] <lod_count> [0 0] <mesh_len> <mesh_path>`
_MODEL_START_RE = re.compile(
    r"(?:^|(?<=\s))(\d+)\s+(\S+)\s+(?:[-+]?\d+(?:\.\d+)?)\s+(?:0\s+0\s+)?(\d+)\s+(?:0\s+0\s+)?(\d+)\s+(?:unit_models|unit_sprites|models_unit)/.+?\.mesh(?=\s|$)",
    re.I,
)
_SKEL_RE = re.compile(r"(?:^|(?<=\s))(\d+)\s+((?:MTW2_|fs_)\S+)", re.I)


def _dedup_ordered(items: list[str]) -> list[str]:
    return list(dict.fromkeys(x for x in items if x))


def _extract_len_path(line: str) -> str | None:
    """Extract an M2TW asset path even when filenames contain spaces or slightly off length prefixes."""
    m = _PATH_PREFIX_RE.match(line)
    if not m:
        return None
    expected_len = int(m.group(1))
    start = m.start(2)
    if start + expected_len <= len(line):
        cand = line[start : start + expected_len].strip()
        if cand.lower().endswith((".mesh", ".texture", ".dds", ".tga", ".spr")):
            return cand
    em = _ASSET_EXT_RE.search(line, start)
    if em:
        return em.group(0).strip()
    return line[start:].split()[0].strip()


class _BoostCursor:
    """Sequential reader for Boost text serialization::archive 3."""

    def __init__(self, text: str, pos: int, end: int) -> None:
        self.s = text
        self.pos = pos
        self.end = end

    def skip_ws(self) -> None:
        while self.pos < self.end and self.s[self.pos].isspace():
            self.pos += 1

    def read_token(self) -> str:
        self.skip_ws()
        start = self.pos
        while self.pos < self.end and not self.s[self.pos].isspace():
            self.pos += 1
        if self.pos == start:
            raise ValueError("Unexpected EOF in modeldb block")
        return self.s[start : self.pos]

    def read_int(self) -> int:
        return int(self.read_token())

    def peek_two_zeros(self) -> bool:
        saved = self.pos
        try:
            t1 = self.read_token()
            t2 = self.read_token()
        except ValueError:
            self.pos = saved
            return False
        if t1 == "0" and t2 == "0":
            return True
        self.pos = saved
        return False

    def read_len_str(self) -> str:
        ln = self.read_int()
        if ln < 0:
            raise ValueError(f"Negative string length {ln}")
        if ln == 0:
            return ""
        if self.pos < self.end and self.s[self.pos] == " ":
            self.pos += 1
        else:
            self.skip_ws()
        if self.pos + ln > self.end:
            raise ValueError(f"String length {ln} exceeds block bounds")
        val = self.s[self.pos : self.pos + ln]
        self.pos += ln
        return val


def _parse_boost_block(
    text: str,
    name_end_pos: int,
    block_end: int,
) -> dict[str, Any] | None:
    """Parse a full Boost serialization::archive model block, preserving per-faction pairings."""
    c = _BoostCursor(text, name_end_pos, block_end)
    try:
        float(c.read_token())  # scale
        c.peek_two_zeros()
        lod_count = c.read_int()
        if lod_count <= 0 or lod_count > 16:
            return None
        c.peek_two_zeros()

        meshes: list[str] = []
        for _ in range(lod_count):
            mp = c.read_len_str().strip()
            c.read_token()  # lod distance
            if mp:
                meshes.append(mp)

        c.peek_two_zeros()
        tex_count = c.read_int()
        if tex_count < 0 or tex_count > 256:
            return None
        c.peek_two_zeros()

        faction_textures: list[dict[str, str]] = []
        textures: list[str] = []
        normals: list[str] = []
        sprites: list[str] = []

        for _ in range(tex_count):
            fac = c.read_len_str().strip()
            diff = c.read_len_str().strip()
            norm = c.read_len_str().strip()
            spr = c.read_len_str().strip()
            faction_textures.append(
                {
                    "faction": fac,
                    "diffuse_path": diff,
                    "normal_path": norm,
                    "sprite_path": spr,
                }
            )
            if diff:
                textures.append(diff)
            if norm:
                normals.append(norm)
            if spr:
                sprites.append(spr)

        c.peek_two_zeros()
        att_count = c.read_int()
        if att_count < 0 or att_count > 256:
            return None
        c.peek_two_zeros()

        faction_attachments: list[dict[str, str]] = []
        att_textures: list[str] = []
        for _ in range(att_count):
            fac = c.read_len_str().strip()
            adiff = c.read_len_str().strip()
            anorm = c.read_len_str().strip()
            c.read_int()  # attachment flag (usually 0)
            faction_attachments.append(
                {
                    "faction": fac,
                    "att_diffuse_path": adiff,
                    "att_normal_path": anorm,
                }
            )
            if adiff:
                att_textures.append(adiff)
                textures.append(adiff)
            if anorm:
                normals.append(anorm)

        skeletons: list[str] = []
        for sm in _SKEL_RE.finditer(text, c.pos, block_end):
            if len(sm.group(2)) == int(sm.group(1)):
                skeletons.append(sm.group(2))

        return {
            "meshes": _dedup_ordered(meshes),
            "textures": _dedup_ordered(textures),
            "att_textures": _dedup_ordered(att_textures),
            "normals": _dedup_ordered(normals),
            "sprites": _dedup_ordered(sprites),
            "skeletons": _dedup_ordered(skeletons),
            "faction_textures": faction_textures,
            "faction_attachments": faction_attachments,
        }
    except Exception:
        return None


def _parse_fallback_block(block_text: str) -> dict[str, Any]:
    """Fallback parser for simplified/modded multi-line blocks (e.g. serialize_modeldb_patch)."""
    meshes: list[str] = []
    textures: list[str] = []
    att_textures: list[str] = []
    normals: list[str] = []
    sprites: list[str] = []
    skeletons: list[str] = []

    for bl in block_text.splitlines()[1:]:
        rel = _extract_len_path(bl)
        if rel:
            low = rel.lower()
            if low.endswith(".mesh"):
                meshes.append(rel)
            elif low.endswith(".spr"):
                sprites.append(rel)
            elif low.endswith((".texture", ".dds", ".tga")):
                if "normal" in low or "_n." in low or "_nm" in low or "_norm" in low:
                    normals.append(rel)
                elif "attachmentset" in low or "_att." in low or "_att_" in low:
                    att_textures.append(rel)
                    textures.append(rel)
                else:
                    textures.append(rel)
        else:
            sm = re.match(r"^\s*(\d+)\s+((?:MTW2_|fs_)\S+)", bl, re.I)
            if sm and len(sm.group(2)) == int(sm.group(1)):
                skeletons.append(sm.group(2))

    if not meshes and not textures:
        for am in _ASSET_EXT_RE.finditer(block_text):
            rel = am.group(0).strip()
            low = rel.lower()
            if low.endswith(".mesh"):
                meshes.append(rel)
            elif low.endswith(".spr"):
                sprites.append(rel)
            elif low.endswith((".texture", ".dds", ".tga")):
                if "normal" in low or "_n." in low or "_nm" in low or "_norm" in low:
                    normals.append(rel)
                elif "attachmentset" in low or "_att." in low or "_att_" in low:
                    att_textures.append(rel)
                    textures.append(rel)
                else:
                    textures.append(rel)
        for sm in _SKEL_RE.finditer(block_text):
            if len(sm.group(2)) == int(sm.group(1)):
                skeletons.append(sm.group(2))

    return {
        "meshes": _dedup_ordered(meshes),
        "textures": _dedup_ordered(textures),
        "att_textures": _dedup_ordered(att_textures),
        "normals": _dedup_ordered(normals),
        "sprites": _dedup_ordered(sprites),
        "skeletons": _dedup_ordered(skeletons),
        "faction_textures": [],
        "faction_attachments": [],
    }


def parse_modeldb_text(text: str) -> dict[str, dict[str, Any]]:
    """Parse battle_models.modeldb into a dictionary keyed by model name (lowercase).

    Supports both single-line Boost serialization::archive 3 (vanilla) and multi-line blocks,
    preserving per-faction (faction, diffuse_path, normal_path) and attachment pairings.
    """
    models: dict[str, dict[str, Any]] = {}
    starts: list[tuple[int, int, str]] = []
    for m in _MODEL_START_RE.finditer(text):
        expected_len = int(m.group(1))
        name = m.group(2)
        if len(name) == expected_len and name.lower() != "serialization::archive":
            starts.append((m.start(1), m.start(2) + len(name), name))

    total_len = len(text)
    for idx, (block_start, name_end, name) in enumerate(starts):
        block_end = starts[idx + 1][0] if idx + 1 < len(starts) else total_len
        start_line = text[:block_start].count("\n") + 1
        end_line = text[:block_end].count("\n") + 1
        if block_end > 0 and text[block_end - 1] == "\n" and end_line > start_line:
            end_line -= 1

        parsed = _parse_boost_block(text, name_end, block_end)
        if parsed is None:
            parsed = _parse_fallback_block(text[block_start:block_end])

        models[name.lower()] = {
            "name": name,
            "start_line": start_line,
            "end_line": end_line,
            **parsed,
        }

    return models


def parse_modeldb_file(path: Path) -> dict[str, dict[str, Any]]:
    """Read and parse battle_models.modeldb."""
    return parse_modeldb_text(path.read_text(encoding="latin-1", errors="ignore"))
