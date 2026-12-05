"""Parser for Medieval II: Total War settlement `.worldpkgdesc` and `.world` Boost binary archives."""

from __future__ import annotations

import math
import re
import struct
from pathlib import Path
from typing import Any

_BOOST_MAGIC = b"\x16\x00\x00\x00serialization::archive"
_KNOWN_GAME_OBJECT_KINDS = (
    "TechTreeSlot",
    "FlagBase",
    "ArrowSlot",
    "EngineDockingPoint",
    "OilSlot",
    "RoadMarker",
    "Plaza",
    "DeploymentOutline",
)
_REF_RE = re.compile(
    rb"([A-Za-z0-9_./\\ \-]{2,240}\.(?:cas|texture|anim|worldTerrain|worldPathfinding|worldVegetation|animInstances))",
    re.IGNORECASE,
)


def _normalize_path(val: str) -> str:
    return val.strip().replace("\\", "/")


def _read_lp_string(data: bytes, pos: int, *, max_len: int = 4096) -> tuple[str, int]:
    """Read a 4-byte little-endian length-prefixed ASCII string from ``data``."""
    if pos + 4 > len(data):
        raise ValueError("unexpected_eof_string_len")
    slen = struct.unpack_from("<I", data, pos)[0]
    pos += 4
    if slen > max_len or pos + slen > len(data):
        raise ValueError(f"invalid_string_len:{slen}")
    text = data[pos : pos + slen].decode("ascii", errors="replace")
    return text, pos + slen


def _matrix4x4_to_pos_rot(mat: tuple[float, ...]) -> tuple[list[float], list[float]] | None:
    """Convert a row-major 4x4 affine matrix (16 floats) to ``(position, rotation_xyz)``."""
    if len(mat) != 16 or not all(math.isfinite(v) for v in mat):
        return None
    # Validate bottom row of homogeneous affine matrix: [0, 0, 0, 1]
    if abs(mat[12]) > 1e-3 or abs(mat[13]) > 1e-3 or abs(mat[14]) > 1e-3 or abs(mat[15] - 1.0) > 1e-3:
        return None

    tx, ty, tz = mat[3], mat[7], mat[11]
    r00, _r01, _r02 = mat[0], mat[1], mat[2]
    r10, r11, r12 = mat[4], mat[5], mat[6]
    r20, r21, r22 = mat[8], mat[9], mat[10]

    sy = max(-1.0, min(1.0, -r20))
    if abs(r20) < 0.99999:
        rx = math.atan2(r21, r22)
        ry = math.asin(sy)
        rz = math.atan2(r10, r00)
    else:
        rx = math.atan2(-r12, r11)
        ry = math.copysign(math.pi / 2.0, sy)
        rz = 0.0

    return (
        [round(tx, 6), round(ty, 6), round(tz, 6)],
        [round(rx, 6), round(ry, 6), round(rz, 6)],
    )


def _invalid_worldpkgdesc(reason: str) -> dict[str, Any]:
    return {
        "valid": False,
        "error": reason,
        "archive_version": None,
        "name": "",
        "category": "",
        "world_path": "",
        "culture": "",
        "size": "",
        "type": "",
        "environment": "",
        "faction": "",
        "fortificationlevel": "",
        "variant": "",
        "props": {},
    }


def parse_worldpkgdesc_bytes(raw: bytes, *, rel_path: str = "") -> dict[str, Any]:
    """Parse an M2TW ``.worldpkgdesc`` Boost binary archive into structured metadata."""
    if not raw:
        return _invalid_worldpkgdesc("empty_input")
    if not raw.startswith(_BOOST_MAGIC):
        return _invalid_worldpkgdesc("not_boost_archive")
    if len(raw) < len(_BOOST_MAGIC) + 11:
        return _invalid_worldpkgdesc("truncated_header")

    try:
        pos = len(_BOOST_MAGIC)
        archive_version = raw[pos]
        pos += 1 + 4 + 6  # version + platform sizes (4B) + tracking header (6B)

        name, pos = _read_lp_string(raw, pos)
        category, pos = _read_lp_string(raw, pos)
        if pos + 2 > len(raw):
            raise ValueError("truncated_world_path_pad")
        pos += 2  # 2-byte archive padding before world_path
        world_path_raw, pos = _read_lp_string(raw, pos)
        world_path = _normalize_path(world_path_raw)
        if pos + 2 <= len(raw):
            pos += 2  # 2-byte archive padding before props map

        props: dict[str, str] = {}
        if pos + 6 <= len(raw):
            prop_count = struct.unpack_from("<I", raw, pos)[0]
            pos += 6  # uint32 count + 2-byte padding
            if prop_count > 256:
                raise ValueError(f"invalid_prop_count:{prop_count}")
            for _ in range(prop_count):
                k, pos = _read_lp_string(raw, pos)
                v, pos = _read_lp_string(raw, pos)
                props[k.lower()] = v
    except (ValueError, struct.error) as exc:
        return _invalid_worldpkgdesc(str(exc))

    type_val = props.get("type", "")
    size_val = props.get("size") or type_val
    return {
        "valid": True,
        "error": "",
        "archive_version": archive_version,
        "name": name,
        "category": category or props.get("category", ""),
        "world_path": world_path,
        "culture": props.get("culture", ""),
        "size": size_val,
        "type": type_val,
        "environment": props.get("environment", ""),
        "faction": props.get("faction", ""),
        "fortificationlevel": props.get("fortificationlevel", ""),
        "variant": props.get("variant", ""),
        "props": props,
        **({"rel_path": _normalize_path(rel_path)} if rel_path else {}),
    }


