"""Shield emblem UV island overlap detection and M2TW `.texture` DXT5 emblem compositing."""

from __future__ import annotations

import io
import struct
from typing import Any

from m2tw_atlas.reskin import DEFAULT_M2TW_TEX_HEADER, decode_texture_bytes

_EPS = 1e-5


def _tri_area2(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


def _triangles_overlap_2d(
    t1: tuple[tuple[float, float], tuple[float, float], tuple[float, float]],
    t2: tuple[tuple[float, float], tuple[float, float], tuple[float, float]],
    eps: float = _EPS,
) -> bool:
    """Return True if two non-degenerate 2D triangles share positive interior area (SAT)."""
    if abs(_tri_area2(*t1[0], *t1[1], *t1[2])) < 1e-10:
        return False
    if abs(_tri_area2(*t2[0], *t2[1], *t2[2])) < 1e-10:
        return False

    # Fast AABB reject
    u1_min = min(t1[0][0], t1[1][0], t1[2][0])
    u1_max = max(t1[0][0], t1[1][0], t1[2][0])
    v1_min = min(t1[0][1], t1[1][1], t1[2][1])
    v1_max = max(t1[0][1], t1[1][1], t1[2][1])

    u2_min = min(t2[0][0], t2[1][0], t2[2][0])
    u2_max = max(t2[0][0], t2[1][0], t2[2][0])
    v2_min = min(t2[0][1], t2[1][1], t2[2][1])
    v2_max = max(t2[0][1], t2[1][1], t2[2][1])

    if u1_max <= u2_min + eps or u2_max <= u1_min + eps or v1_max <= v2_min + eps or v2_max <= v1_min + eps:
        return False

    # Separating Axis Theorem on all 6 edge normals
    for tri in (t1, t2):
        for i in range(3):
            p0 = tri[i]
            p1 = tri[(i + 1) % 3]
            nx = -(p1[1] - p0[1])
            ny = p1[0] - p0[0]
            length = (nx * nx + ny * ny) ** 0.5
            if length < 1e-12:
                continue
            nx /= length
            ny /= length

            p_a = (t1[0][0] * nx + t1[0][1] * ny, t1[1][0] * nx + t1[1][1] * ny, t1[2][0] * nx + t1[2][1] * ny)
            p_b = (t2[0][0] * nx + t2[0][1] * ny, t2[1][0] * nx + t2[1][1] * ny, t2[2][0] * nx + t2[2][1] * ny)
            if max(p_a) <= min(p_b) + eps or max(p_b) <= min(p_a) + eps:
                return False
    return True


def _extract_group_uv_triangles(
    submeshes: list[dict[str, Any]],
    uvs: list[float],
) -> tuple[list[tuple[tuple[float, float], tuple[float, float], tuple[float, float]]], list[float] | None]:
    """Collect 2D UV triangles and `[u_min, v_min, u_max, v_max]` for a submesh group."""
    tris: list[tuple[tuple[float, float], tuple[float, float], tuple[float, float]]] = []
    u_min = v_min = float("inf")
    u_max = v_max = float("-inf")
    n_verts = len(uvs) // 2

    for sm in submeshes:
        idxs = sm.get("indices") or ()
        for t in range(0, len(idxs) - 2, 3):
            i0, i1, i2 = int(idxs[t]), int(idxs[t + 1]), int(idxs[t + 2])
            if i0 < 0 or i1 < 0 or i2 < 0 or i0 >= n_verts or i1 >= n_verts or i2 >= n_verts:
                continue
            p0 = (float(uvs[i0 * 2]), float(uvs[i0 * 2 + 1]))
            p1 = (float(uvs[i1 * 2]), float(uvs[i1 * 2 + 1]))
            p2 = (float(uvs[i2 * 2]), float(uvs[i2 * 2 + 1]))
            tris.append((p0, p1, p2))
            for u, v in (p0, p1, p2):
                if u < u_min:
                    u_min = u
                if u > u_max:
                    u_max = u
                if v < v_min:
                    v_min = v
                if v > v_max:
                    v_max = v

    if not tris:
        return [], None
    return tris, [round(u_min, 6), round(v_min, 6), round(u_max, 6), round(v_max, 6)]


def _bbox_overlap_ratio(box_a: list[float], box_b: list[float], eps: float = _EPS) -> float:
    """Return fraction of `box_a` area overlapped by `box_b` (0.0 if disjoint)."""
    iu0 = max(box_a[0], box_b[0])
    iv0 = max(box_a[1], box_b[1])
    iu1 = min(box_a[2], box_b[2])
    iv1 = min(box_a[3], box_b[3])
    if iu1 <= iu0 + eps or iv1 <= iv0 + eps:
        return 0.0
    area_a = max(1e-12, (box_a[2] - box_a[0]) * (box_a[3] - box_a[1]))
    return min(1.0, ((iu1 - iu0) * (iv1 - iv0)) / area_a)


def detect_uv_overlaps(geom: dict[str, Any], target_group: str = "shield0") -> dict[str, Any]:
    """Check if `target_group` UV bounding box / triangles overlap with other groups in `geom`."""
    if not geom or not geom.get("valid", True) or not geom.get("has_uvs", True):
        return {
            "has_overlap": False,
            "safe_for_emblem": False,
            "target_group": target_group,
            "target_uv_box": None,
            "overlapping_groups": [],
            "bbox_overlapping_groups": [],
            "group_uv_boxes": {},
            "warnings": ["Geometry is invalid or has no UV coordinates"],
        }

    uvs: list[float] = geom.get("uvs") or []
    groups: dict[str, list[dict[str, Any]]] = geom.get("groups") or {}
    if not uvs or not groups:
        return {
            "has_overlap": False,
            "safe_for_emblem": False,
            "target_group": target_group,
            "target_uv_box": None,
            "overlapping_groups": [],
            "bbox_overlapping_groups": [],
            "group_uv_boxes": {},
            "warnings": ["Geometry contains no UV data or submesh groups"],
        }

    # Resolve target_group case-insensitively
    resolved_target = target_group if target_group in groups else next(
        (k for k in groups if k.lower() == target_group.lower()),
        target_group,
    )

    group_tris: dict[str, list[tuple[tuple[float, float], tuple[float, float], tuple[float, float]]]] = {}
    group_boxes: dict[str, list[float]] = {}
    for gname, sms in groups.items():
        tris, box = _extract_group_uv_triangles(sms, uvs)
        if tris and box is not None:
            group_tris[gname] = tris
            group_boxes[gname] = box

    if resolved_target not in group_tris:
        return {
            "has_overlap": False,
            "safe_for_emblem": False,
            "target_group": resolved_target,
            "target_uv_box": None,
            "overlapping_groups": [],
            "bbox_overlapping_groups": [],
            "group_uv_boxes": group_boxes,
            "warnings": [f"Target group '{target_group}' not found or has no UV triangles"],
        }

    target_tris = group_tris[resolved_target]
    target_box = group_boxes[resolved_target]

    overlapping_groups: list[dict[str, Any]] = []
    bbox_overlapping_groups: list[str] = []
    warnings: list[str] = []

    for gname, other_box in group_boxes.items():
        if gname == resolved_target:
            continue
        ratio = _bbox_overlap_ratio(target_box, other_box)
        if ratio <= 0.0:
            continue
        bbox_overlapping_groups.append(gname)

        tri_hits = 0
        other_tris = group_tris[gname]
        for t1 in target_tris:
            for t2 in other_tris:
                if _triangles_overlap_2d(t1, t2):
                    tri_hits += 1

        if tri_hits > 0:
            warn = (
                f"UV overlap detected between '{resolved_target}' and '{gname}' "
                f"({tri_hits} triangle pair(s), {ratio * 100:.1f}% bbox overlap)"
            )
            warnings.append(warn)
            overlapping_groups.append({
                "group": gname,
                "uv_box": other_box,
                "overlapping_triangles": tri_hits,
                "bbox_overlap_ratio": round(ratio, 4),
                "warning": warn,
            })

    has_overlap = len(overlapping_groups) > 0
    return {
        "has_overlap": has_overlap,
        "safe_for_emblem": not has_overlap,
        "target_group": resolved_target,
        "target_uv_box": target_box,
        "overlapping_groups": overlapping_groups,
        "bbox_overlapping_groups": bbox_overlapping_groups,
        "group_uv_boxes": group_boxes,
        "warnings": warnings,
    }


def fit_emblem_to_texture(
    base_tex_bytes: bytes,
    emblem_png_bytes: bytes,
    uv_box: tuple[float, float, float, float] = (0.05, 0.05, 0.30, 0.30),
    opacity: float = 1.0,
) -> bytes:
    """Composite an emblem PNG into `uv_box=(u0, v0, u1, v1)` and encode as M2TW `.texture` (48-byte header + DXT5)."""
    from PIL import Image, ImageOps

    u0, v0, u1, v1 = (float(c) for c in uv_box)
    u0 = max(0.0, min(1.0, u0))
    v0 = max(0.0, min(1.0, v0))
    u1 = max(0.0, min(1.0, u1))
    v1 = max(0.0, min(1.0, v1))
    if u1 <= u0 or v1 <= v0:
        raise ValueError(f"Invalid uv_box {uv_box}: expected u0 < u1 and v0 < v1 within [0, 1]")

    base_img, header_48 = decode_texture_bytes(base_tex_bytes)
    emblem_img = Image.open(io.BytesIO(emblem_png_bytes)).convert("RGBA")

    w, h = base_img.size
    x0 = max(0, min(w - 1, int(round(u0 * w))))
    y0 = max(0, min(h - 1, int(round(v0 * h))))
    x1 = max(x0 + 1, min(w, int(round(u1 * w))))
    y1 = max(y0 + 1, min(h, int(round(v1 * h))))
    box_w = x1 - x0
    box_h = y1 - y0

    fitted = ImageOps.contain(emblem_img, (box_w, box_h), Image.Resampling.LANCZOS)
    op = max(0.0, min(1.0, float(opacity)))
    if op < 1.0:
        alpha = fitted.getchannel("A").point(lambda a: int(round(a * op)))
        fitted.putalpha(alpha)

    out = base_img.copy()
    paste_x = x0 + (box_w - fitted.width) // 2
    paste_y = y0 + (box_h - fitted.height) // 2
    out.alpha_composite(fitted, (paste_x, paste_y))

    dds_buf = io.BytesIO()
    out.convert("RGBA").save(dds_buf, format="DDS", pixel_format="DXT5")
    dds_bytes = dds_buf.getvalue()

    hdr_src = header_48 if (header_48 and len(header_48) == 48) else DEFAULT_M2TW_TEX_HEADER
    ints = list(struct.unpack("<12I", hdr_src))
    ints[11] = int(out.width)
    hdr = struct.pack("<12I", *ints)
    return hdr + dds_bytes
