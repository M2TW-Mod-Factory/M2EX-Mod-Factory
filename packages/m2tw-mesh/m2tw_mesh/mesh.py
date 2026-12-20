"""Pure-Python binary parser & 3D geometry extractor for Medieval II `.mesh` (Boost binary archive v3).

Extracts:
  1. Submesh groups, variant counts, per-soldier rendered triangles, and vertex counts (for Mesh S/A/B/C grading).
  2. Full 3D WebGL-ready geometry from the Structure-of-Arrays (SoA) vertex buffers at file tail:
     - 3x float32 Positions (x, y, z)
     - 2x float32 Texture UVs (u, v)
     - Smooth unit vertex Normals computed from triangle cross-products
     - Grouped variant index lists (e.g. `head_01`, `torso_01`, `pav_01`) + auto-framing bounding sphere.
"""

from __future__ import annotations

import math
import struct
from collections import Counter
from pathlib import Path
from typing import Any

_BOOST_MAGIC = b"\x16\x00\x00\x00serialization::archive"

_WEAPON_KIT_PREFIXES = (
    "primaryactive",
    "primaryinactive",
    "secondaryactive",
    "secondaryinactive",
    "shield",
    "buckler",
    "quiver",
    "bolts",
    "scabbard",
    "sheath",
    "fodero",
    "nozhn",
    "holster",
    "equipment",
    "ramrod",
    "ballista",
    "cannon",
    "dao",
    "pole",
    "banner",
    "flaga",
    "flag",
    "svertok",
    "sumka",
)


_STRUCTURAL_ATTACHMENT_KEYWORDS = (
    "teeth",
    "eye",
    "mouth",
    "neck",
    "collar",
    "lining",
    "underwear",
    "skin",
    "face",
    "beard",
    "hair",
    "ear",
)
_COSMETIC_GROUP_PREFIXES = ("attachments", "accesories", "accessories", "hat", "cloak", "cape", "plume", "crest")


def is_weapon_kit_group(group: str) -> bool:
    """Return True if a submesh group represents a detachable weapon, shield, or quiver kit."""
    g = group.lower()
    return g == "qu" or any(g.startswith(p) for p in _WEAPON_KIT_PREFIXES)


def classify_submesh_role(
    group: str,
    name: str,
    *,
    tri_count: int = 0,
    bones_used: tuple[int, ...] | set[int] = (),
) -> dict[str, Any]:
    """Classify a submesh into `weapon_kit`, `cosmetic_attachment`, or `body_core`."""
    g = group.lower()
    n = name.lower()
    if is_weapon_kit_group(g):
        return {"role": "weapon_kit", "detachable": True, "texture_slot": "attachment"}
    if any(g.startswith(p) for p in _COSMETIC_GROUP_PREFIXES):
        is_struct_name = any(kw in n for kw in _STRUCTURAL_ATTACHMENT_KEYWORDS)
        is_small_head_part = tri_count > 0 and tri_count <= 48 and 6 in bones_used
        if is_struct_name or is_small_head_part:
            return {"role": "body_structural", "detachable": False, "texture_slot": "body"}
        return {"role": "cosmetic_attachment", "detachable": True, "texture_slot": "body_or_attachment"}
    return {"role": "body_core", "detachable": False, "texture_slot": "body"}


def _is_ascii_ident(b: bytes) -> bool:
    return len(b) > 0 and all(
        (48 <= c <= 57) or (65 <= c <= 90) or (97 <= c <= 122) or c in (95, 45, 32, 46)
        for c in b
    )


def _walk_submeshes(raw: bytes) -> tuple[list[dict[str, Any]], int, int]:
    """Walk all submeshes and return `(submeshes_list, max_vert_idx, tail_offset)`."""
    n = len(raw)
    if n < 80 or raw[:26] != _BOOST_MAGIC:
        return [], 0, 0

    pos = -1
    for probe in range(0x34, min(0x90, n - 16)):
        l1 = struct.unpack_from("<I", raw, probe)[0]
        if 1 <= l1 <= 48 and probe + 4 + l1 + 4 < n:
            s1 = raw[probe + 4 : probe + 4 + l1]
            if _is_ascii_ident(s1):
                p2 = probe + 4 + l1
                l2 = struct.unpack_from("<I", raw, p2)[0]
                if 1 <= l2 <= 64 and p2 + 4 + l2 + 8 < n:
                    s2 = raw[p2 + 4 : p2 + 4 + l2]
                    if _is_ascii_ident(s2):
                        pos = probe
                        break
    if pos == -1:
        return [], 0, 0

    submeshes: list[dict[str, Any]] = []
    max_vert_idx = 0
    tail_offset = 0
    first = True

    while pos + 12 < n:
        l1 = struct.unpack_from("<I", raw, pos)[0]
        if not (1 <= l1 <= 48) or pos + 4 + l1 + 4 >= n:
            break
        s1 = raw[pos + 4 : pos + 4 + l1]
        if not _is_ascii_ident(s1):
            break
        p2 = pos + 4 + l1
        l2 = struct.unpack_from("<I", raw, p2)[0]
        if not (1 <= l2 <= 64) or p2 + 4 + l2 + 4 >= n:
            break
        s2 = raw[p2 + 4 : p2 + 4 + l2]
        if not _is_ascii_ident(s2):
            break

        p3 = p2 + 4 + l2
        if first and p3 + 6 <= n and raw[p3 : p3 + 2] == b"\x00\x00":
            tc_here = struct.unpack_from("<I", raw, p3)[0]
            tc_skip = struct.unpack_from("<I", raw, p3 + 2)[0]
            if (tc_here == 0 or tc_here > 80000) and 1 <= tc_skip <= 80000:
                p3 += 2

        if p3 + 4 > n:
            break
        tri_count = struct.unpack_from("<I", raw, p3)[0]
        idx_end = p3 + 4 + tri_count * 6
        if tri_count > 120000 or idx_end > n:
            break

        idxs = struct.unpack_from(f"<{tri_count * 3}H", raw, p3 + 4) if tri_count > 0 else ()
        if idxs:
            m = max(idxs)
            if m > max_vert_idx:
                max_vert_idx = m

        submeshes.append({
            "group": s1.decode("ascii", errors="ignore").lower(),
            "name": s2.decode("ascii", errors="ignore"),
            "tri_count": tri_count,
            "indices": idxs,
        })
        tail_offset = idx_end
        first = False

        found_next = False
        scan_limit = min(idx_end + 1024, n - 12)
        for scan in range(idx_end, scan_limit):
            nl1 = struct.unpack_from("<I", raw, scan)[0]
            if 1 <= nl1 <= 48 and scan + 4 + nl1 + 4 < n:
                ns1 = raw[scan + 4 : scan + 4 + nl1]
                if _is_ascii_ident(ns1) and (ns1[0] >= 65 or ns1[0] == 95):
                    np2 = scan + 4 + nl1
                    nl2 = struct.unpack_from("<I", raw, np2)[0]
                    if 1 <= nl2 <= 64 and np2 + 4 + nl2 + 4 < n:
                        ns2 = raw[np2 + 4 : np2 + 4 + nl2]
                        if _is_ascii_ident(ns2):
                            ntc = struct.unpack_from("<I", raw, np2 + 4 + nl2)[0]
                            if 1 <= ntc <= 80000 and np2 + 4 + nl2 + 4 + ntc * 6 <= n:
                                pos = scan
                                found_next = True
                                break
        if not found_next:
            break

    return submeshes, max_vert_idx, tail_offset


