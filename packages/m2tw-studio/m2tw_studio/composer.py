"""Asset Composer: split `.mesh` into body + weapon/cosmetic parts, auto-atlas AttachmentSet textures,
remap UVs at 1:1 native pixel resolution, and reassemble into valid M2TW `.mesh` + `.texture` payloads.
"""

from __future__ import annotations

import hashlib
import math
import struct
from typing import Any

from PIL import Image

from m2tw_mesh.mesh import (
    _BOOST_MAGIC,
    _find_soa_buffers,
    _locate_bone_indices_offset,
    _walk_submeshes,
    classify_mesh_rig_bytes,
    classify_submesh_role,
)
from m2tw_atlas.reskin import decode_texture_bytes, encode_image_to_m2tw_texture


def _locate_weight_offset(raw: bytes, vcount: int, tail_off: int, pos_off: int, uv_off: int) -> int:
    vc_bytes = struct.pack("<I", vcount)
    cur = tail_off
    while cur < pos_off:
        idx = raw.find(vc_bytes, cur, pos_off)
        if idx == -1:
            break
        base = idx + 4
        if base != uv_off and base + vcount * 8 <= pos_off:
            ok = True
            for vi in range(min(50, vcount)):
                w0, w1 = struct.unpack_from("<2f", raw, base + vi * 8)
                if not (-0.01 <= w0 <= 1.01 and -0.01 <= w1 <= 1.01 and abs(w0 + w1 - 1.0) < 0.05):
                    ok = False
                    break
            if ok:
                return base
        cur = idx + 1
    return -1


def _compact_submeshes(
    raw: bytes,
    offs: dict[str, int],
    submeshes: list[dict[str, Any]],
) -> dict[str, Any]:
    """Extract a self-contained part dict with compacted vertex buffers and remapped indices."""
    old_to_new: dict[int, int] = {}
    new_to_old: list[int] = []
    remapped_sms: list[dict[str, Any]] = []

    for sm in submeshes:
        new_idxs: list[int] = []
        for ov in sm["indices"]:
            nv = old_to_new.get(ov)
            if nv is None:
                nv = len(new_to_old)
                old_to_new[ov] = nv
                new_to_old.append(ov)
            new_idxs.append(nv)
        remapped_sms.append({
            "group": sm["group"],
            "name": sm["name"],
            "tri_count": sm["tri_count"],
            "indices": tuple(new_idxs),
        })

    pos_buf = bytearray()
    uv_buf = bytearray()
    w_buf = bytearray()
    b_buf = bytearray()
    for ov in new_to_old:
        pos_buf.extend(raw[offs["pos"] + ov * 12 : offs["pos"] + (ov + 1) * 12])
        uv_buf.extend(raw[offs["uv"] + ov * 8 : offs["uv"] + (ov + 1) * 8])
        w_buf.extend(raw[offs["weight"] + ov * 8 : offs["weight"] + (ov + 1) * 8])
        b_buf.extend(raw[offs["bone"] + ov * 4 : offs["bone"] + (ov + 1) * 4])

    return {
        "vcount": len(new_to_old),
        "submeshes": remapped_sms,
        "pos": bytes(pos_buf),
        "uv": bytes(uv_buf),
        "weight": bytes(w_buf),
        "bone": bytes(b_buf),
    }


def extract_mesh_parts(
    raw: bytes,
    *,
    rel_path: str = "",
    strip_cosmetic: bool = False,
) -> dict[str, Any]:
    """Split a decomposable M2TW `.mesh` into `body`, `weapon_kits`, and optional `cosmetic_attachments`."""
    parsed = _walk_submeshes(raw)
    submeshes, max_v, tail_off = parsed
    rig = classify_mesh_rig_bytes(raw, rel_path=rel_path, parsed_submeshes=parsed)
    if not rig.get("can_decompose"):
        raise ValueError(f"Mesh is locked for decomposition: {rig.get('rig_family')} ({rig.get('rig_warning')})")

    vcount = max_v + 1
    pos_off, uv_off = _find_soa_buffers(raw, vcount, tail_off)
    bone_off = _locate_bone_indices_offset(raw, vcount, pos_off)
    weight_off = _locate_weight_offset(raw, vcount, tail_off, pos_off, uv_off) if pos_off != -1 and uv_off != -1 else -1
    if -1 in (pos_off, uv_off, bone_off, weight_off):
        raise ValueError("Could not locate full SoA vertex buffers (pos, uv, weight, bone) in .mesh")

    offs = {"pos": pos_off, "uv": uv_off, "weight": weight_off, "bone": bone_off}
    bdata = raw[bone_off : bone_off + vcount * 4]
    b1s, b2s = bdata[1::4], bdata[2::4]

    body_sms: list[dict[str, Any]] = []
    weapon_sms: list[dict[str, Any]] = []
    cosmetic_sms: list[dict[str, Any]] = []

    for sm in submeshes:
        bones_used = {b for v in set(sm["indices"]) for b in (b1s[v], b2s[v]) if b != 255}
        role_info = classify_submesh_role(sm["group"], sm["name"], tri_count=sm["tri_count"], bones_used=bones_used)
        role = role_info["role"]
        if role == "weapon_kit":
            weapon_sms.append(sm)
        elif role == "cosmetic_attachment" and strip_cosmetic:
            cosmetic_sms.append(sm)
        else:
            body_sms.append(sm)

    return {
        "rig": rig,
        "body": _compact_submeshes(raw, offs, body_sms) if body_sms else None,
        "weapon_kits": [_compact_submeshes(raw, offs, [sm]) for sm in weapon_sms],
        "cosmetic_attachments": [_compact_submeshes(raw, offs, [sm]) for sm in cosmetic_sms],
    }


