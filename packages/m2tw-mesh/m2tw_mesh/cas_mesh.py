"""Pure-Python binary parser & 3D geometry extractor for M2TW static `.cas` building/prop files.

Supports `.cas` versions `3.12`, `3.17`, `3.18`, and `3.20` (e.g. `models_strat/residences/*.cas`
and `models_building/*.CAS`). Extracts:
  - Header version & `Scene Root` node count
  - Ordered scene nodes (transform quaternion/translation, vertex/triangle counts, material index)
  - WebGL-ready geometry (`positions`, `normals`, `uvs`, `groups`, `bounds`)
  - Trailing material/texture references normalized from `textures\\*.tga` to `textures/*.tga.dds`
"""

from __future__ import annotations

import math
import re
import struct
from pathlib import Path
from typing import Any

_TEX_PATH_RE = re.compile(rb"(?:textures[/\\])?[A-Za-z0-9_.\-/\\]+\.(?:tga|dds)\x00", re.I)

_EMPTY_BOUNDS: dict[str, Any] = {
    "min": [0.0, 0.0, 0.0],
    "max": [0.0, 0.0, 0.0],
    "center": [0.0, 0.0, 0.0],
    "radius": 0.25,
}


def _invalid_result(reason: str, *, version: float | None = None) -> dict[str, Any]:
    return {
        "valid": False,
        "error": reason,
        "version": version,
        "node_count": 0,
        "vertex_count": 0,
        "tri_count": 0,
        "has_uvs": False,
        "positions": [],
        "normals": [],
        "uvs": [],
        "groups": {},
        "nodes": [],
        "materials": [],
        "texture_refs": [],
        "bounds": dict(_EMPTY_BOUNDS),
    }


def normalize_cas_texture_ref(raw_ref: str) -> str:
    """Normalize a `.cas` texture reference (`textures\\foo.tga` -> `textures/foo.tga.dds`)."""
    cleaned = raw_ref.replace("\x00", "").strip().replace("\\", "/")
    while "//" in cleaned:
        cleaned = cleaned.replace("//", "/")
    cleaned = cleaned.lstrip("/")
    if not cleaned:
        return ""
    if cleaned.lower().endswith(".tga"):
        return f"{cleaned}.dds"
    return cleaned


def _read_cas_header(raw: bytes) -> tuple[float, int, int]:
    """Decode `.cas` version, `Scene Root` node count, and byte offset of node 0."""
    if len(raw) < 64:
        raise ValueError("file_too_small")
    version_raw = struct.unpack_from("<f", raw, 0)[0]
    if not math.isfinite(version_raw) or version_raw < 2.5 or version_raw > 5.0:
        raise ValueError("invalid_cas_version")
    version = round(version_raw, 2)

    sr = raw.find(b"Scene Root\x00")
    if sr < 4:
        raise ValueError("missing_scene_root")

    header_tail = sr + 11 + (36 if version < 3.15 else 41)
    if header_tail + 8 > len(raw):
        raise ValueError("truncated_scene_root")

    _unk_root, node_count = struct.unpack_from("<II", raw, header_tail)
    if node_count <= 0 or node_count > 4096:
        raise ValueError(f"invalid_node_count:{node_count}")
    return version, node_count, header_tail + 8


