"""Building AABB/footprint & TechTreeSlot placement validator for tactical cities."""

from __future__ import annotations

import math
import re
from typing import Any

from m2tw_mesh.cas_mesh import parse_cas_static_bytes

_SIZE_STR_RE = re.compile(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*[xX×,]\s*([0-9]+(?:\.[0-9]+)?)\s*$")


def _bounds_from_positions(positions: list[float]) -> tuple[list[float], list[float]] | None:
    if len(positions) < 3:
        return None
    min_x = min_y = min_z = math.inf
    max_x = max_y = max_z = -math.inf
    for i in range(0, len(positions) - 2, 3):
        x, y, z = float(positions[i]), float(positions[i + 1]), float(positions[i + 2])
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
    return [round(min_x, 4), round(min_y, 4), round(min_z, 4)], [round(max_x, 4), round(max_y, 4), round(max_z, 4)]


def compute_cas_bounds(cas_source: bytes | bytearray | dict[str, Any] | list[float]) -> dict[str, Any]:
    """Compute local AABB and XZ footprint bounds from `.cas` bytes, parsed dict, or flat positions."""
    vertex_count = 0
    tri_count = 0
    b_min: list[float] | None = None
    b_max: list[float] | None = None

    if isinstance(cas_source, (bytes, bytearray)):
        parsed = parse_cas_static_bytes(bytes(cas_source))
        if not parsed.get("valid"):
            return {"valid": False, "error": parsed.get("error", "invalid_cas"), "min": [0.0, 0.0, 0.0], "max": [0.0, 0.0, 0.0], "size": [0.0, 0.0, 0.0], "center": [0.0, 0.0, 0.0], "footprint_xz": [0.0, 0.0], "vertex_count": 0, "tri_count": 0}
        vertex_count = int(parsed.get("vertex_count", 0))
        tri_count = int(parsed.get("tri_count", 0))
        positions = parsed.get("positions") or []
        res = _bounds_from_positions(positions)
        if res is not None:
            b_min, b_max = res
        else:
            b_dict = parsed.get("bounds") or {}
            b_min, b_max = list(b_dict.get("min", [0.0, 0.0, 0.0])), list(b_dict.get("max", [0.0, 0.0, 0.0]))
    elif isinstance(cas_source, dict):
        mesh_sub = cas_source.get("mesh") if isinstance(cas_source.get("mesh"), dict) else cas_source
        vertex_count = int(mesh_sub.get("vertex_count", cas_source.get("vertex_count", 0)))
        tri_count = int(mesh_sub.get("tri_count", cas_source.get("tri_count", 0)))
        positions = mesh_sub.get("positions") or []
        if positions:
            res = _bounds_from_positions(positions)
            if res is not None:
                b_min, b_max = res
        if b_min is None and isinstance(mesh_sub.get("bounds"), dict):
            b_dict = mesh_sub["bounds"]
            if "min" in b_dict and "max" in b_dict:
                b_min = [float(v) for v in b_dict["min"][:3]]
                b_max = [float(v) for v in b_dict["max"][:3]]
        elif b_min is None and "min" in cas_source and "max" in cas_source:
            b_min = [float(v) for v in cas_source["min"][:3]]
            b_max = [float(v) for v in cas_source["max"][:3]]
    elif isinstance(cas_source, list):
        vertex_count = len(cas_source) // 3
        res = _bounds_from_positions(cas_source)
        if res is not None:
            b_min, b_max = res

    if b_min is None or b_max is None:
        return {"valid": False, "error": "empty_geometry", "min": [0.0, 0.0, 0.0], "max": [0.0, 0.0, 0.0], "size": [0.0, 0.0, 0.0], "center": [0.0, 0.0, 0.0], "footprint_xz": [0.0, 0.0], "vertex_count": vertex_count, "tri_count": tri_count}

    size = [round(b_max[i] - b_min[i], 4) for i in range(3)]
    center = [round((b_min[i] + b_max[i]) * 0.5, 4) for i in range(3)]
    return {
        "valid": True,
        "min": b_min,
        "max": b_max,
        "size": size,
        "center": center,
        "footprint_xz": [size[0], size[2]],
        "vertex_count": vertex_count,
        "tri_count": tri_count,
    }


def parse_slot_footprint(size_spec: Any) -> tuple[float, float] | None:
    """Parse a `TechTreeSlot` size/footprint spec (e.g. `'64x32'`, `[64, 32]`) into `(width_x, depth_z)`."""
    if isinstance(size_spec, str):
        m = _SIZE_STR_RE.match(size_spec)
        if m:
            return float(m.group(1)), float(m.group(2))
        return None
    if isinstance(size_spec, (tuple, list)) and len(size_spec) >= 2:
        return float(size_spec[0]), float(size_spec[1])
    if isinstance(size_spec, dict):
        w = size_spec.get("width", size_spec.get("x"))
        d = size_spec.get("depth", size_spec.get("z", size_spec.get("height")))
        if w is not None and d is not None:
            return float(w), float(d)
    return None


def _rotate_euler_xyz(x: float, y: float, z: float, rx: float, ry: float, rz: float) -> tuple[float, float, float]:
    if rx:
        cx, sx = math.cos(rx), math.sin(rx)
        y, z = y * cx - z * sx, y * sx + z * cx
    if ry:
        cy, sy = math.cos(ry), math.sin(ry)
        x, z = x * cy + z * sy, -x * sy + z * cy
    if rz:
        cz, sz = math.cos(rz), math.sin(rz)
        x, y = x * cz - y * sz, x * sz + y * cz
    return x, y, z


def transform_bounds_to_world(
    local_bounds: dict[str, Any],
    position: list[float] | tuple[float, float, float] | None = None,
    rotation: list[float] | tuple[float, float, float] | None = None,
) -> dict[str, Any]:
    """Transform local AABB bounds into world space using translation and XYZ Euler radians."""
    b_min = local_bounds.get("min") or [0.0, 0.0, 0.0]
    b_max = local_bounds.get("max") or [0.0, 0.0, 0.0]
    px, py, pz = (float(position[0]), float(position[1]), float(position[2])) if position else (0.0, 0.0, 0.0)
    rx, ry, rz = (float(rotation[0]), float(rotation[1]), float(rotation[2])) if rotation else (0.0, 0.0, 0.0)

    w_min_x = w_min_y = w_min_z = math.inf
    w_max_x = w_max_y = w_max_z = -math.inf

    for cx in (b_min[0], b_max[0]):
        for cy in (b_min[1], b_max[1]):
            for cz in (b_min[2], b_max[2]):
                tx, ty, tz = _rotate_euler_xyz(cx, cy, cz, rx, ry, rz)
                wx, wy, wz = tx + px, ty + py, tz + pz
                if wx < w_min_x:
                    w_min_x = wx
                if wy < w_min_y:
                    w_min_y = wy
                if wz < w_min_z:
                    w_min_z = wz
                if wx > w_max_x:
                    w_max_x = wx
                if wy > w_max_y:
                    w_max_y = wy
                if wz > w_max_z:
                    w_max_z = wz

    w_min = [round(w_min_x, 4), round(w_min_y, 4), round(w_min_z, 4)]
    w_max = [round(w_max_x, 4), round(w_max_y, 4), round(w_max_z, 4)]
    size = [round(w_max[i] - w_min[i], 4) for i in range(3)]
    center = [round((w_min[i] + w_max[i]) * 0.5, 4) for i in range(3)]
    return {"min": w_min, "max": w_max, "size": size, "center": center}


def check_building_slot_placement(
    building_source: bytes | bytearray | dict[str, Any] | list[float],
    slot: dict[str, Any],
    *,
    float_tolerance: float = 0.25,
    sink_tolerance: float = 0.5,
    footprint_tolerance: float = 0.05,
    max_tris_per_building: int = 5000,
) -> dict[str, Any]:
    """Validate a building mesh against a `.world` `TechTreeSlot` (footprint, ground Y, poly budget)."""
    local_bounds = compute_cas_bounds(building_source)
    pos = slot.get("position") or (building_source.get("position") if isinstance(building_source, dict) else None) or [0.0, 0.0, 0.0]
    rot = slot.get("rotation") or (building_source.get("rotation") if isinstance(building_source, dict) else None) or [0.0, 0.0, 0.0]
    world_bounds = transform_bounds_to_world(local_bounds, pos, rot)

    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []

    if not local_bounds.get("valid"):
        errors.append({"code": "invalid_mesh", "message": str(local_bounds.get("error", "invalid_mesh"))})

    # 1. Footprint check against slot max_footprint / Size.
    footprint_spec = slot.get("max_footprint") or slot.get("size") or slot.get("slot_size")
    max_fp = parse_slot_footprint(footprint_spec)
    if max_fp is not None and local_bounds.get("valid"):
        bx, bz = local_bounds["footprint_xz"]
        max_w, max_d = max_fp
        if bx > max_w + footprint_tolerance or bz > max_d + footprint_tolerance:
            errors.append({
                "code": "footprint_overflow",
                "building_footprint": [bx, bz],
                "max_footprint": [max_w, max_d],
                "overflow": [round(max(0.0, bx - max_w), 4), round(max(0.0, bz - max_d), 4)],
            })

    # 2. Ground Y float / sink tolerance check.
    ground_y = float(slot.get("ground_y", pos[1]))
    world_min_y = float(world_bounds["min"][1])
    delta_y = round(world_min_y - ground_y, 4)
    if local_bounds.get("valid"):
        if delta_y > float_tolerance:
            errors.append({
                "code": "floating_above_ground",
                "delta_y": delta_y,
                "float_tolerance": float_tolerance,
                "ground_y": ground_y,
                "world_min_y": world_min_y,
            })
        elif delta_y < -sink_tolerance:
            errors.append({
                "code": "sinking_below_ground",
                "delta_y": delta_y,
                "sink_tolerance": sink_tolerance,
                "ground_y": ground_y,
                "world_min_y": world_min_y,
            })

    # 3. Polygon budget warning.
    tri_count = int(local_bounds.get("tri_count", 0))
    if max_tris_per_building > 0 and tri_count > max_tris_per_building:
        warnings.append({
            "code": "poly_budget_exceeded",
            "tri_count": tri_count,
            "max_tris": max_tris_per_building,
        })

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "local_bounds": local_bounds,
        "world_bounds": world_bounds,
        "delta_y": delta_y,
        "tri_count": tri_count,
    }