def can_split_mesh_bytes(
    raw: bytes,
    *,
    rel_path: str = "",
    strip_cosmetic: bool = False,
) -> dict[str, Any]:
    """Validate whether a `.mesh` binary can be safely split into body + detachable parts."""
    if not raw or not raw.startswith(_BOOST_MAGIC):
        return {"splittable": False, "reason": "invalid_boost_magic"}

    parsed = _walk_submeshes(raw)
    submeshes, max_v, tail_off = parsed
    if not submeshes or max_v < 0:
        return {"splittable": False, "reason": "no_submeshes"}

    rig = classify_mesh_rig_bytes(raw, rel_path=rel_path, parsed_submeshes=parsed)
    if not rig.get("can_decompose"):
        return {
            "splittable": False,
            "reason": f"rig_locked:{rig.get('rig_family') or 'unknown'}",
        }

    vcount = max_v + 1
    pos_off, uv_off = _find_soa_buffers(raw, vcount, tail_off)
    bone_off = _locate_bone_indices_offset(raw, vcount, pos_off)
    weight_off = (
        _locate_weight_offset(raw, vcount, tail_off, pos_off, uv_off)
        if pos_off != -1 and uv_off != -1
        else -1
    )
    if -1 in (pos_off, uv_off, bone_off, weight_off):
        return {"splittable": False, "reason": "missing_soa_buffers"}

    bdata = raw[bone_off : bone_off + vcount * 4]
    b1s, b2s = bdata[1::4], bdata[2::4]
    body_count = 0
    weapon_count = 0
    for sm in submeshes:
        idxs = sm.get("indices") or ()
        if not idxs or (len(idxs) % 3) != 0:
            return {"splittable": False, "reason": f"invalid_triangle_indices:{sm.get('name', '')}"}
        if any(i < 0 or i >= vcount for i in idxs):
            return {"splittable": False, "reason": f"index_out_of_bounds:{sm.get('name', '')}"}
        bones_used = {b for v in set(idxs) for b in (b1s[v], b2s[v]) if b != 255}
        role = classify_submesh_role(
            sm["group"], sm["name"], tri_count=sm["tri_count"], bones_used=bones_used
        )["role"]
        if role == "weapon_kit":
            weapon_count += 1
        elif role == "cosmetic_attachment" and strip_cosmetic:
            pass
        else:
            body_count += 1

    if body_count == 0:
        return {"splittable": False, "reason": "no_body_submeshes"}

    return {
        "splittable": True,
        "reason": "ok",
        "vcount": vcount,
        "body_submeshes": body_count,
        "weapon_kit_submeshes": weapon_count,
    }


def compute_part_sha256(part: dict[str, Any]) -> str:
    """Compute a deterministic SHA-256 over a compacted part's geometry, skinning, and submesh topology."""
    h = hashlib.sha256()
    h.update(struct.pack("<I", int(part["vcount"])))
    sms = sorted(
        part["submeshes"],
        key=lambda sm: (str(sm["group"]), str(sm["name"]), len(sm["indices"])),
    )
    h.update(struct.pack("<I", len(sms)))
    for sm in sms:
        g_b = str(sm["group"]).encode("utf-8")
        n_b = str(sm["name"]).encode("utf-8")
        idxs = sm["indices"]
        h.update(struct.pack("<II", len(g_b), len(n_b)))
        h.update(g_b)
        h.update(n_b)
        h.update(struct.pack(f"<I{len(idxs)}I", len(idxs), *idxs))
    for key in ("pos", "uv", "weight", "bone"):
        buf = part[key]
        h.update(struct.pack("<I", len(buf)))
        h.update(buf)
    return h.hexdigest()


