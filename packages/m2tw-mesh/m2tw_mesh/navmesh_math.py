"""Mathematical 3D NavMesh & collision analyzer for M2TW static `.cas` meshes.

Pure-Python, zero external heavy dependencies. Classifies triangle geometry into
walkable surfaces, vertical collision walls, ceilings/overhangs, and steep slopes,
checks vertical headroom clearance, and builds a connected navigable triangle
adjacency graph.
"""

from __future__ import annotations

import math
from collections import deque
from typing import Any

_EPS = 1e-6


def _normalize_positions(positions: list[float] | list[tuple[float, float, float]]) -> list[tuple[float, float, float]]:
    if not positions:
        return []
    first = positions[0]
    if isinstance(first, (tuple, list)):
        return [(float(p[0]), float(p[1]), float(p[2])) for p in positions]  # type: ignore[index]
    flat = positions  # type: ignore[assignment]
    count = len(flat) // 3
    return [(float(flat[i * 3]), float(flat[i * 3 + 1]), float(flat[i * 3 + 2])) for i in range(count)]


def _normalize_indices(indices: list[int] | list[tuple[int, int, int]] | None, vertex_count: int) -> list[tuple[int, int, int]]:
    if indices is None:
        return [(i, i + 1, i + 2) for i in range(0, vertex_count - 2, 3)]
    if not indices:
        return []
    first = indices[0]
    if isinstance(first, (tuple, list)):
        return [(int(t[0]), int(t[1]), int(t[2])) for t in indices]  # type: ignore[index]
    flat = indices  # type: ignore[assignment]
    count = len(flat) // 3
    return [(int(flat[i * 3]), int(flat[i * 3 + 1]), int(flat[i * 3 + 2])) for i in range(count)]


def _sub(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _dot(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _length(v: tuple[float, float, float]) -> float:
    return math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])


def _normalize_vec(v: tuple[float, float, float]) -> tuple[float, float, float] | None:
    mag = _length(v)
    if mag <= _EPS:
        return None
    inv = 1.0 / mag
    return (v[0] * inv, v[1] * inv, v[2] * inv)


def _triangle_normal_and_area(
    p0: tuple[float, float, float],
    p1: tuple[float, float, float],
    p2: tuple[float, float, float],
    vnorms: list[tuple[float, float, float]],
    i0: int,
    i1: int,
    i2: int,
) -> tuple[tuple[float, float, float] | None, float]:
    """Compute geometric triangle unit normal (disambiguating winding via vertex normals) and area."""
    cross_vec = _cross(_sub(p1, p0), _sub(p2, p0))
    area = 0.5 * _length(cross_vec)
    geo_norm = _normalize_vec(cross_vec)
    if area <= _EPS or geo_norm is None:
        return None, 0.0

    if vnorms and max(i0, i1, i2) < len(vnorms):
        n0, n1, n2 = vnorms[i0], vnorms[i1], vnorms[i2]
        avg = (n0[0] + n1[0] + n2[0], n0[1] + n1[1] + n2[1], n0[2] + n1[2] + n2[2])
        unit_avg = _normalize_vec(avg)
        if unit_avg is not None and _dot(geo_norm, unit_avg) < -0.5:
            geo_norm = (-geo_norm[0], -geo_norm[1], -geo_norm[2])

    return geo_norm, area


def _ray_up_intersects_triangle(
    ox: float,
    oy: float,
    oz: float,
    p0: tuple[float, float, float],
    p1: tuple[float, float, float],
    p2: tuple[float, float, float],
) -> float | None:
    """Möller–Trumbore ray-triangle intersection for ray O + t*(0, 1, 0), t > 0."""
    e1x, e1y, e1z = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
    e2x, e2y, e2z = p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2]

    # D = (0, 1, 0) => P = D x E2 = (e2z, 0, -e2x)
    px, pz = e2z, -e2x
    det = e1x * px + e1z * pz
    if abs(det) <= _EPS:
        return None

    inv_det = 1.0 / det
    tx, ty, tz = ox - p0[0], oy - p0[1], oz - p0[2]
    u = (tx * px + tz * pz) * inv_det
    if u < -_EPS or u > 1.0 + _EPS:
        return None

    # Q = T x E1
    qx = ty * e1z - tz * e1y
    qy = tz * e1x - tx * e1z
    qz = tx * e1y - ty * e1x

    # v = (D . Q) * inv_det = qy * inv_det
    v = qy * inv_det
    if v < -_EPS or u + v > 1.0 + _EPS:
        return None

    t = (e2x * qx + e2y * qy + e2z * qz) * inv_det
    if t > 1e-4:
        return t
    return None


