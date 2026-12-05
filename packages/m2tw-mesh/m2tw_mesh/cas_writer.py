"""Pure-Python static `.cas` v3.20 binary writer and OBJ-to-CAS + NavMesh proxy splitter."""

from __future__ import annotations

import math
import struct
from typing import Any

_CAS_VERSION_320 = 3.20
_HEADER_PAD_END = 0x1D0
_MAX_U16_VERTS = 65535


def _compute_vertex_normals(positions: list[float], indices: list[int]) -> list[float]:
    """Compute area-weighted smooth vertex normals from flat XYZ positions and triangle indices."""
    vcount = len(positions) // 3
    accum = [[0.0, 0.0, 0.0] for _ in range(vcount)]
    for t in range(0, len(indices) - 2, 3):
        i0, i1, i2 = indices[t], indices[t + 1], indices[t + 2]
        if max(i0, i1, i2) >= vcount or min(i0, i1, i2) < 0:
            continue
        x0, y0, z0 = positions[i0 * 3], positions[i0 * 3 + 1], positions[i0 * 3 + 2]
        x1, y1, z1 = positions[i1 * 3], positions[i1 * 3 + 1], positions[i1 * 3 + 2]
        x2, y2, z2 = positions[i2 * 3], positions[i2 * 3 + 1], positions[i2 * 3 + 2]
        ux, uy, uz = x1 - x0, y1 - y0, z1 - z0
        vx, vy, vz = x2 - x0, y2 - y0, z2 - z0
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        for idx in (i0, i1, i2):
            accum[idx][0] += nx
            accum[idx][1] += ny
            accum[idx][2] += nz

    out: list[float] = []
    for nx, ny, nz in accum:
        mag = math.sqrt(nx * nx + ny * ny + nz * nz)
        if mag > 1e-8:
            inv = 1.0 / mag
            out.extend((nx * inv, ny * inv, nz * inv))
        else:
            out.extend((0.0, 1.0, 0.0))
    return out


def _pack_cas_node(node: dict[str, Any], idx: int, *, is_last: bool) -> bytes:
    """Serialize a single static `.cas` v3.20 scene node into binary bytes."""
    name = str(node.get("name") or f"node_{idx}")
    positions = [float(v) for v in (node.get("positions") or [])]
    indices = [int(i) for i in (node.get("indices") or [])]
    if len(positions) % 3 != 0:
        raise ValueError(f"Node '{name}' positions length must be divisible by 3")
    if len(indices) % 3 != 0:
        raise ValueError(f"Node '{name}' indices length must be divisible by 3")

    vcount = len(positions) // 3
    tcount = len(indices) // 3
    if vcount > _MAX_U16_VERTS:
        raise ValueError(f"Node '{name}' vertex count {vcount} exceeds uint16 limit ({_MAX_U16_VERTS})")
    if any(i < 0 or i >= vcount for i in indices):
        raise ValueError(f"Node '{name}' has out-of-range triangle index")

    raw_norms = node.get("normals") or []
    if len(raw_norms) == vcount * 3:
        normals = [float(v) for v in raw_norms]
    else:
        normals = _compute_vertex_normals(positions, indices)

    raw_uvs = node.get("uvs")
    has_uv = 1 if (raw_uvs is not None and len(raw_uvs) == vcount * 2 and node.get("has_uvs", True)) else 0
    uvs = [float(v) for v in raw_uvs] if has_uv else []

    transform = node.get("transform") or {}
    rot = list(transform.get("rotation") or [0.0, 0.0, 0.0, 1.0])
    trans = list(transform.get("translation") or [0.0, 0.0, 0.0])
    if len(rot) != 4:
        rot = [0.0, 0.0, 0.0, 1.0]
    if len(trans) != 3:
        trans = [0.0, 0.0, 0.0]

    mat_index = int(node.get("material_index", 0))

    buf = bytearray()
    name_b = name.encode("ascii", errors="replace").rstrip(b"\x00") + b"\x00"
    buf.extend(struct.pack("<I", len(name_b)))
    buf.extend(name_b)
    buf.extend(b"\x00" * 5)
    s2_b = b"mesh\x00"
    buf.extend(struct.pack("<I", len(s2_b)))
    buf.extend(s2_b)
    buf.extend(b"\x00" * 4)
    buf.extend(struct.pack("<7f", *(float(v) for v in rot), *(float(v) for v in trans)))
    buf.extend(struct.pack("<HHBB", vcount, tcount, has_uv, 0))
    if positions:
        buf.extend(struct.pack(f"<{len(positions)}f", *positions))
    if normals:
        buf.extend(struct.pack(f"<{len(normals)}f", *normals))
    if indices:
        buf.extend(struct.pack(f"<{len(indices)}H", *indices))
    buf.extend(struct.pack("<i", mat_index))
    if has_uv and uvs:
        buf.extend(struct.pack(f"<{len(uvs)}f", *uvs))
    if not is_last:
        buf.extend(struct.pack("<II", 1, 1))
    return bytes(buf)