def _parse_cas_node(raw: bytes, pos: int, version: float, *, is_last: bool) -> tuple[dict[str, Any], int]:
    """Parse a single `.cas` scene node and return `(node_dict, next_offset)`."""
    n = len(raw)
    if pos + 4 > n:
        raise ValueError("unexpected_eof_node_name_len")
    nlen = struct.unpack_from("<I", raw, pos)[0]
    if nlen == 0 or nlen > 256 or pos + 4 + nlen + 10 > n:
        raise ValueError(f"invalid_node_name_len:{nlen}")
    name = raw[pos + 4 : pos + 4 + nlen].rstrip(b"\x00").decode("ascii", errors="replace")
    pos += 4 + nlen

    if version < 3.10:
        pos += 5
    else:
        if pos + 9 > n:
            raise ValueError("unexpected_eof_node_str2")
        s2len = struct.unpack_from("<I", raw, pos + 5)[0]
        if s2len == 0 or s2len > 256 or pos + 9 + s2len + 38 > n:
            raise ValueError(f"invalid_node_str2_len:{s2len}")
        pos += 9 + s2len

    if pos + 38 > n:
        raise ValueError("unexpected_eof_node_header")
    qx, qy, qz, qw, tx, ty, tz = struct.unpack_from("<7f", raw, pos + 4)
    vcount, tcount, has_uv, has_vc = struct.unpack_from("<HHBB", raw, pos + 32)
    pos += 38

    pos_bytes = vcount * 12
    norm_bytes = vcount * 12
    idx_bytes = tcount * 6
    if pos + pos_bytes + norm_bytes + idx_bytes + 4 > n:
        raise ValueError(f"truncated_node_geometry:{name}")

    positions = list(struct.unpack_from(f"<{vcount * 3}f", raw, pos)) if vcount else []
    pos += pos_bytes
    normals = list(struct.unpack_from(f"<{vcount * 3}f", raw, pos)) if vcount else []
    pos += norm_bytes
    indices = list(struct.unpack_from(f"<{tcount * 3}H", raw, pos)) if tcount else []
    pos += idx_bytes

    material_index = struct.unpack_from("<i", raw, pos)[0]
    pos += 4

    uvs: list[float] = []
    if has_uv:
        uv_bytes = vcount * 8
        if pos + uv_bytes > n:
            raise ValueError(f"truncated_node_uvs:{name}")
        uvs = list(struct.unpack_from(f"<{vcount * 2}f", raw, pos)) if vcount else []
        pos += uv_bytes

    if has_vc:
        vc_bytes = vcount * 4
        if pos + vc_bytes > n:
            raise ValueError(f"truncated_node_vcolors:{name}")
        pos += vc_bytes

    if not is_last:
        if version < 3.15:
            if pos + 1 > n:
                raise ValueError(f"truncated_node_sep:{name}")
            pos += 1
        else:
            if pos + 4 > n:
                raise ValueError(f"truncated_node_extra:{name}")
            extra_cnt = struct.unpack_from("<I", raw, pos)[0]
            if extra_cnt > 256 or pos + 4 + extra_cnt * 4 > n:
                raise ValueError(f"invalid_node_extra_cnt:{extra_cnt}")
            pos += 4 + extra_cnt * 4

    node = {
        "name": name,
        "vertex_count": vcount,
        "tri_count": tcount,
        "has_uvs": bool(has_uv),
        "has_vertex_colors": bool(has_vc),
        "material_index": material_index,
        "transform": {
            "rotation": [round(qx, 5), round(qy, 5), round(qz, 5), round(qw, 5)],
            "translation": [round(tx, 5), round(ty, 5), round(tz, 5)],
        },
        "positions": positions,
        "normals": normals,
        "uvs": uvs,
        "indices": indices,
    }
    return node, pos


def extract_cas_texture_refs(raw: bytes, tail_offset: int = 0) -> tuple[list[dict[str, Any]], list[str]]:
    """Extract trailing material/texture references from `.cas` tail bytes."""
    tail = raw[max(0, tail_offset) :]
    materials: list[dict[str, Any]] = []
    texture_refs: list[str] = []
    seen: set[str] = set()

    for idx, match in enumerate(_TEX_PATH_RE.finditer(tail)):
        raw_tex = match.group(0).rstrip(b"\x00").decode("ascii", errors="ignore")
        dds_tex = normalize_cas_texture_ref(raw_tex)
        if not dds_tex:
            continue
        materials.append({
            "index": idx,
            "raw_texture": raw_tex,
            "dds_texture": dds_tex,
        })
        if dds_tex not in seen:
            seen.add(dds_tex)
            texture_refs.append(dds_tex)

    return materials, texture_refs