def _quantized_edge_keys(
    p0: tuple[float, float, float],
    p1: tuple[float, float, float],
    p2: tuple[float, float, float],
) -> tuple[tuple[tuple[float, float, float], tuple[float, float, float]], ...]:
    q0 = (round(p0[0], 4), round(p0[1], 4), round(p0[2], 4))
    q1 = (round(p1[0], 4), round(p1[1], 4), round(p1[2], 4))
    q2 = (round(p2[0], 4), round(p2[1], 4), round(p2[2], 4))
    return (
        (q0, q1) if q0 <= q1 else (q1, q0),
        (q1, q2) if q1 <= q2 else (q2, q1),
        (q2, q0) if q2 <= q0 else (q0, q2),
    )


def _connected_components(nodes: list[int], adjacency: dict[int, list[int]]) -> list[list[int]]:
    visited: set[int] = set()
    components: list[list[int]] = []
    for start in nodes:
        if start in visited:
            continue
        comp: list[int] = []
        queue = deque([start])
        visited.add(start)
        while queue:
            cur = queue.popleft()
            comp.append(cur)
            for nxt in adjacency.get(cur, ()):
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
        comp.sort()
        components.append(comp)
    components.sort(key=lambda c: (-len(c), c[0]))
    return components


def analyze_navmesh(
    positions: list[float] | list[tuple[float, float, float]],
    normals: list[float] | list[tuple[float, float, float]] | None = None,
    indices: list[int] | list[tuple[int, int, int]] | None = None,
    *,
    max_slope_deg: float = 45.0,
    min_clearance_m: float = 1.8,
    wall_ny_threshold: float = 0.25,
) -> dict[str, Any]:
    """Analyze 3D triangle mesh geometry for walkability, walls, headroom, and connectivity."""
    verts = _normalize_positions(positions)
    vnorms = _normalize_positions(normals) if normals else []
    tris = _normalize_indices(indices, len(verts))

    cos_max_slope = math.cos(math.radians(max_slope_deg))
    tri_records: list[dict[str, Any]] = []

    walkable_indices: list[int] = []
    wall_indices: list[int] = []
    ceiling_indices: list[int] = []
    steep_slope_indices: list[int] = []
    degenerate_count = 0
    walkable_area = 0.0

    for t_idx, (i0, i1, i2) in enumerate(tris):
        if min(i0, i1, i2) < 0 or max(i0, i1, i2) >= len(verts):
            degenerate_count += 1
            continue
        p0, p1, p2 = verts[i0], verts[i1], verts[i2]
        normal, area = _triangle_normal_and_area(p0, p1, p2, vnorms, i0, i1, i2)
        if normal is None:
            degenerate_count += 1
            continue

        ny = normal[1]
        if ny >= cos_max_slope:
            kind = "walkable"
            walkable_indices.append(t_idx)
            walkable_area += area
        elif abs(ny) < wall_ny_threshold:
            kind = "wall"
            wall_indices.append(t_idx)
        elif ny <= -wall_ny_threshold:
            kind = "ceiling"
            ceiling_indices.append(t_idx)
        else:
            kind = "steep_slope"
            steep_slope_indices.append(t_idx)

        cx = (p0[0] + p1[0] + p2[0]) / 3.0
        cy = (p0[1] + p1[1] + p2[1]) / 3.0
        cz = (p0[2] + p1[2] + p2[2]) / 3.0
        tri_records.append({
            "index": t_idx,
            "p0": p0,
            "p1": p1,
            "p2": p2,
            "centroid": (cx, cy, cz),
            "min_x": min(p0[0], p1[0], p2[0]),
            "max_x": max(p0[0], p1[0], p2[0]),
            "max_y": max(p0[1], p1[1], p2[1]),
            "min_z": min(p0[2], p1[2], p2[2]),
            "max_z": max(p0[2], p1[2], p2[2]),
            "area": area,
            "kind": kind,
        })

    rec_by_idx = {r["index"]: r for r in tri_records}

    # Check vertical headroom clearance above each walkable triangle.
    navigable_indices: list[int] = []
    headroom_blocked: list[dict[str, Any]] = []
    navigable_area = 0.0

    for w_idx in walkable_indices:
        rec = rec_by_idx[w_idx]
        cx, cy, cz = rec["centroid"]
        min_hit: float | None = None
        blocker_idx: int | None = None

        for other in tri_records:
            if other["index"] == w_idx:
                continue
            if other["max_y"] <= cy + 1e-4:
                continue
            if not (other["min_x"] - _EPS <= cx <= other["max_x"] + _EPS and other["min_z"] - _EPS <= cz <= other["max_z"] + _EPS):
                continue
            hit_t = _ray_up_intersects_triangle(cx, cy, cz, other["p0"], other["p1"], other["p2"])
            if hit_t is not None and (min_hit is None or hit_t < min_hit):
                min_hit = hit_t
                blocker_idx = other["index"]

        if min_hit is not None and min_hit < min_clearance_m:
            headroom_blocked.append({
                "tri_index": w_idx,
                "clearance_m": round(min_hit, 4),
                "blocker_tri": blocker_idx,
            })
        else:
            navigable_indices.append(w_idx)
            navigable_area += rec["area"]

    # Build connected adjacency graph among navigable triangles via shared edges.
    edge_map: dict[tuple[tuple[float, float, float], tuple[float, float, float]], list[int]] = {}
    for n_idx in navigable_indices:
        rec = rec_by_idx[n_idx]
        for ek in _quantized_edge_keys(rec["p0"], rec["p1"], rec["p2"]):
            edge_map.setdefault(ek, []).append(n_idx)

    adjacency: dict[int, list[int]] = {n_idx: [] for n_idx in navigable_indices}
    for shared in edge_map.values():
        if len(shared) < 2:
            continue
        for i in range(len(shared)):
            u = shared[i]
            for j in range(i + 1, len(shared)):
                v = shared[j]
                if v not in adjacency[u]:
                    adjacency[u].append(v)
                if u not in adjacency[v]:
                    adjacency[v].append(u)
    for neighbors in adjacency.values():
        neighbors.sort()

    components = _connected_components(navigable_indices, adjacency)

    return {
        "valid": len(tri_records) > 0,
        "triangle_count": len(tris),
        "max_slope_deg": max_slope_deg,
        "min_clearance_m": min_clearance_m,
        "counts": {
            "walkable": len(walkable_indices),
            "navigable": len(navigable_indices),
            "headroom_blocked": len(headroom_blocked),
            "wall": len(wall_indices),
            "ceiling": len(ceiling_indices),
            "steep_slope": len(steep_slope_indices),
            "degenerate": degenerate_count,
        },
        "walkable_indices": walkable_indices,
        "navigable_indices": navigable_indices,
        "headroom_blocked": headroom_blocked,
        "wall_indices": wall_indices,
        "ceiling_indices": ceiling_indices,
        "steep_slope_indices": steep_slope_indices,
        "adjacency": adjacency,
        "components": components,
        "component_count": len(components),
        "walkable_area": round(walkable_area, 4),
        "navigable_area": round(navigable_area, 4),
    }


def analyze_cas_navmesh(
    cas_data: dict[str, Any],
    *,
    max_slope_deg: float = 45.0,
    min_clearance_m: float = 1.8,
    wall_ny_threshold: float = 0.25,
) -> dict[str, Any]:
    """Run `analyze_navmesh` on a parsed `.cas` dict produced by `parse_cas_static_bytes`."""
    positions = list(cas_data.get("positions") or [])
    normals = list(cas_data.get("normals") or [])
    indices: list[int] = []
    for grp_list in (cas_data.get("groups") or {}).values():
        for grp in grp_list:
            indices.extend(int(i) for i in (grp.get("indices") or []))
    return analyze_navmesh(
        positions,
        normals if normals else None,
        indices if indices else None,
        max_slope_deg=max_slope_deg,
        min_clearance_m=min_clearance_m,
        wall_ny_threshold=wall_ny_threshold,
    )
