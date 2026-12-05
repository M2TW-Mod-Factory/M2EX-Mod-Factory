"""Strict char-count safe parser and serializer for `battle_models.modeldb`."""

from __future__ import annotations

from typing import Any

from m2tw_core.contracts import ModelDBPatch

from .modeldb import parse_modeldb_file, parse_modeldb_text


def _len_line(val: str) -> str:
    return f"{len(val)} {val}"


def serialize_modeldb_patch(unit_name: str, entry: dict[str, Any]) -> ModelDBPatch:
    """Serialize a model entry dict into a char-count-safe `ModelDBPatch`."""
    meshes = list(entry.get("meshes") or [])
    textures = list(entry.get("textures") or [])
    att_textures = list(entry.get("att_textures") or [])
    skeletons = list(entry.get("skeletons") or [])

    lines = [_len_line(unit_name), f"1 {len(meshes) or 4}"]
    for mp in meshes:
        lines.append(f"{len(mp)} {mp} 121")
    lines.append(str(len(textures)))
    for tp in textures:
        lines.append(_len_line(tp))
    lines.append(str(len(att_textures)))
    for ap in att_textures:
        lines.append(_len_line(ap))
    lines.append(str(len(skeletons)))
    for sk in skeletons:
        lines.append(_len_line(sk))
    lines.append("0")
    return ModelDBPatch(unit_name=unit_name, raw_block="\n".join(lines) + "\n")


__all__ = ["parse_modeldb_file", "parse_modeldb_text", "serialize_modeldb_patch"]