def parse_worldpkgdesc_file(path: str | Path) -> dict[str, Any]:
    """Read and parse a ``.worldpkgdesc`` file from disk."""
    p = Path(path)
    try:
        raw = p.read_bytes()
    except OSError as exc:
        return _invalid_worldpkgdesc(f"io_error:{exc}")
    return parse_worldpkgdesc_bytes(raw, rel_path=str(p))


def _invalid_world(reason: str) -> dict[str, Any]:
    return {
        "valid": False,
        "error": reason,
        "archive_version": None,
        "cas_refs": [],
        "texture_refs": [],
        "anim_refs": [],
        "companion_files": [],
        "game_objects": [],
        "building_slots": [],
        "transforms": [],
    }


def _try_parse_game_object_at(data: bytes, tag_pos: int, kind: str) -> tuple[dict[str, Any], int] | None:
    """Attempt to parse a ``<len><kind><map_count><kv_pairs>[<matrix4x4>]`` record."""
    p = tag_pos + 4 + len(kind)
    if p + 4 > len(data):
        return None
    cnt = struct.unpack_from("<I", data, p)[0]
    if cnt == 0 or cnt > 32:
        return None
    p += 4
    props: dict[str, str] = {}
    for _ in range(cnt):
        try:
            k, p = _read_lp_string(data, p, max_len=128)
            v, p = _read_lp_string(data, p, max_len=512)
        except ValueError:
            return None
        props[k] = v

    # Ensure this is a real GameObject record rather than an accidental string match.
    if "GameObject" not in props and "GameObjectName" not in props:
        return None

    position = [0.0, 0.0, 0.0]
    rotation = [0.0, 0.0, 0.0]
    has_transform = False
    if p + 64 <= len(data):
        mat = struct.unpack_from("<16f", data, p)
        parsed = _matrix4x4_to_pos_rot(mat)
        if parsed is not None:
            position, rotation = parsed
            has_transform = True
            p += 64

    return {
        "kind": kind,
        "props": props,
        "position": position,
        "rotation": rotation,
        "has_transform": has_transform,
    }, p


def _extract_cas_transforms(data: bytes) -> tuple[list[str], list[dict[str, Any]]]:
    """Extract `.cas` references and any adjacent 4x4 or 3-float transforms."""
    cas_refs: list[str] = []
    seen_cas: set[str] = set()
    cas_transforms: list[dict[str, Any]] = []

    for m in _REF_RE.finditer(data):
        ref_bytes = m.group(1)
        if not ref_bytes.lower().endswith(b".cas"):
            continue
        ref = _normalize_path(ref_bytes.decode("ascii", errors="replace"))
        if ref.lower() not in seen_cas:
            seen_cas.add(ref.lower())
            cas_refs.append(ref)

        # Check if this `.cas` string is length-prefixed and followed by a 4x4 matrix or position.
        start = m.start(1)
        end = m.end(1)
        if start >= 4 and struct.unpack_from("<I", data, start - 4)[0] == len(ref_bytes):
            pos = [0.0, 0.0, 0.0]
            rot = [0.0, 0.0, 0.0]
            has_xform = False
            if end + 64 <= len(data):
                mat = struct.unpack_from("<16f", data, end)
                parsed = _matrix4x4_to_pos_rot(mat)
                if parsed is not None:
                    pos, rot = parsed
                    has_xform = True
            if not has_xform and end + 24 <= len(data):
                vals = struct.unpack_from("<6f", data, end)
                if all(math.isfinite(v) and abs(v) < 1e5 for v in vals):
                    pos = [round(vals[0], 6), round(vals[1], 6), round(vals[2], 6)]
                    rot = [round(vals[3], 6), round(vals[4], 6), round(vals[5], 6)]
                    has_xform = True
            cas_transforms.append({
                "ref": ref,
                "kind": "cas_prop",
                "category": "",
                "size": "",
                "position": pos,
                "rotation": rot,
                "has_transform": has_xform,
            })

    return cas_refs, cas_transforms