def write_cas_static_bytes(
    nodes: list[dict[str, Any]],
    textures: list[str] | None = None,
) -> bytes:
    """Serialize scene nodes and texture refs into M2TW static `.cas` v3.20 bytes."""
    if not nodes or len(nodes) > 4096:
        raise ValueError(f"Expected 1..4096 nodes, got {len(nodes)}")

    buf = bytearray()
    buf.extend(struct.pack("<f", _CAS_VERSION_320))
    buf.extend(b"\x00" * (_HEADER_PAD_END - len(buf)))
    sr = b"Scene Root\x00"
    buf.extend(struct.pack("<I", len(sr)))
    buf.extend(sr)
    buf.extend(b"\x00" * 41)
    buf.extend(struct.pack("<II", 1, len(nodes)))

    for idx, node in enumerate(nodes):
        buf.extend(_pack_cas_node(node, idx, is_last=(idx == len(nodes) - 1)))

    tex_list = [str(t).replace("\x00", "").strip() for t in (textures or []) if str(t).strip()]
    buf.extend(struct.pack("<II", 5, len(tex_list)))
    for tex in tex_list:
        buf.extend(b"\x01\x01\x00\x00\x00\x00")
        buf.extend(tex.encode("ascii", errors="replace") + b"\x00")
        buf.extend(b"\x00" * 56)

    return bytes(buf)


def _resolve_obj_index(raw_idx: int, count: int) -> int:
    return count + raw_idx if raw_idx < 0 else raw_idx - 1


def _parse_obj_text(obj_text: str) -> dict[str, Any]:
    """Parse Wavefront `.obj` text into an indexed triangle mesh with UVs and normals."""
    raw_pos: list[tuple[float, float, float]] = []
    raw_uv: list[tuple[float, float]] = []
    raw_norm: list[tuple[float, float, float]] = []

    positions: list[float] = []
    normals: list[float] = []
    uvs: list[float] = []
    indices: list[int] = []
    vert_cache: dict[tuple[int, int, int], int] = {}
    node_name = "building_mesh"
    materials: list[str] = []
    has_missing_normals = False

    for raw_line in obj_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        tag = parts[0]
        if tag == "v" and len(parts) >= 4:
            raw_pos.append((float(parts[1]), float(parts[2]), float(parts[3])))
        elif tag == "vt" and len(parts) >= 3:
            raw_uv.append((float(parts[1]), float(parts[2])))
        elif tag == "vn" and len(parts) >= 4:
            raw_norm.append((float(parts[1]), float(parts[2]), float(parts[3])))
        elif tag in ("o", "g") and len(parts) >= 2 and node_name == "building_mesh":
            node_name = parts[1]
        elif tag == "usemtl" and len(parts) >= 2:
            mat = parts[1]
            if mat not in materials:
                materials.append(mat)
        elif tag == "f" and len(parts) >= 4:
            face_verts: list[int] = []
            for tok in parts[1:]:
                segs = tok.split("/")
                vi = _resolve_obj_index(int(segs[0]), len(raw_pos))
                ti = _resolve_obj_index(int(segs[1]), len(raw_uv)) if len(segs) > 1 and segs[1] else -1
                ni = _resolve_obj_index(int(segs[2]), len(raw_norm)) if len(segs) > 2 and segs[2] else -1
                key = (vi, ti, ni)
                idx = vert_cache.get(key)
                if idx is None:
                    idx = len(positions) // 3
                    vert_cache[key] = idx
                    px, py, pz = raw_pos[vi]
                    positions.extend((px, py, pz))
                    if 0 <= ti < len(raw_uv):
                        uvs.extend(raw_uv[ti])
                    else:
                        uvs.extend((0.0, 0.0))
                    if 0 <= ni < len(raw_norm):
                        normals.extend(raw_norm[ni])
                    else:
                        has_missing_normals = True
                        normals.extend((0.0, 1.0, 0.0))
                face_verts.append(idx)
            for k in range(1, len(face_verts) - 1):
                indices.extend((face_verts[0], face_verts[k], face_verts[k + 1]))

    if has_missing_normals and positions and indices:
        normals = _compute_vertex_normals(positions, indices)

    return {
        "name": node_name,
        "positions": positions,
        "normals": normals,
        "uvs": uvs if raw_uv else None,
        "indices": indices,
        "materials": materials,
    }