def _aabb_overlap(a: dict[str, Any], b: dict[str, Any], tol: float) -> dict[str, Any] | None:
    a_min, a_max = a["min"], a["max"]
    b_min, b_max = b["min"], b["max"]
    ox = min(a_max[0], b_max[0]) - max(a_min[0], b_min[0])
    oy = min(a_max[1], b_max[1]) - max(a_min[1], b_min[1])
    oz = min(a_max[2], b_max[2]) - max(a_min[2], b_min[2])
    if ox > tol and oy > tol and oz > tol:
        return {"overlap_size": [round(ox, 4), round(oy, 4), round(oz, 4)]}
    return None


def check_city_placements(
    placements: list[dict[str, Any]],
    slots: list[dict[str, Any]] | None = None,
    *,
    float_tolerance: float = 0.25,
    sink_tolerance: float = 0.5,
    footprint_tolerance: float = 0.05,
    overlap_tolerance: float = 0.05,
    max_tris_per_building: int = 5000,
    max_total_tris: int = 100000,
) -> dict[str, Any]:
    """Validate all building placements in a city for slot bounds, ground Y, overlaps, and poly budgets."""
    results: list[dict[str, Any]] = []
    world_boxes: list[tuple[int, str, dict[str, Any]]] = []
    total_tris = 0
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []

    for idx, p in enumerate(placements):
        slot = slots[idx] if (slots is not None and idx < len(slots)) else {
            "position": p.get("position", [0.0, 0.0, 0.0]),
            "rotation": p.get("rotation", [0.0, 0.0, 0.0]),
            "max_footprint": p.get("max_footprint") or p.get("slot_size") or p.get("size"),
            **({"ground_y": p["ground_y"]} if "ground_y" in p else {}),
        }
        res = check_building_slot_placement(
            p,
            slot,
            float_tolerance=float_tolerance,
            sink_tolerance=sink_tolerance,
            footprint_tolerance=footprint_tolerance,
            max_tris_per_building=max_tris_per_building,
        )
        key = str(p.get("building_key") or f"placement_{idx}")
        res["index"] = idx
        res["building_key"] = key
        results.append(res)
        total_tris += res["tri_count"]
        for err in res["errors"]:
            errors.append({"index": idx, "building_key": key, **err})
        for warn in res["warnings"]:
            warnings.append({"index": idx, "building_key": key, **warn})
        if res["local_bounds"].get("valid"):
            world_boxes.append((idx, key, res["world_bounds"]))

    overlaps: list[dict[str, Any]] = []
    for i in range(len(world_boxes)):
        idx_a, key_a, box_a = world_boxes[i]
        for j in range(i + 1, len(world_boxes)):
            idx_b, key_b, box_b = world_boxes[j]
            ov = _aabb_overlap(box_a, box_b, overlap_tolerance)
            if ov is not None:
                entry = {
                    "code": "slot_overlap_collision",
                    "a_index": idx_a,
                    "a_key": key_a,
                    "b_index": idx_b,
                    "b_key": key_b,
                    **ov,
                }
                overlaps.append(entry)
                errors.append(entry)

    if max_total_tris > 0 and total_tris > max_total_tris:
        warnings.append({
            "code": "city_poly_budget_exceeded",
            "total_tris": total_tris,
            "max_total_tris": max_total_tris,
        })

    return {
        "ok": len(errors) == 0,
        "placement_count": len(placements),
        "total_tris": total_tris,
        "placement_results": results,
        "overlaps": overlaps,
        "errors": errors,
        "warnings": warnings,
    }