def parse_world_bytes(
    raw: bytes,
    *,
    rel_path: str = "",
    include_all_game_objects: bool = True,
) -> dict[str, Any]:
    """Parse an M2TW ``.world`` Boost binary archive for GameObjects, transforms, and asset refs."""
    if not raw:
        return _invalid_world("empty_input")
    if not raw.startswith(_BOOST_MAGIC):
        return _invalid_world("not_boost_archive")
    if len(raw) < len(_BOOST_MAGIC) + 1:
        return _invalid_world("truncated_header")

    archive_version = raw[len(_BOOST_MAGIC)]

    texture_refs: list[str] = []
    anim_refs: list[str] = []
    companion_files: list[str] = []
    seen_tex: set[str] = set()
    seen_anim: set[str] = set()
    seen_comp: set[str] = set()

    for m in _REF_RE.finditer(raw):
        ref = _normalize_path(m.group(1).decode("ascii", errors="replace"))
        low = ref.lower()
        if low.endswith(".texture"):
            if low not in seen_tex:
                seen_tex.add(low)
                texture_refs.append(ref)
        elif low.endswith(".anim"):
            if low not in seen_anim:
                seen_anim.add(low)
                anim_refs.append(ref)
        elif not low.endswith(".cas"):
            if low not in seen_comp:
                seen_comp.add(low)
                companion_files.append(ref)

    cas_refs, cas_transforms = _extract_cas_transforms(raw)

    game_objects: list[dict[str, Any]] = []
    building_slots: list[dict[str, Any]] = []
    transforms: list[dict[str, Any]] = list(cas_transforms)
    seen_offsets: set[int] = set()

    kinds_to_scan = _KNOWN_GAME_OBJECT_KINDS if include_all_game_objects else ("TechTreeSlot",)
    for kind in kinds_to_scan:
        pat = struct.pack("<I", len(kind)) + kind.encode("ascii")
        search_pos = 0
        while True:
            idx = raw.find(pat, search_pos)
            if idx == -1:
                break
            if idx not in seen_offsets:
                parsed = _try_parse_game_object_at(raw, idx, kind)
                if parsed is not None:
                    obj, next_pos = parsed
                    seen_offsets.add(idx)
                    game_objects.append(obj)
                    props = obj["props"]
                    for k_name in ("cas", "cas_path", "model", "mesh"):
                        val = props.get(k_name, "")
                        if val.lower().endswith(".cas"):
                            norm_val = _normalize_path(val)
                            if norm_val.lower() not in {c.lower() for c in cas_refs}:
                                cas_refs.append(norm_val)
                    if kind == "TechTreeSlot":
                        slot = {
                            "category": props.get("Category", ""),
                            "size": props.get("Size", ""),
                            "position": obj["position"],
                            "rotation": obj["rotation"],
                            "props": props,
                        }
                        building_slots.append(slot)
                    if obj["has_transform"]:
                        transforms.append({
                            "ref": props.get("Category", kind),
                            "kind": kind,
                            "category": props.get("Category", ""),
                            "size": props.get("Size", ""),
                            "position": obj["position"],
                            "rotation": obj["rotation"],
                            "has_transform": True,
                        })
                    search_pos = next_pos
                    continue
            search_pos = idx + len(pat)

    return {
        "valid": True,
        "error": "",
        "archive_version": archive_version,
        "cas_refs": cas_refs,
        "texture_refs": texture_refs,
        "anim_refs": anim_refs,
        "companion_files": companion_files,
        "game_objects": game_objects,
        "building_slots": building_slots,
        "transforms": transforms,
        **({"rel_path": _normalize_path(rel_path)} if rel_path else {}),
    }


def parse_world_file(path: str | Path, *, include_all_game_objects: bool = True) -> dict[str, Any]:
    """Read and parse a ``.world`` file from disk."""
    p = Path(path)
    try:
        raw = p.read_bytes()
    except OSError as exc:
        return _invalid_world(f"io_error:{exc}")
    return parse_world_bytes(
        raw,
        rel_path=str(p),
        include_all_game_objects=include_all_game_objects,
    )