def _cluster_mesh_grid(
    positions: list[float],
    normals: list[float],
    uvs: list[float] | None,
    indices: list[int],
    resolution: int,
    *,
    preserve_uvs: bool,
) -> tuple[list[float], list[float], list[float] | None, list[int]]:
    """Cluster vertices on a uniform 3D spatial grid (optionally preserving UV islands)."""
    vcount = len(positions) // 3
    if vcount == 0 or not indices:
        return [], [], ([] if uvs is not None else None), []

    xs = positions[0::3]
    ys = positions[1::3]
    zs = positions[2::3]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    min_z, max_z = min(zs), max(zs)
    sx = max(max_x - min_x, 1e-5)
    sy = max(max_y - min_y, 1e-5)
    sz = max(max_z - min_z, 1e-5)

    clusters: dict[tuple[int, ...], int] = {}
    vert_to_cluster = [0] * vcount
    sums: list[list[float]] = []

    use_uvs = preserve_uvs and uvs is not None and len(uvs) == vcount * 2
    for vi in range(vcount):
        px, py, pz = positions[vi * 3], positions[vi * 3 + 1], positions[vi * 3 + 2]
        nx, ny, nz = normals[vi * 3], normals[vi * 3 + 1], normals[vi * 3 + 2]
        ix = min(resolution - 1, int(((px - min_x) / sx) * resolution))
        iy = min(resolution - 1, int(((py - min_y) / sy) * resolution))
        iz = min(resolution - 1, int(((pz - min_z) / sz) * resolution))
        if use_uvs and uvs is not None:
            u, v = uvs[vi * 2], uvs[vi * 2 + 1]
            uv_scale = max(2.0, min(8.0, resolution * 0.25))
            key: tuple[int, ...] = (ix, iy, iz, round(u * uv_scale), round(v * uv_scale))
        else:
            u, v = (uvs[vi * 2], uvs[vi * 2 + 1]) if (uvs is not None and len(uvs) == vcount * 2) else (0.0, 0.0)
            key = (ix, iy, iz)

        cid = clusters.get(key)
        if cid is None:
            cid = len(sums)
            clusters[key] = cid
            sums.append([px, py, pz, nx, ny, nz, u, v, 1.0])
        else:
            acc = sums[cid]
            acc[0] += px
            acc[1] += py
            acc[2] += pz
            acc[3] += nx
            acc[4] += ny
            acc[5] += nz
            acc[6] += u
            acc[7] += v
            acc[8] += 1.0
        vert_to_cluster[vi] = cid

    out_pos: list[float] = []
    out_norm: list[float] = []
    out_uv: list[float] = []
    for acc in sums:
        inv_c = 1.0 / acc[8]
        out_pos.extend((acc[0] * inv_c, acc[1] * inv_c, acc[2] * inv_c))
        nx, ny, nz = acc[3] * inv_c, acc[4] * inv_c, acc[5] * inv_c
        mag = math.sqrt(nx * nx + ny * ny + nz * nz)
        if mag > 1e-8:
            out_norm.extend((nx / mag, ny / mag, nz / mag))
        else:
            out_norm.extend((0.0, 1.0, 0.0))
        if uvs is not None:
            out_uv.extend((acc[6] * inv_c, acc[7] * inv_c))

    out_idx: list[int] = []
    for t in range(0, len(indices) - 2, 3):
        c0 = vert_to_cluster[indices[t]]
        c1 = vert_to_cluster[indices[t + 1]]
        c2 = vert_to_cluster[indices[t + 2]]
        if c0 == c1 or c1 == c2 or c2 == c0:
            continue
        out_idx.extend((c0, c1, c2))

    return out_pos, out_norm, (out_uv if uvs is not None else None), out_idx