def _compute_bounds(positions: list[float]) -> dict[str, Any]:
    """Compute axis-aligned bounding box and bounding sphere from flat XYZ positions."""
    if not positions:
        return dict(_EMPTY_BOUNDS)

    min_x = min_y = min_z = math.inf
    max_x = max_y = max_z = -math.inf
    for i in range(0, len(positions), 3):
        x, y, z = positions[i], positions[i + 1], positions[i + 2]
        if x < min_x:
            min_x = x
        if y < min_y:
            min_y = y
        if z < min_z:
            min_z = z
        if x > max_x:
            max_x = x
        if y > max_y:
            max_y = y
        if z > max_z:
            max_z = z

    cx = (min_x + max_x) * 0.5
    cy = (min_y + max_y) * 0.5
    cz = (min_z + max_z) * 0.5
    radius = max(0.25, math.sqrt((max_x - cx) ** 2 + (max_y - cy) ** 2 + (max_z - cz) ** 2))
    return {
        "min": [round(min_x, 4), round(min_y, 4), round(min_z, 4)],
        "max": [round(max_x, 4), round(max_y, 4), round(max_z, 4)],
        "center": [round(cx, 4), round(cy, 4), round(cz, 4)],
        "radius": round(radius, 4),
    }


def parse_cas_static_bytes(
    raw: bytes,
    *,
    rel_path: str = "",
    include_symbol: bool = True,
) -> dict[str, Any]:
    """Parse a static M2TW `.cas` building/prop file into WebGL-ready geometry."""
    version: float | None = None
    try:
        version, node_count, pos = _read_cas_header(raw)
        parsed_nodes: list[dict[str, Any]] = []
        for ni in range(node_count):
            node, pos = _parse_cas_node(raw, pos, version, is_last=(ni == node_count - 1))
            parsed_nodes.append(node)
    except ValueError as exc:
        return _invalid_result(str(exc), version=version)

    materials, texture_refs = extract_cas_texture_refs(raw, pos)

    positions_out: list[float] = []
    normals_out: list[float] = []
    uvs_out: list[float] = []
    groups: dict[str, list[dict[str, Any]]] = {}
    node_summaries: list[dict[str, Any]] = []

    total_verts = 0
    total_tris = 0
    any_uvs = False

    for node in parsed_nodes:
        is_symbol = node["name"].lower() == "symbol" and not node["has_uvs"]
        node_summaries.append({
            "name": node["name"],
            "vertex_count": node["vertex_count"],
            "tri_count": node["tri_count"],
            "has_uvs": node["has_uvs"],
            "has_vertex_colors": node["has_vertex_colors"],
            "material_index": node["material_index"],
            "is_symbol": is_symbol,
            "transform": node["transform"],
        })
        if is_symbol and not include_symbol:
            continue

        vc = node["vertex_count"]
        tc = node["tri_count"]
        base_vert = total_verts

        positions_out.extend(round(v, 4) for v in node["positions"])
        normals_out.extend(round(v, 3) for v in node["normals"])
        if node["has_uvs"] and len(node["uvs"]) == vc * 2:
            any_uvs = True
            uvs_out.extend(round(v, 4) for v in node["uvs"])
        else:
            uvs_out.extend([0.0] * (vc * 2))

        global_indices = [idx + base_vert for idx in node["indices"]]
        groups.setdefault(node["name"], []).append({
            "name": node["name"],
            "tri_count": tc,
            "material_index": node["material_index"],
            "indices": global_indices,
        })

        total_verts += vc
        total_tris += tc

    return {
        "valid": total_verts > 0 and total_tris > 0,
        "version": version,
        "rel_path": rel_path,
        "node_count": node_count,
        "vertex_count": total_verts,
        "tri_count": total_tris,
        "has_uvs": any_uvs,
        "positions": positions_out,
        "normals": normals_out,
        "uvs": uvs_out,
        "groups": groups,
        "nodes": node_summaries,
        "materials": materials,
        "texture_refs": texture_refs,
        "bounds": _compute_bounds(positions_out),
    }