def split_and_hash_mesh_bytes(
    raw: bytes,
    *,
    rel_path: str = "",
    strip_cosmetic: bool = False,
) -> dict[str, Any]:
    """Check splittability first; if safe, split into body/attachments and compute canonical SHA-256s."""
    check = can_split_mesh_bytes(raw, rel_path=rel_path, strip_cosmetic=strip_cosmetic)
    if not check["splittable"]:
        return {
            "splittable": False,
            "reason": check["reason"],
            "body_sha256": None,
            "weapon_kit_sha256s": [],
            "cosmetic_sha256s": [],
        }

    parts = extract_mesh_parts(raw, rel_path=rel_path, strip_cosmetic=strip_cosmetic)
    body = parts.get("body")
    body_sha = compute_part_sha256(body) if body else None
    wk_shas = [
        {
            "group": wk["submeshes"][0]["group"],
            "name": wk["submeshes"][0]["name"],
            "sha256": compute_part_sha256(wk),
        }
        for wk in (parts.get("weapon_kits") or [])
    ]
    cos_shas = [
        {
            "group": cs["submeshes"][0]["group"],
            "name": cs["submeshes"][0]["name"],
            "sha256": compute_part_sha256(cs),
        }
        for cs in (parts.get("cosmetic_attachments") or [])
    ]
    return {
        "splittable": True,
        "reason": "ok",
        "body_sha256": body_sha,
        "weapon_kit_sha256s": wk_shas,
        "cosmetic_sha256s": cos_shas,
        "parts": parts,
    }


def atlas_parts_and_remap_uvs(
    part_specs: list[dict[str, Any]],
    *,
    atlas_size: int = 1024,
    padding: int = 4,
) -> dict[str, Any]:
    """Crop each part's 1:1 UV box, pack into an `atlas_size`x`atlas_size` M2TW `.texture`, and remap UVs.

    Each item in `part_specs` must contain `part` (dict from `extract_mesh_parts`) and `texture_bytes`
    (raw `.texture`/`.dds`/`.png`), plus optional `normal_bytes`.
    """
    if not part_specs:
        raise ValueError("part_specs must not be empty")

    crops: list[dict[str, Any]] = []
    hdr48_ref: bytes | None = None
    norm_hdr48_ref: bytes | None = None
    has_any_normal = any(spec.get("normal_bytes") for spec in part_specs)

    for idx, spec in enumerate(part_specs):
        part = spec["part"]
        vc = part["vcount"]
        uv_raw = struct.unpack_from(f"<{vc * 2}f", part["uv"], 0)
        us = [uv_raw[i * 2] for i in range(vc)]
        vs = [uv_raw[i * 2 + 1] for i in range(vc)]
        if (max(us) - min(us) > 1.05) or (max(vs) - min(vs) > 1.05):
            raise ValueError(f"Part {idx} uses tiled UVs (>1.05 span) and cannot be cropped into an atlas")

        img, hdr = decode_texture_bytes(spec["texture_bytes"])
        if hdr48_ref is None and hdr is not None:
            hdr48_ref = hdr

        norm_img = None
        if spec.get("normal_bytes"):
            norm_img, nhdr = decode_texture_bytes(spec["normal_bytes"])
            if norm_hdr48_ref is None and nhdr is not None:
                norm_hdr48_ref = nhdr

        w, h = img.size
        u_scale = float(spec.get("uv_u_scale", 1.0))
        u_offset = float(spec.get("uv_u_offset", 0.0))
        if u_scale != 1.0 or u_offset != 0.0:
            u_mod = [max(0.0, min(1.0, u * u_scale + u_offset)) for u in us]
        else:
            u_mod = [u % 1.0 for u in us]
        v_mod = [v % 1.0 for v in vs]
        x0 = max(0, int(math.floor(min(u_mod) * (w - 1))) - padding)
        y0 = max(0, int(math.floor(min(v_mod) * (h - 1))) - padding)
        x1 = min(w - 1, int(math.ceil(max(u_mod) * (w - 1))) + padding)
        y1 = min(h - 1, int(math.ceil(max(v_mod) * (h - 1))) + padding)
        cw, ch = x1 - x0 + 1, y1 - y0 + 1

        crops.append({
            "part": part,
            "src_size": (w, h),
            "src_xy": (x0, y0),
            "crop_size": (cw, ch),
            "uv_u_scale": u_scale,
            "uv_u_offset": u_offset,
            "diff_crop": img.crop((x0, y0, x1 + 1, y1 + 1)),
            "norm_crop": norm_img.crop((x0, y0, x1 + 1, y1 + 1)) if norm_img else None,
        })

    # Simple shelf bin-packing
    atlas_diff = Image.new("RGBA", (atlas_size, atlas_size), (0, 0, 0, 0))
    atlas_norm = Image.new("RGBA", (atlas_size, atlas_size), (128, 128, 255, 255)) if has_any_normal else None

    cur_x = cur_y = row_h = 0
    gap = padding * 2
    remapped_parts: list[dict[str, Any]] = []
    placements: list[dict[str, Any]] = []

    for c in crops:
        cw, ch = c["crop_size"]
        if cur_x + cw > atlas_size:
            cur_x = 0
            cur_y += row_h + gap
            row_h = 0
        if cur_y + ch > atlas_size or cw > atlas_size:
            raise ValueError(f"Crops exceed {atlas_size}x{atlas_size} atlas capacity")

        dx, dy = cur_x, cur_y
        atlas_diff.paste(c["diff_crop"], (dx, dy))
        if atlas_norm is not None and c["norm_crop"] is not None:
            atlas_norm.paste(c["norm_crop"], (dx, dy))

        part = c["part"]
        vc = part["vcount"]
        sw, sh = c["src_size"]
        sx, sy = c["src_xy"]
        u_scale = c["uv_u_scale"]
        u_offset = c["uv_u_offset"]
        uv_raw = struct.unpack_from(f"<{vc * 2}f", part["uv"], 0)
        new_uv = bytearray()
        for vi in range(vc):
            u_raw = uv_raw[vi * 2]
            u_x = max(0.0, min(1.0, u_raw * u_scale + u_offset)) if (u_scale != 1.0 or u_offset != 0.0) else (u_raw % 1.0)
            nu = (u_x * (sw - 1) - sx + dx) / (atlas_size - 1)
            nv = ((uv_raw[vi * 2 + 1] % 1.0) * (sh - 1) - sy + dy) / (atlas_size - 1)
            new_uv.extend(struct.pack("<2f", nu, nv))

        remapped_parts.append({**part, "uv": bytes(new_uv)})
        placements.append({"src_xy": [sx, sy], "dst_xy": [dx, dy], "size": [cw, ch]})
        cur_x += cw + gap
        row_h = max(row_h, ch)

    return {
        "atlas_texture_bytes": encode_image_to_m2tw_texture(atlas_diff, header_48=hdr48_ref),
        "atlas_normal_bytes": encode_image_to_m2tw_texture(atlas_norm, header_48=norm_hdr48_ref) if atlas_norm else None,
        "remapped_parts": remapped_parts,
        "placements": placements,
    }