def _locate_bone_indices_offset(raw: bytes, vcount: int, pos_off: int) -> int:
    """Locate the 4x uint8 BoneIndices array immediately following vertex positions."""
    if pos_off < 0 or vcount <= 0:
        return -1
    vc_bytes = struct.pack("<I", vcount)
    start = pos_off + vcount * 12
    idx = raw.find(vc_bytes, start, min(len(raw), start + 512))
    if idx != -1 and idx + 4 + vcount * 4 <= len(raw):
        base = idx + 4
        # Real BoneIndices store (0, bone0, bone1, 0); packed Normals have non-zero b0.
        sample = raw[base : base + min(vcount, 32) * 4]
        if any(sample[0::4]) or any(sample[3::4]):
            return -1
        return base
    return -1


def classify_mesh_rig_bytes(
    raw: bytes,
    *,
    rel_path: str = "",
    parsed_submeshes: tuple[list[dict[str, Any]], int, int] | None = None,
) -> dict[str, Any]:
    """Classify `.mesh` bone/rig compatibility and part groups for safe decomposition."""
    submeshes, max_vert_idx, tail_offset = (
        parsed_submeshes if parsed_submeshes is not None else _walk_submeshes(raw)
    )
    if not submeshes or max_vert_idx <= 0:
        return {
            "rig_family": "unparsed",
            "can_decompose": False,
            "lock_whole_mesh": True,
            "max_bone": None,
            "uses_255_sentinel": False,
            "head_bones": [],
            "weapon_bones": [],
            "body_groups": [],
            "weapon_kit_groups": [],
            "rig_warning": "invalid_or_empty_submeshes",
        }

    body_groups = sorted({sm["group"] for sm in submeshes if not is_weapon_kit_group(sm["group"])})
    weapon_kit_groups = sorted({sm["group"] for sm in submeshes if is_weapon_kit_group(sm["group"])})

    vcount = max_vert_idx + 1
    pos_off, _ = _find_soa_buffers(raw, vcount, tail_offset)
    bone_off = _locate_bone_indices_offset(raw, vcount, pos_off)
    if pos_off == -1 or bone_off == -1:
        return {
            "rig_family": "unparsed",
            "can_decompose": False,
            "lock_whole_mesh": True,
            "max_bone": None,
            "uses_255_sentinel": False,
            "head_bones": [],
            "weapon_bones": [],
            "body_groups": body_groups,
            "weapon_kit_groups": weapon_kit_groups,
            "rig_warning": "soa_or_bone_buffer_unparsed",
        }

    bdata = raw[bone_off : bone_off + vcount * 4]
    b1s = bdata[1::4]
    b2s = bdata[2::4]
    uses_255 = (255 in b1s) or (255 in b2s)
    valid_bones = [b for b in (*b1s, *b2s) if b != 255]
    max_bone = max(valid_bones) if valid_bones else 0

    head_counts: Counter[int] = Counter()
    weapon_counts: Counter[int] = Counter()
    for sm in submeshes:
        g = sm["group"]
        if g == "head":
            for v in set(sm["indices"]):
                if b1s[v] != 255:
                    head_counts[b1s[v]] += 1
                if b2s[v] != 255:
                    head_counts[b2s[v]] += 1
        elif g.startswith(("primaryactive", "secondaryactive", "shieldactive")):
            for v in set(sm["indices"]):
                if b1s[v] != 255:
                    weapon_counts[b1s[v]] += 1
                if b2s[v] != 255:
                    weapon_counts[b2s[v]] += 1

    head_bones = [b for b, _ in head_counts.most_common(6)]
    weapon_bones = [b for b, _ in weapon_counts.most_common(6)]

    rel_low = rel_path.replace("\\", "/").lower()
    is_mount_path = ("/mounts/" in rel_low) or ("/mount/" in rel_low)

    if max_bone > 25:
        rig_family = "anomalous_rig"
        can_decompose = False
        lock_whole_mesh = True
        rig_warning: str | None = f"max_bone={max_bone} (>25)"
    elif not head_counts or is_mount_path:
        rig_family = "non_humanoid_mount" if is_mount_path else "non_humanoid_or_prop"
        can_decompose = False
        lock_whole_mesh = True
        rig_warning = None
    elif 6 not in head_counts:
        rig_family = "humanoid_head_shifted"
        can_decompose = False
        lock_whole_mesh = True
        rig_warning = f"head submesh missing bone 6 (bones={head_bones[:4]})"
    elif max_bone <= 20:
        rig_family = "humanoid_std"
        can_decompose = True
        lock_whole_mesh = False
        rig_warning = None
    else:
        rig_family = "humanoid_ext"
        can_decompose = True
        lock_whole_mesh = False
        rig_warning = None

    return {
        "rig_family": rig_family,
        "can_decompose": can_decompose,
        "lock_whole_mesh": lock_whole_mesh,
        "max_bone": max_bone,
        "uses_255_sentinel": uses_255,
        "head_bones": head_bones,
        "weapon_bones": weapon_bones,
        "body_groups": body_groups,
        "weapon_kit_groups": weapon_kit_groups,
        "rig_warning": rig_warning,
    }


def parse_mesh_bytes(raw: bytes, *, rel_path: str = "") -> dict[str, Any]:
    """Parse M2TW `.mesh` binary bytes into geometry metrics and rig classification."""
    parsed_submeshes = _walk_submeshes(raw)
    submeshes, max_vert_idx, _ = parsed_submeshes
    groups: dict[str, list[int]] = {}
    total_tris = 0
    for sm in submeshes:
        groups.setdefault(sm["group"], []).append(sm["tri_count"])
        total_tris += sm["tri_count"]
    soldier_tris = int(round(sum(sum(v) / len(v) for v in groups.values()))) if groups else 0
    rig = classify_mesh_rig_bytes(raw, rel_path=rel_path, parsed_submeshes=parsed_submeshes)
    return {
        "valid": len(submeshes) > 0,
        "file_bytes": len(raw),
        "groups": len(groups),
        "submeshes": len(submeshes),
        "total_triangles": total_tris,
        "soldier_triangles": soldier_tris,
        "vertices": (max_vert_idx + 1) if max_vert_idx > 0 else 0,
        "rig": rig,
    }