def parse_cas_skinned_bytes(raw: bytes, *, rel_path: str = "") -> dict[str, Any]:
    """Parse a skinned `.cas` character model (e.g. `models_strat/*.cas`) into bone-local geometry."""
    sr = raw.find(b"Scene Root\x00")
    if sr < 0:
        return _invalid_result("missing_scene_root")
    bones = list(re.finditer(rb"bone_[A-Za-z0-9_]+\x00", raw[sr:]))
    start = (sr + bones[-1].end()) if bones else (sr + 11)
    n = len(raw)

    all_pos: list[float] = []
    all_nrm: list[float] = []
    all_uv: list[float] = []
    all_bi: list[int] = []
    all_idx: list[int] = []
    mesh_names: list[str] = []
    last_tail = start
    cursor = start

    for m in re.finditer(rb"([A-Za-z0-9_ -]{2,48})\x00", raw[start:]):
        off = start + m.start()
        if off < cursor or off < 4 or struct.unpack_from("<I", raw, off - 4)[0] != len(m.group(0)):
            continue
        hdr = off + len(m.group(0)) + 33
        if hdr + 6 > n:
            continue
        vc, tc, huv, hvc = struct.unpack_from("<HHBB", raw, hdr)
        if not (10 <= vc < 30000 and 10 <= tc < 40000 and huv in (0, 1) and hvc in (0, 1)):
            continue
        b_off = hdr + 6
        pos_off = b_off + vc * 4
        nrm_off = pos_off + vc * 12
        idx_off = nrm_off + vc * 12
        mat_off = idx_off + tc * 6
        uv_off = mat_off + 4
        tail_off = uv_off + (vc * 8 if huv else 0) + (vc * 4 if hvc else 0)
        if tail_off > n:
            continue
        bone_indices = list(struct.unpack_from(f"<{vc}I", raw, b_off))
        if max(bone_indices, default=0) >= max(1, len(bones) + 8):
            continue
        indices = list(struct.unpack_from(f"<{tc * 3}H", raw, idx_off))
        if max(indices, default=0) >= vc:
            continue
        positions = list(struct.unpack_from(f"<{vc * 3}f", raw, pos_off))
        normals = list(struct.unpack_from(f"<{vc * 3}f", raw, nrm_off))
        uvs = list(struct.unpack_from(f"<{vc * 2}f", raw, uv_off)) if huv else [0.0] * (vc * 2)

        base_v = len(all_bi)
        all_bi.extend(bone_indices)
        all_pos.extend(positions)
        all_nrm.extend(normals)
        all_uv.extend(uvs)
        all_idx.extend(idx + base_v for idx in indices)
        mesh_names.append(m.group(1).decode("ascii", errors="ignore"))
        last_tail = tail_off
        cursor = tail_off
        break

    if not all_bi or not all_idx:
        return _invalid_result("no_skinned_mesh_node")

    texs = [
        tm.group(0).decode("ascii", errors="ignore").replace("\\", "/")
        for tm in re.finditer(rb"textures[\\/][^\x00]+\.(?:tga|dds)", raw[last_tail:], re.I)
    ]
    return {
        "valid": True,
        "rel_path": rel_path,
        "mesh_name": ",".join(mesh_names),
        "bone_count": len(bones),
        "vertex_count": len(all_bi),
        "tri_count": len(all_idx) // 3,
        "positions": all_pos,
        "normals": all_nrm,
        "uvs": all_uv,
        "bone_indices": all_bi,
        "indices": all_idx,
        "texture_refs": texs,
    }


def parse_cas_static_file(path: Path, *, include_symbol: bool = True) -> dict[str, Any]:
    """Read and parse a static `.cas` building/prop file from disk."""
    try:
        return parse_cas_static_bytes(path.read_bytes(), rel_path=str(path), include_symbol=include_symbol)
    except OSError:
        return _invalid_result("os_read_error")