def reassemble_mesh_parts(parts: list[dict[str, Any]]) -> dict[str, Any]:
    """Merge body and weapon/cosmetic parts into a unified vertex buffer and submesh list."""
    pos_buf = bytearray()
    uv_buf = bytearray()
    w_buf = bytearray()
    b_buf = bytearray()
    merged_sms: list[dict[str, Any]] = []
    v_offset = 0

    for part in parts:
        if part is None:
            continue
        pos_buf.extend(part["pos"])
        uv_buf.extend(part["uv"])
        w_buf.extend(part["weight"])
        b_buf.extend(part["bone"])
        for sm in part["submeshes"]:
            merged_sms.append({
                "group": sm["group"],
                "name": sm["name"],
                "tri_count": sm["tri_count"],
                "indices": tuple(i + v_offset for i in sm["indices"]),
            })
        v_offset += part["vcount"]

    return {
        "vcount": v_offset,
        "submeshes": merged_sms,
        "pos": bytes(pos_buf),
        "uv": bytes(uv_buf),
        "weight": bytes(w_buf),
        "bone": bytes(b_buf),
    }


def build_m2tw_mesh_bytes(reassembled: dict[str, Any]) -> bytes:
    """Serialize a reassembled mesh dict into a Boost-binary `.mesh` readable by M2TW & `mesh.py`."""
    hdr = _BOOST_MAGIC + b"\x03\x04\x04\x04\x08" + (b"\x00" * 52)
    out = bytearray(hdr)

    for sm in reassembled["submeshes"]:
        gb = sm["group"].encode("ascii")
        nb = sm["name"].encode("ascii")
        out.extend(struct.pack("<I", len(gb)) + gb)
        out.extend(struct.pack("<I", len(nb)) + nb)
        out.extend(struct.pack("<I", sm["tri_count"]))
        if sm["indices"]:
            out.extend(struct.pack(f"<{len(sm['indices'])}H", *sm["indices"]))

    vc = reassembled["vcount"]
    vc_bytes = struct.pack("<I", vc)
    out.extend(vc_bytes + reassembled["uv"])
    out.extend(vc_bytes + reassembled["weight"])
    out.extend(vc_bytes + reassembled["pos"])
    out.extend(vc_bytes + reassembled["bone"])
    return bytes(out)