def _find_soa_buffers(raw: bytes, vcount: int, search_start: int) -> tuple[int, int]:
    """Locate byte offsets of `(pos_offset_3f, uv_offset_2f)` in the SoA tail buffers."""
    n = len(raw)
    vc_bytes = struct.pack("<I", vcount)
    hits: list[int] = []
    cur = max(0, search_start)
    while True:
        idx = raw.find(vc_bytes, cur)
        if idx == -1:
            break
        hits.append(idx)
        cur = idx + 1

    pos_off = -1
    uv_off = -1
    for i, off in enumerate(hits):
        base = off + 4
        nxt = hits[i + 1] if i + 1 < len(hits) else n
        span = nxt - base

        # Candidate 3x float32 Positions (12 bytes/vert + small Boost trailer slack)
        if pos_off == -1 and (vcount * 12 <= span <= vcount * 12 + 256) and base + vcount * 12 <= n:
            ok = True
            sample_n = min(120, vcount)
            has_nonzero = False
            for vi in range(sample_n):
                x, y, z = struct.unpack_from("<3f", raw, base + vi * 12)
                if not (math.isfinite(x) and math.isfinite(y) and math.isfinite(z) and -25.0 < x < 25.0 and -25.0 < y < 25.0 and -25.0 < z < 25.0):
                    ok = False
                    break
                if abs(x) > 0.005 or abs(y) > 0.005 or abs(z) > 0.005:
                    has_nonzero = True
            if ok and has_nonzero:
                pos_off = base

        # Candidate 2x float32 UVs (8 bytes/vert) — sample evenly across entire vertex buffer, skip bone weights
        if uv_off == -1 and (vcount * 8 <= span <= vcount * 8 + 256) and base + vcount * 8 <= n:
            ok = True
            step = max(1, vcount // 200)
            us: list[float] = []
            vs: list[float] = []
            weight_like = 0
            for vi in range(0, vcount, step):
                u, v = struct.unpack_from("<2f", raw, base + vi * 8)
                if not (math.isfinite(u) and math.isfinite(v) and -16.0 <= u <= 16.0 and -16.0 <= v <= 16.0):
                    ok = False
                    break
                if abs(u + v - 1.0) < 0.02 and (abs(v) < 0.001 or (0.0 <= u <= 1.0 and 0.0 <= v <= 1.0)):
                    weight_like += 1
                us.append(u)
                vs.append(v)
            is_weights = us and (weight_like / len(us) > 0.85)
            if ok and us and not is_weights and (max(us) - min(us) > 0.005 or max(vs) - min(vs) > 0.005):
                uv_off = base

    return pos_off, uv_off


def extract_mesh_geometry_bytes(raw: bytes) -> dict[str, Any]:
    """Decode full 3D WebGL geometry (positions, UVs, smooth normals, grouped variant indices, bounds)."""
    submeshes, max_vert_idx, tail_offset = _walk_submeshes(raw)
    if not submeshes or max_vert_idx <= 0:
        return {"valid": False, "error": "Invalid or empty M2TW .mesh"}

    vcount = max_vert_idx + 1
    pos_off, uv_off = _find_soa_buffers(raw, vcount, tail_offset)
    if pos_off == -1:
        return {"valid": False, "error": "Could not locate 3xfloat32 vertex position array in .mesh"}

    pos_raw = struct.unpack_from(f"<{vcount * 3}f", raw, pos_off)
    if uv_off != -1:
        uv_raw = struct.unpack_from(f"<{vcount * 2}f", raw, uv_off)
    else:
        uv_raw = (0.0,) * (vcount * 2)

    # Compute smooth per-vertex normals across all submesh triangles
    nx = [0.0] * vcount
    ny = [0.0] * vcount
    nz = [0.0] * vcount

    grouped: dict[str, list[dict[str, Any]]] = {}
    for sm in submeshes:
        idxs = sm["indices"]
        for t in range(0, len(idxs), 3):
            i0, i1, i2 = idxs[t], idxs[t + 1], idxs[t + 2]
            ax, ay, az = pos_raw[i0 * 3], pos_raw[i0 * 3 + 1], pos_raw[i0 * 3 + 2]
            bx, by, bz = pos_raw[i1 * 3], pos_raw[i1 * 3 + 1], pos_raw[i1 * 3 + 2]
            cx, cy, cz = pos_raw[i2 * 3], pos_raw[i2 * 3 + 1], pos_raw[i2 * 3 + 2]
            ux, uy, uz = bx - ax, by - ay, bz - az
            vx, vy, vz = cx - ax, cy - ay, cz - az
            fnx = uy * vz - uz * vy
            fny = uz * vx - ux * vz
            fnz = ux * vy - uy * vx
            nx[i0] += fnx; ny[i0] += fny; nz[i0] += fnz
            nx[i1] += fnx; ny[i1] += fny; nz[i1] += fnz
            nx[i2] += fnx; ny[i2] += fny; nz[i2] += fnz

        grouped.setdefault(sm["group"], []).append({
            "name": sm["name"],
            "tri_count": sm["tri_count"],
            "indices": list(idxs),
        })

    # Normalize vertex normals & compute bounding box
    normals_out: list[float] = []
    positions_out: list[float] = []
    uvs_out: list[float] = []
    min_x = min_y = min_z = 1e9
    max_x = max_y = max_z = -1e9

    for vi in range(vcount):
        x, y, z = pos_raw[vi * 3], pos_raw[vi * 3 + 1], pos_raw[vi * 3 + 2]
        if x < min_x: min_x = x
        if y < min_y: min_y = y
        if z < min_z: min_z = z
        if x > max_x: max_x = x
        if y > max_y: max_y = y
        if z > max_z: max_z = z
        positions_out.extend((round(x, 4), round(y, 4), round(z, 4)))

        u, v = uv_raw[vi * 2], uv_raw[vi * 2 + 1]
        uvs_out.extend((round(u, 4), round(v, 4)))

        ln = math.sqrt(nx[vi] * nx[vi] + ny[vi] * ny[vi] + nz[vi] * nz[vi])
        if ln > 1e-8:
            normals_out.extend((round(nx[vi] / ln, 3), round(ny[vi] / ln, 3), round(nz[vi] / ln, 3)))
        else:
            normals_out.extend((0.0, 1.0, 0.0))

    cx = (min_x + max_x) * 0.5
    cy = (min_y + max_y) * 0.5
    cz = (min_z + max_z) * 0.5
    radius = max(0.25, math.sqrt((max_x - cx) ** 2 + (max_y - cy) ** 2 + (max_z - cz) ** 2))

    bone_off = _locate_bone_indices_offset(raw, vcount, pos_off)
    # Locate bone weights (2x float32) between tail_offset and pos_off
    weight_off = -1
    if uv_off != -1:
        vc_bytes = struct.pack("<I", vcount)
        cur = tail_offset
        while cur < pos_off:
            idx = raw.find(vc_bytes, cur, pos_off)
            if idx == -1:
                break
            base = idx + 4
            if base != uv_off and base + vcount * 8 <= pos_off:
                w0, w1 = struct.unpack_from("<2f", raw, base)
                if -0.01 <= w0 <= 1.01 and -0.01 <= w1 <= 1.01 and abs(w0 + w1 - 1.0) < 0.05:
                    weight_off = base
                    break
            cur = idx + 1

    bone_indices_out: list[int] = []
    bone_weights_out: list[float] = []
    if bone_off != -1:
        bdata = raw[bone_off : bone_off + vcount * 4]
        for vi in range(vcount):
            bone_indices_out.extend((bdata[vi * 4 + 1], bdata[vi * 4 + 2]))
    if weight_off != -1:
        wraw = struct.unpack_from(f"<{vcount * 2}f", raw, weight_off)
        bone_weights_out = [round(x, 4) for x in wraw]

    return {
        "valid": True,
        "vertex_count": vcount,
        "has_uvs": uv_off != -1,
        "has_skin": bool(bone_indices_out and bone_weights_out),
        "positions": positions_out,
        "uvs": uvs_out,
        "normals": normals_out,
        "bone_indices": bone_indices_out,
        "bone_weights": bone_weights_out,
        "groups": grouped,
        "bounds": {
            "min": [round(min_x, 4), round(min_y, 4), round(min_z, 4)],
            "max": [round(max_x, 4), round(max_y, 4), round(max_z, 4)],
            "center": [round(cx, 4), round(cy, 4), round(cz, 4)],
            "radius": round(radius, 4),
        },
    }


def parse_mesh_file(path: Path) -> dict[str, Any]:
    """Read and parse a `.mesh` file from disk."""
    try:
        return parse_mesh_bytes(path.read_bytes(), rel_path=str(path))
    except OSError:
        return {
            "valid": False,
            "file_bytes": 0,
            "groups": 0,
            "submeshes": 0,
            "total_triangles": 0,
            "soldier_triangles": 0,
            "vertices": 0,
            "rig": {
                "rig_family": "unparsed",
                "can_decompose": False,
                "lock_whole_mesh": True,
                "max_bone": None,
                "uses_255_sentinel": False,
                "head_bones": [],
                "weapon_bones": [],
                "body_groups": [],
                "weapon_kit_groups": [],
                "rig_warning": "os_read_error",
            },
        }


def grade_mesh_detail(soldier_triangles: int, *, missing_mesh: bool = False) -> str:
    """Assign 3D mesh detail grade (S/A/B/C) based on per-soldier LOD0 triangle density."""
    if missing_mesh or soldier_triangles <= 0:
        return "C"
    if soldier_triangles >= 3500:
        return "S"
    if soldier_triangles >= 1800:
        return "A"
    if soldier_triangles >= 1100:
        return "B"
    return "C"


def _walk_submeshes_ranges(raw: bytes) -> tuple[list[dict[str, Any]], int, int, int]:
    """Walk submeshes returning `(entries_with_byte_ranges, max_vert_idx, tail_offset, first_pos)`."""
    n = len(raw)
    if n < 80 or raw[:26] != _BOOST_MAGIC:
        return [], 0, 0, -1

    pos = -1
    for probe in range(0x34, min(0x90, n - 16)):
        l1 = struct.unpack_from("<I", raw, probe)[0]
        if 1 <= l1 <= 48 and probe + 4 + l1 + 4 < n:
            s1 = raw[probe + 4 : probe + 4 + l1]
            if _is_ascii_ident(s1):
                p2 = probe + 4 + l1
                l2 = struct.unpack_from("<I", raw, p2)[0]
                if 1 <= l2 <= 64 and p2 + 4 + l2 + 8 < n:
                    s2 = raw[p2 + 4 : p2 + 4 + l2]
                    if _is_ascii_ident(s2):
                        pos = probe
                        break
    if pos == -1:
        return [], 0, 0, -1

    first_pos = pos
    submeshes: list[dict[str, Any]] = []
    max_vert_idx = 0
    tail_offset = 0
    first = True

    while pos + 12 < n:
        sm_start = pos
        l1 = struct.unpack_from("<I", raw, pos)[0]
        if not (1 <= l1 <= 48) or pos + 4 + l1 + 4 >= n:
            break
        s1 = raw[pos + 4 : pos + 4 + l1]
        if not _is_ascii_ident(s1):
            break
        p2 = pos + 4 + l1
        l2 = struct.unpack_from("<I", raw, p2)[0]
        if not (1 <= l2 <= 64) or p2 + 4 + l2 + 4 >= n:
            break
        s2 = raw[p2 + 4 : p2 + 4 + l2]
        if not _is_ascii_ident(s2):
            break

        p3 = p2 + 4 + l2
        has_first_prefix = False
        if first and p3 + 6 <= n and raw[p3 : p3 + 2] == b"\x00\x00":
            tc_here = struct.unpack_from("<I", raw, p3)[0]
            tc_skip = struct.unpack_from("<I", raw, p3 + 2)[0]
            if (tc_here == 0 or tc_here > 80000) and 1 <= tc_skip <= 80000:
                p3 += 2
                has_first_prefix = True

        if p3 + 4 > n:
            break
        tri_count = struct.unpack_from("<I", raw, p3)[0]
        idx_end = p3 + 4 + tri_count * 6
        if tri_count > 120000 or idx_end > n:
            break

        idxs = struct.unpack_from(f"<{tri_count * 3}H", raw, p3 + 4) if tri_count > 0 else ()
        if idxs:
            m = max(idxs)
            if m > max_vert_idx:
                max_vert_idx = m

        submeshes.append({
            "group": s1.decode("ascii", errors="ignore").lower(),
            "name": s2.decode("ascii", errors="ignore"),
            "start": sm_start,
            "p3": p3,
            "has_first_prefix": has_first_prefix,
            "tri_count": tri_count,
            "indices": idxs,
            "idx_end": idx_end,
            "next_start": 0,
        })
        tail_offset = idx_end
        first = False

        found_next = False
        scan_limit = min(idx_end + 1024, n - 12)
        for scan in range(idx_end, scan_limit):
            nl1 = struct.unpack_from("<I", raw, scan)[0]
            if 1 <= nl1 <= 48 and scan + 4 + nl1 + 4 < n:
                ns1 = raw[scan + 4 : scan + 4 + nl1]
                if _is_ascii_ident(ns1) and (ns1[0] >= 65 or ns1[0] == 95):
                    np2 = scan + 4 + nl1
                    nl2 = struct.unpack_from("<I", raw, np2)[0]
                    if 1 <= nl2 <= 64 and np2 + 4 + nl2 + 4 < n:
                        ns2 = raw[np2 + 4 : np2 + 4 + nl2]
                        if _is_ascii_ident(ns2):
                            ntc = struct.unpack_from("<I", raw, np2 + 4 + nl2)[0]
                            if 1 <= ntc <= 80000 and np2 + 4 + nl2 + 4 + ntc * 6 <= n:
                                submeshes[-1]["next_start"] = scan
                                pos = scan
                                found_next = True
                                break
        if not found_next:
            break

    return submeshes, max_vert_idx, tail_offset, first_pos


def _find_soa_hits(raw: bytes, vcount: int, tail_offset: int) -> list[int]:
    """Locate the 8 `vcount` uint32 offsets in the M2TW `.mesh` SoA tail."""
    vc_bytes = struct.pack("<I", vcount)
    hits: list[int] = []
    cur = max(0, tail_offset)
    while True:
        idx = raw.find(vc_bytes, cur)
        if idx == -1:
            break
        hits.append(idx)
        cur = idx + 1
    return hits


def find_true_vcount_in_mesh(raw: bytes, *, max_scan_bytes: int = 256, max_vcount: int = 120_000) -> int:
    """Return the true SoA vertex count for a `.mesh` (supports already-merged meshes).

    Normal meshes satisfy ``vcount == max_referenced_index + 1``. Merged/stripped meshes
    may retain extra unreferenced vertices, in which case we scan the tail header right
    after the last submesh for a candidate ``uint32`` matching 8 SoA buffer hits and a
    valid UV buffer.
    """
    subs, max_v, tail, _ = _walk_submeshes_ranges(raw)
    if not subs or max_v < 0:
        raise ValueError("Invalid or empty M2TW .mesh binary")
    base_vc = max_v + 1
    if len(_find_soa_hits(raw, base_vc, tail)) >= 8 and _find_soa_buffers(raw, base_vc, tail)[1] != -1:
        return base_vc
    scan_end = min(len(raw) - 4, tail + max_scan_bytes)
    for off in range(tail, scan_end):
        cand = struct.unpack_from("<I", raw, off)[0]
        if base_vc <= cand <= max_vcount:
            if len(_find_soa_hits(raw, cand, tail)) >= 8 and _find_soa_buffers(raw, cand, tail)[1] != -1:
                return cand
    raise ValueError(f"Could not determine true SoA vcount (max_referenced_index={max_v})")


def _patch_uv_buffer(
    buf_bytes: bytes,
    vcount: int,
    overrides: dict[int, tuple[float, float]] | None,
) -> bytes:
    if not overrides:
        return buf_bytes
    ba = bytearray(buf_bytes)
    for vi, (u, v) in overrides.items():
        if 0 <= vi < vcount:
            struct.pack_into("<2f", ba, vi * 8, float(u), float(v))
    return bytes(ba)


_BOOST_GAP0_TMPL = bytes.fromhex(
    "00 00 00 00 00 00 00 00 00 0a 00 01 00 04 00 00 00 0b 00 03 00 00 00 0b 00 05 00 00 00"
)
_BOOST_GAPI_TMPL = bytes.fromhex(
    "00 00 00 00 00 0a 00 06 00 00 00 0b 00 05 00 00 00 0b 00 07 00 00 00"
)


def repair_mesh_boost_ids(raw: bytes, id_base: int | None = None) -> bytes:
    """Repair Boost binary archive `submesh_count` and object IDs in a `.mesh` file.

    Handles both vanilla (`first=79`, `id_base=2`) and donor (`first=83`, `id_base=3`)
    Boost archive layouts. Guarantees a byte-identical no-op on untouched valid meshes.
    """
    subs, _, tail, first = _walk_submeshes_ranges(raw)
    if not subs or first < 14:
        raise ValueError("Invalid .mesh binary for Boost ID repair")
    n = len(subs)
    vc = find_true_vcount_in_mesh(raw)
    hits = _find_soa_hits(raw, vc, tail)
    if len(hits) < 8:
        raise ValueError(f"Unexpected SoA buffer count ({len(hits)}) for Boost ID repair")

    base = struct.unpack_from("<I", raw, first - 4)[0] if id_base is None else int(id_base)
    out = bytearray()
    hdr = bytearray(raw[:first])
    struct.pack_into("<I", hdr, first - 14, n)
    struct.pack_into("<I", hdr, first - 4, base)
    out.extend(hdr)

    for i, sm in enumerate(subs):
        out.extend(raw[sm["start"] : sm["idx_end"]])
        if i < n - 1:
            gs = sm["idx_end"]
            ge = sm["next_start"]
            gl = ge - gs
            if i == 0:
                g = bytearray(raw[gs:ge]) if gl == 29 else bytearray(_BOOST_GAP0_TMPL)
                if gl != 29 and gl >= 4:
                    g[:4] = raw[gs : gs + 4]
                struct.pack_into("<I", g, 13, base + 1)
                struct.pack_into("<I", g, 19, base)
                struct.pack_into("<I", g, 25, base + 2)
            else:
                g = bytearray(raw[gs:ge]) if gl == 23 else bytearray(_BOOST_GAPI_TMPL)
                if gl != 23 and gl >= 4:
                    g[:4] = raw[gs : gs + 4]
                struct.pack_into("<I", g, 7, base + 2 * i + 1)
                struct.pack_into("<I", g, 13, base + 2 * i)
                struct.pack_into("<I", g, 19, base + 2 * i + 2)
            out.extend(g)

    et = bytearray(raw[tail : hits[0]])
    if len(et) != 31:
        raise ValueError(f"Unexpected end_trailer length ({len(et)}) in .mesh")
    struct.pack_into("<I", et, 7, base + 2 * n - 1)
    struct.pack_into("<I", et, 13, base + 2 * n - 2)
    struct.pack_into("<I", et, 21, base + 2 * n)
    struct.pack_into("<I", et, 27, base - 1)
    out.extend(et)

    rest = bytearray(raw[hits[0] :])
    off0 = hits[0]
    strides = (0, 8, 8, 12, 4, 4, 4, 4)

    def gap_off(k: int) -> int:
        return hits[k] + 4 + (0 if k == 0 else vc * strides[k]) - off0

    g0 = gap_off(0)
    struct.pack_into("<I", rest, g0 + 12, base + 2 * n + 1)
    g1 = gap_off(1)
    struct.pack_into("<I", rest, g1 + 8, base + 2 * n + 2)
    struct.pack_into("<I", rest, g1 + 14, base + 2 * n + 1)
    struct.pack_into("<I", rest, g1 + 20, base + 2 * n + 3)
    g2 = gap_off(2)
    struct.pack_into("<I", rest, g2 + 6, base + 2 * n + 4)
    struct.pack_into("<I", rest, g2 + 12, base + 2 * n + 3)
    struct.pack_into("<I", rest, g2 + 28, base + 2 * n + 5)
    g3 = gap_off(3)
    struct.pack_into("<I", rest, g3 + 8, base + 2 * n + 6)
    struct.pack_into("<I", rest, g3 + 14, base + 2 * n + 5)
    struct.pack_into("<I", rest, g3 + 30, base + 2 * n + 7)
    g4 = gap_off(4)
    struct.pack_into("<I", rest, g4 + 8, base + 2 * n + 8)
    struct.pack_into("<I", rest, g4 + 14, base + 2 * n + 7)
    struct.pack_into("<I", rest, g4 + 20, base + 2 * n + 9)
    g5 = gap_off(5)
    struct.pack_into("<I", rest, g5 + 6, base + 2 * n + 10)
    struct.pack_into("<I", rest, g5 + 12, base + 2 * n + 9)
    struct.pack_into("<I", rest, g5 + 18, base + 2 * n + 11)
    g6 = gap_off(6)
    struct.pack_into("<I", rest, g6 + 6, base + 2 * n + 12)
    struct.pack_into("<I", rest, g6 + 12, base + 2 * n + 11)
    struct.pack_into("<I", rest, g6 + 18, base + 2 * n + 13)
    g7 = gap_off(7)
    struct.pack_into("<I", rest, g7 + 6, base + 2 * n + 14)
    struct.pack_into("<I", rest, g7 + 12, base + 2 * n + 13)

    t7 = bytes(rest[g7:])
    p_03 = t7.index(b"\x03\x00\x01\x00")
    struct.pack_into("<I", rest, g7 + p_03 + 4, base + 2 * n + 15)
    p_27 = t7.index(b"\x27\x00\x01\x04", p_03)
    struct.pack_into("<I", rest, g7 + p_27 + 4, base + 2 * n + 16)
    p_26 = t7.index(b"\x26\x00\x01\x00", p_27)
    struct.pack_into("<I", rest, g7 + p_26 + 4, base + 2 * n + 17)
    struct.pack_into("<I", rest, g7 + p_26 + 10, base + 2 * n + 16)
    out.extend(rest)
    return bytes(out)


def merge_mesh_bytes(
    body_raw: bytes,
    attach_raw: bytes,
    *,
    attach_groups: tuple[str, ...] = ("primaryactive0", "primaryactive1", "shield"),
    attach_names: tuple[str, ...] = (),
    replace_weapon_groups: bool = True,
    strip_groups_a: tuple[str, ...] = (),
    uv_a_override: dict[int, tuple[float, float]] | None = None,
    uv_b_override: dict[int, tuple[float, float]] | None = None,
) -> bytes:
    """Merge selected submeshes from ``attach_raw`` onto ``body_raw`` in Boost binary `.mesh` format.

    Optionally filters ``attach_raw`` submeshes by ``attach_names``, strips ``strip_groups_a``
    from ``body_raw`` (e.g., old head/helmet/feathers), and patches vertex UVs in the SoA UV
    buffer using ``uv_a_override`` / ``uv_b_override``. Automatically handles already-merged
    meshes whose true SoA ``vcount`` exceeds ``max_referenced_index + 1``, preserves the body
    Boost ``id_base``, uses the 23-byte inter-submesh trailer for ``i >= 1``, and repairs all
    Boost object IDs across submeshes, ``end_trailer``, SoA gaps, and footer.
    """
    subs_a, _, tail_a, first_a = _walk_submeshes_ranges(body_raw)
    subs_b, _, tail_b, _ = _walk_submeshes_ranges(attach_raw)
    if not subs_a or not subs_b or first_a < 14:
        raise ValueError("Invalid body or attach .mesh binary")

    vcount_a = find_true_vcount_in_mesh(body_raw)
    vcount_b = find_true_vcount_in_mesh(attach_raw)
    hits_a = _find_soa_hits(body_raw, vcount_a, tail_a)
    hits_b = _find_soa_hits(attach_raw, vcount_b, tail_b)
    if len(hits_a) < 8 or len(hits_b) < 8:
        raise ValueError(f"Unexpected SoA buffer count (body={len(hits_a)}, attach={len(hits_b)})")

    _, uv_off_a = _find_soa_buffers(body_raw, vcount_a, tail_a)
    _, uv_off_b = _find_soa_buffers(attach_raw, vcount_b, tail_b)
    uv_hit_a = uv_off_a - 4
    uv_hit_b = uv_off_b - 4

    wanted_groups = {g.lower() for g in attach_groups}
    wanted_names = {n.lower() for n in attach_names}
    strip_a_set = {g.lower() for g in strip_groups_a}
    added_b = [
        sm for sm in subs_b
        if sm["group"].lower() in wanted_groups
        and (not wanted_names or sm["name"].lower() in wanted_names)
    ]
    if not added_b:
        raise ValueError(f"No matching attach submeshes in attach .mesh for groups={attach_groups}")

    added_groups = {sm["group"].lower() for sm in added_b}
    kept_a = [
        sm for sm in subs_a
        if sm["group"].lower() not in strip_a_set
        and not (replace_weapon_groups and sm["group"].lower() in added_groups and sm["group"].lower() != "body")
    ]
    if not kept_a:
        kept_a = [subs_a[0]]

    # Preserve body archive's Boost id_base (2 for first=79, 3 for first=83)
    id_base_a = struct.unpack_from("<I", body_raw, first_a - 4)[0]

    # Canonical 23-byte inter-submesh Boost trailer (never reuse sub[0]'s 29-byte class header!)
    inter_trailer = _BOOST_GAPI_TMPL
    for src_raw, src_subs in ((body_raw, subs_a), (attach_raw, subs_b)):
        if len(src_subs) >= 3 and (src_subs[1]["next_start"] - src_subs[1]["idx_end"]) == 23:
            inter_trailer = src_raw[src_subs[1]["idx_end"] : src_subs[1]["next_start"]]
            break
    end_trailer = body_raw[tail_a : hits_a[0]]

    out = bytearray()
    # Header up to first submesh: write submesh_count at first_a - 14 and preserve id_base at first_a - 4
    out.extend(body_raw[:first_a])
    struct.pack_into("<I", out, first_a - 14, len(kept_a) + len(added_b))
    struct.pack_into("<I", out, first_a - 4, id_base_a)

    merged_list: list[tuple[str, bytes, dict[str, Any]]] = (
        [("A", body_raw, sm) for sm in kept_a] + [("B", attach_raw, sm) for sm in added_b]
    )
    for m_idx, (src_tag, src_raw, sm) in enumerate(merged_list):
        is_last = m_idx == len(merged_list) - 1
        if src_tag == "A":
            head_end = sm["idx_end"]
            out.extend(src_raw[sm["start"] : head_end])
        else:
            hdr_end = sm["p3"]
            if sm["has_first_prefix"] and m_idx > 0:
                hdr_end -= 2
            out.extend(src_raw[sm["start"] : hdr_end])
            out.extend(struct.pack("<I", sm["tri_count"]))
            if sm["tri_count"] > 0:
                shifted = [idx + vcount_a for idx in sm["indices"]]
                out.extend(struct.pack(f"<{len(shifted)}H", *shifted))

        if is_last:
            out.extend(end_trailer)
        else:
            gl = sm["next_start"] - sm["idx_end"]
            if m_idx == 0 and gl == 29:
                out.extend(src_raw[sm["idx_end"] : sm["next_start"]])
            elif m_idx > 0 and gl == 23:
                out.extend(src_raw[sm["idx_end"] : sm["next_start"]])
            else:
                out.extend(_BOOST_GAP0_TMPL if m_idx == 0 else inter_trailer)

    # Merge SoA tail buffers: hit 0 is scalar vcount, hits 1..7 are vertex arrays
    vcount_new = vcount_a + vcount_b
    out.extend(struct.pack("<I", vcount_new))
    out.extend(body_raw[hits_a[0] + 4 : hits_a[1]])

    strides = (8, 8, 12, 4, 4, 4, 4)
    for k, stride in enumerate(strides, start=1):
        ha = hits_a[k]
        hb = hits_b[k]
        next_a = hits_a[k + 1] if k + 1 < len(hits_a) else len(body_raw)
        va_bytes = vcount_a * stride
        vb_bytes = vcount_b * stride
        seg_a = body_raw[ha + 4 : ha + 4 + va_bytes]
        seg_b = attach_raw[hb + 4 : hb + 4 + vb_bytes]
        if stride == 8 and ha == uv_hit_a and uv_a_override:
            seg_a = _patch_uv_buffer(seg_a, vcount_a, uv_a_override)
        if stride == 8 and hb == uv_hit_b and uv_b_override:
            seg_b = _patch_uv_buffer(seg_b, vcount_b, uv_b_override)
        out.extend(struct.pack("<I", vcount_new))
        out.extend(seg_a)
        out.extend(seg_b)
        out.extend(body_raw[ha + 4 + va_bytes : next_a])

    return repair_mesh_boost_ids(bytes(out), id_base=id_base_a)


_SOA_STRIDES: tuple[int, ...] = (8, 8, 12, 4, 4, 4, 4)


def _read_mesh_soa(raw: bytes) -> tuple[list[dict[str, Any]], int, int, int, list[int], list[bytearray], int, int]:
    subs, _, tail, first = _walk_submeshes_ranges(raw)
    if not subs or first < 14:
        raise ValueError("Invalid .mesh binary")
    vc = find_true_vcount_in_mesh(raw)
    hits = _find_soa_hits(raw, vc, tail)
    if len(hits) < 8:
        raise ValueError(f"Unexpected SoA buffer count ({len(hits)})")
    pos_off, uv_off = _find_soa_buffers(raw, vc, tail)
    bufs = [bytearray(raw[hits[k] + 4 : hits[k] + 4 + vc * st]) for k, st in enumerate(_SOA_STRIDES, start=1)]
    data_offs = [hits[k] + 4 for k in range(1, 8)]
    pos_k = data_offs.index(pos_off) if (pos_off in data_offs and _SOA_STRIDES[data_offs.index(pos_off)] == 12) else 2
    uv_k = data_offs.index(uv_off) if (uv_off in data_offs and _SOA_STRIDES[data_offs.index(uv_off)] == 8) else 0
    return subs, tail, first, vc, hits, bufs, pos_k, uv_k


def _compact_soa_vertices(bufs: list[bytearray], used_sorted: list[int]) -> tuple[list[bytearray], dict[int, int]]:
    old_to_new = {old: new for new, old in enumerate(used_sorted)}
    new_bufs: list[bytearray] = []
    for buf, st in zip(bufs, _SOA_STRIDES):
        nb = bytearray()
        for old in used_sorted:
            nb.extend(buf[old * st : (old + 1) * st])
        new_bufs.append(nb)
    return new_bufs, old_to_new


def _encode_submesh_block(group: str, name: str, flat_indices: list[int]) -> bytes:
    gb, nb = group.encode("ascii"), name.encode("ascii")
    out = bytearray()
    out.extend(struct.pack("<I", len(gb)) + gb)
    out.extend(struct.pack("<I", len(nb)) + nb)
    out.extend(struct.pack("<I", len(flat_indices) // 3))
    if flat_indices:
        out.extend(struct.pack(f"<{len(flat_indices)}H", *flat_indices))
    return bytes(out)


def swap_mesh_head_and_weapons(
    body_raw: bytes,
    head_raw: bytes,
    *,
    head_groups: tuple[str, ...] = ("head", "helmet"),
    head_names: tuple[str, ...] = (),
    head_dy: float = 0.0,
    strip_groups_a: tuple[str, ...] = ("head", "attachments1"),
    weapon_raw: bytes | None = None,
    weapon_groups: tuple[str, ...] = ("sword", "primaryactive0"),
    weapon_names: tuple[str, ...] = (),
    weapon_target_group: str = "primaryactive0",
    strip_weapon_groups_a: tuple[str, ...] = ("primaryactive0", "primaryactive1"),
    att_u_slot: tuple[float, float] = (0.5, 1.0),
) -> bytes:
    """Cross-format head & weapon swap aligned to M2TW composed `[body | attSet]` UV space.

    - Body submeshes (`body_raw`) are mapped into the left half of the body texture (`u ∈ [0.00, 0.25]`).
    - Grafted head submeshes (`head_raw`) are compacted, vertically shifted by `head_dy`,
      and mapped into the right half of the body texture (`u ∈ [0.25, 0.50]`).
    - Optional weapon submeshes (`weapon_raw`) and kept `secondaryactive*` submeshes are mapped
      into `att_u_slot` inside the composed attachment half (`u ∈ [0.50, 1.00]`).
    - Repairs `submesh_count` (`first-14`), preserves `body_raw` Boost `id_base` (`first-4`),
      uses the canonical 23-byte inter-submesh trailer for `i >= 1`, and renumbers all Boost IDs.
    """
    subs_a, tail_a, first_a, vc_a, hits_a, bufs_a, _, uv_k_a = _read_mesh_soa(body_raw)
    subs_h, _, _, _, _, bufs_h, pos_k_h, uv_k_h = _read_mesh_soa(head_raw)

    strip_set = {g.lower() for g in strip_groups_a}
    if weapon_raw is not None:
        strip_set.update(g.lower() for g in strip_weapon_groups_a)
    kept_a = [sm for sm in subs_a if sm["group"].lower() not in strip_set]
    if not kept_a:
        raise ValueError("All body submeshes were stripped; aborting swap")

    # Remap body vertices -> [0.00, 0.25]; secondaryactive* -> att_u_slot
    att_lo, att_hi = att_u_slot
    att_scale = att_hi - att_lo
    sec_vs: set[int] = set()
    body_vs: set[int] = set()
    for sm in kept_a:
        if sm["group"].lower() in ("secondaryactive0", "secondaryactive1"):
            sec_vs.update(sm["indices"])
        else:
            body_vs.update(sm["indices"])
    for v in body_vs:
        u, vv = struct.unpack_from("<2f", bufs_a[uv_k_a], v * 8)
        struct.pack_into("<2f", bufs_a[uv_k_a], v * 8, u * 0.5, vv)
    for v in sec_vs:
        u, vv = struct.unpack_from("<2f", bufs_a[uv_k_a], v * 8)
        struct.pack_into("<2f", bufs_a[uv_k_a], v * 8, att_lo + (u - 0.5) * att_scale, vv)

    # Compact head donor submeshes & remap u ∈ [0.00, 0.50] -> [0.25, 0.50]
    h_groups = {g.lower() for g in head_groups}
    h_names = {n.lower() for n in head_names}
    head_sms = [
        sm for sm in subs_h
        if sm["group"].lower() in h_groups
        and (not h_names or sm["name"].lower() in h_names)
    ]
    if not head_sms:
        raise ValueError(f"No matching head submeshes in head_raw for groups={head_groups}, names={head_names}")
    h_used = sorted({v for sm in head_sms for v in sm["indices"]})
    h_bufs, h_map = _compact_soa_vertices(bufs_h, h_used)
    for v in range(len(h_used)):
        if head_dy != 0.0:
            x, y, z = struct.unpack_from("<3f", h_bufs[pos_k_h], v * 12)
            struct.pack_into("<3f", h_bufs[pos_k_h], v * 12, x, y + head_dy, z)
        u, vv = struct.unpack_from("<2f", h_bufs[uv_k_h], v * 8)
        struct.pack_into("<2f", h_bufs[uv_k_h], v * 8, 0.25 + u * 0.5, vv)

    # Optional weapon donor submeshes
    w_sms: list[dict[str, Any]] = []
    w_bufs: list[bytearray] | None = None
    w_map: dict[int, int] = {}
    w_used_len = 0
    if weapon_raw is not None:
        subs_w, _, _, _, _, bufs_w, _, uv_k_w = _read_mesh_soa(weapon_raw)
        w_grp_set = {g.lower() for g in weapon_groups}
        w_name_set = {n.lower() for n in weapon_names}
        w_sms = [
            sm for sm in subs_w
            if sm["group"].lower() in w_grp_set
            and (not w_name_set or sm["name"].lower() in w_name_set)
        ]
        if not w_sms:
            raise ValueError(f"No matching weapon submeshes in weapon_raw for groups={weapon_groups}, names={weapon_names}")
        w_used = sorted({v for sm in w_sms for v in sm["indices"]})
        w_bufs, w_map = _compact_soa_vertices(bufs_w, w_used)
        w_used_len = len(w_used)
        for v in range(w_used_len):
            u, vv = struct.unpack_from("<2f", w_bufs[uv_k_w], v * 8)
            struct.pack_into("<2f", w_bufs[uv_k_w], v * 8, att_lo + (u - 0.5) * att_scale, vv)

    v_new = vc_a + len(h_used) + w_used_len
    if v_new > 65535:
        raise ValueError(f"Merged vertex count {v_new} exceeds uint16 limit (65535)")

    id_base = struct.unpack_from("<I", body_raw, first_a - 4)[0]
    sub_blobs = [body_raw[sm["start"] : sm["idx_end"]] for sm in kept_a]
    for sm in head_sms:
        sub_blobs.append(_encode_submesh_block(sm["group"], sm["name"], [h_map[v] + vc_a for v in sm["indices"]]))
    if w_sms:
        w_base = vc_a + len(h_used)
        for sm in w_sms:
            sub_blobs.append(_encode_submesh_block(weapon_target_group, sm["name"], [w_map[v] + w_base for v in sm["indices"]]))

    n_total = len(sub_blobs)
    out = bytearray(body_raw[:first_a])
    struct.pack_into("<I", out, first_a - 14, n_total)
    struct.pack_into("<I", out, first_a - 4, id_base)
    for i, sb in enumerate(sub_blobs):
        out.extend(sb)
        if i < n_total - 1:
            out.extend(_BOOST_GAP0_TMPL if i == 0 else _BOOST_GAPI_TMPL)
    out.extend(body_raw[tail_a : hits_a[0]])
    out.extend(struct.pack("<I", v_new))
    out.extend(body_raw[hits_a[0] + 4 : hits_a[1]])
    for k, st in enumerate(_SOA_STRIDES, start=1):
        ha = hits_a[k]
        next_a = hits_a[k + 1] if k + 1 < len(hits_a) else len(body_raw)
        out.extend(struct.pack("<I", v_new))
        out.extend(bufs_a[k - 1])
        out.extend(h_bufs[k - 1])
        if w_bufs is not None:
            out.extend(w_bufs[k - 1])
        out.extend(body_raw[ha + 4 + vc_a * st : next_a])

    return repair_mesh_boost_ids(bytes(out), id_base=id_base)