def _binary_search_grid_decimate(
    positions: list[float],
    normals: list[float],
    uvs: list[float] | None,
    indices: list[int],
    *,
    max_tris: int,
    preserve_uvs: bool,
) -> tuple[list[float], list[float], list[float] | None, list[int]] | None:
    best: tuple[list[float], list[float], list[float] | None, list[int]] | None = None
    lo, hi = 2, 96
    while lo <= hi:
        mid = (lo + hi) // 2
        cand = _cluster_mesh_grid(positions, normals, uvs, indices, mid, preserve_uvs=preserve_uvs)
        cand_tris = len(cand[3]) // 3
        if cand_tris <= max_tris:
            best = cand
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def _decimate_to_budget(
    positions: list[float],
    normals: list[float],
    uvs: list[float] | None,
    indices: list[int],
    *,
    max_tris: int,
    preserve_uvs: bool,
) -> tuple[list[float], list[float], list[float] | None, list[int], bool]:
    """Simplify mesh via binary-searched spatial grid clustering until `tri_count <= max_tris`."""
    tri_count = len(indices) // 3
    if tri_count <= max_tris or max_tris <= 0:
        return positions, normals, uvs, indices, False

    best = _binary_search_grid_decimate(
        positions, normals, uvs, indices, max_tris=max_tris, preserve_uvs=preserve_uvs,
    )
    if best is None and preserve_uvs:
        best = _binary_search_grid_decimate(
            positions, normals, uvs, indices, max_tris=max_tris, preserve_uvs=False,
        )
    if best is None:
        best = _cluster_mesh_grid(positions, normals, uvs, indices, 2, preserve_uvs=False)

    out_pos, out_norm, out_uv, out_idx = best
    if len(out_idx) // 3 > max_tris:
        out_idx = out_idx[: max_tris * 3]
    if not out_idx and indices:
        return positions, normals, uvs, indices[: min(len(indices), max_tris * 3)], True
    return out_pos, out_norm, out_uv, out_idx, True


def convert_obj_to_cas_and_proxy(obj_text: str, max_tris: int = 3000) -> dict[str, Any]:
    """Parse `.obj` text and emit separate visual `.cas` (UVs intact) and collision/navmesh proxy `.cas`."""
    parsed = _parse_obj_text(obj_text)
    orig_pos = parsed["positions"]
    orig_norm = parsed["normals"]
    orig_uv = parsed["uvs"]
    orig_idx = parsed["indices"]
    if not orig_pos or not orig_idx:
        raise ValueError("OBJ contains no valid triangle geometry")

    vis_pos, vis_norm, vis_uv, vis_idx, decimated = _decimate_to_budget(
        orig_pos, orig_norm, orig_uv, orig_idx, max_tris=max_tris, preserve_uvs=True,
    )
    proxy_budget = max(12, min(max_tris // 4, 500))
    px_pos, px_norm, _, px_idx, _ = _decimate_to_budget(
        orig_pos, orig_norm, None, orig_idx, max_tris=proxy_budget, preserve_uvs=False,
    )

    textures = [f"textures\\{m}.tga" for m in parsed["materials"]] or ["textures\\building_default.tga"]
    visual_node = {
        "name": parsed["name"],
        "positions": vis_pos,
        "normals": vis_norm,
        "uvs": vis_uv,
        "indices": vis_idx,
        "material_index": 0,
    }
    proxy_node = {
        "name": "collision_proxy",
        "positions": px_pos,
        "normals": _compute_vertex_normals(px_pos, px_idx),
        "uvs": None,
        "indices": px_idx,
        "material_index": -1,
    }

    cas_bytes = write_cas_static_bytes([visual_node], textures)
    proxy_cas_bytes = write_cas_static_bytes([proxy_node], [])
    return {
        "valid": True,
        "cas_bytes": cas_bytes,
        "proxy_cas_bytes": proxy_cas_bytes,
        "visual": {
            "node_name": parsed["name"],
            "original_vertex_count": len(orig_pos) // 3,
            "original_tri_count": len(orig_idx) // 3,
            "vertex_count": len(vis_pos) // 3,
            "tri_count": len(vis_idx) // 3,
            "has_uvs": vis_uv is not None,
            "decimated": decimated,
        },
        "proxy": {
            "node_name": "collision_proxy",
            "vertex_count": len(px_pos) // 3,
            "tri_count": len(px_idx) // 3,
            "has_uvs": False,
        },
        "textures": textures,
    }
