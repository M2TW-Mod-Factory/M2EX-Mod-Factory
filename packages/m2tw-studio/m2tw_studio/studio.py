"""Unit-card TGA builder and headless 3D snapshot studio contract."""

from __future__ import annotations

import io
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class UnitCardSpec:
    """Specification for generating a derived `.tga` unit card."""

    unit_name: str
    card_size: tuple[int, int] = (48, 64)
    info_size: tuple[int, int] = (160, 210)


def classify_card_eligibility(category: str) -> dict[str, str | bool]:
    """Classify whether an EDU category is suitable for 3D auto-snapshot card generation."""
    cat = (category or "").strip().lower()
    if cat == "infantry":
        return {"eligible": True, "preset": "infantry_bust", "reason": "Single soldier mesh includes weapons/armor."}
    if cat == "cavalry":
        return {"eligible": True, "preset": "cavalry_3quarter", "reason": "Rider + mount aligned via descr_mount rider_offset."}
    if cat == "siege":
        return {"eligible": False, "preset": "static_fallback", "reason": "EDU soldier points only to crew; artillery engine is separate."}
    if cat == "ship":
        return {"eligible": False, "preset": "static_fallback", "reason": "Naval units use placeholder soldier meshes (e.g. Peasants)."}
    return {"eligible": False, "preset": "static_fallback", "reason": f"Category '{cat or 'unknown'}' uses static card fallback."}


def render_tga_from_rgba_png(png_bytes: bytes, *, size: tuple[int, int] = (48, 64)) -> bytes:
    """Convert an RGBA PNG snapshot into an uncompressed 32-bit `.tga` unit card."""
    from PIL import Image

    im = Image.open(io.BytesIO(png_bytes)).convert("RGBA").resize(size, Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="TGA")
    return buf.getvalue()


def write_unit_card_tga(png_bytes: bytes, out_path: Path, *, size: tuple[int, int] = (48, 64)) -> Path:
    """Write a derived `.tga` unit card to `out_path`."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(render_tga_from_rgba_png(png_bytes, size=size))
    return out_path


def _rotate_vec(x: float, y: float, z: float, rx: float, ry: float) -> tuple[float, float, float]:
    cy, sy = math.cos(ry), math.sin(ry)
    x1 = x * cy + z * sy
    z1 = -x * sy + z * cy
    cx, sx = math.cos(rx), math.sin(rx)
    y2 = y * cx - z1 * sx
    z2 = y * sx + z1 * cx
    return x1, y2, z2


def _apply_studio_pose(
    positions: list[float],
    normals: list[float],
    *,
    is_cavalry: bool,
) -> tuple[list[float], list[float]]:
    """Convert static T-pose mesh into a natural combat-ready / riding stance for unit cards."""
    pos = list(positions)
    nrm = list(normals) if normals else []
    vcount = len(pos) // 3
    if vcount == 0:
        return pos, nrm

    # Bounding box height to normalize shoulder/hip pivots across different model scales
    ys = [pos[i * 3 + 1] for i in range(vcount)]
    min_y, max_y = min(ys), max(ys)
    h = max(0.5, max_y - min_y)
    shoulder_y = min_y + h * 0.78
    waist_y = min_y + h * 0.56
    shoulder_x = 0.16 * (h / 1.75)

    for vi in range(vcount):
        x, y, z = pos[vi * 3], pos[vi * 3 + 1], pos[vi * 3 + 2]
        # Drop T-pose arms down (~68 deg) & forward into a natural weapon/shield guard stance
        if y > waist_y and abs(x) > shoulder_x:
            dx = abs(x) - shoulder_x
            blend = min(1.0, dx / (0.14 * (h / 1.75)))
            dy = y - shoulder_y
            if x > 0:
                # Left shield arm: drop ~70 deg and bring forward across chest
                ang = 1.22 * blend
                nx_p = shoulder_x + dx * math.cos(ang) - dy * math.sin(ang)
                ny_p = shoulder_y - dx * math.sin(ang) + dy * math.cos(ang)
                nz_p = z + 0.22 * blend * (dx / max(0.05, 0.35))
                x, y, z = nx_p, ny_p, nz_p
            else:
                # Right weapon arm: drop ~62 deg and bring weapon forward
                ang = 1.08 * blend
                nx_p = -shoulder_x - (dx * math.cos(ang) - dy * math.sin(ang))
                ny_p = shoulder_y - dx * math.sin(ang) + dy * math.cos(ang) + 0.04 * blend
                nz_p = z + 0.24 * blend
                x, y, z = nx_p, ny_p, nz_p

        # Slight dynamic torso turn (~10 deg) above waist for heroic 3/4 silhouette
        if y > waist_y:
            tb = min(1.0, (y - waist_y) / max(0.1, h * 0.25))
            ta = (-0.18 if is_cavalry else 0.16) * tb
            ct, st = math.cos(ta), math.sin(ta)
            x, z = x * ct + z * st, -x * st + z * ct

        pos[vi * 3], pos[vi * 3 + 1], pos[vi * 3 + 2] = x, y, z
    return pos, nrm


def _rasterize_scene(
    meshes: list[dict[str, Any]],
    *,
    width: int,
    height: int,
    rot_x: float,
    rot_y: float,
    zoom: float,
    pan_y: float,
) -> Any:
    """Rasterize one or more meshes (e.g. rider + mount) into a single z-buffered studio RGBA image."""
    from PIL import Image
    from m2tw_mesh.mesh import is_weapon_kit_group

    # Compute combined scene bounding box
    all_min = [1e9, 1e9, 1e9]
    all_max = [-1e9, -1e9, -1e9]
    for item in meshes:
        geom = item["geom"]
        ox, oy, oz = item.get("offset", (0.0, 0.0, 0.0))
        bmin = geom["bounds"]["min"]
        bmax = geom["bounds"]["max"]
        for k, o in enumerate((ox, oy, oz)):
            all_min[k] = min(all_min[k], bmin[k] + o)
            all_max[k] = max(all_max[k], bmax[k] + o)

    cx = (all_min[0] + all_max[0]) * 0.5
    cy = (all_min[1] + all_max[1]) * 0.5
    cz = (all_min[2] + all_max[2]) * 0.5
    radius = max(
        0.25,
        math.sqrt((all_max[0] - cx) ** 2 + (all_max[1] - cy) ** 2 + (all_max[2] - cz) ** 2),
    )

    fov_scale = 1.0 / math.tan(0.4)
    aspect = width / max(1, height)
    cam_dist = radius * 2.05 * zoom

    zbuf = [-1e9] * (width * height)
    # Transparent RGBA background (alpha=0) so M2TW/M2EX UI parchment/grid shows cleanly behind the unit
    out_buf = bytearray(width * height * 4)

    lx, ly, lz = 0.45, 0.65, 0.61
    for item in meshes:
        geom = item["geom"]
        positions = item.get("positions") or geom.get("positions") or []
        normals = item.get("normals") or geom.get("normals") or []
        uvs = geom.get("uvs") or []
        groups = geom.get("groups") or []
        ox, oy, oz = item.get("offset", (0.0, 0.0, 0.0))

        diff_rgba = item["diff_img"].convert("RGBA")
        dw, dh = diff_rgba.size
        d_px = diff_rgba.load()
        att_img = item.get("att_img")
        if att_img is not None:
            att_rgba = att_img.convert("RGBA")
            aw, ah = att_rgba.size
            a_px = att_rgba.load()
        else:
            aw, ah, a_px = dw, dh, d_px

        vcount = len(positions) // 3
        sx_arr = [0.0] * vcount
        sy_arr = [0.0] * vcount
        sz_arr = [0.0] * vcount
        lit_arr = [0.65] * vcount

        for vi in range(vcount):
            px = (positions[vi * 3] + ox) - cx
            py = (positions[vi * 3 + 1] + oy) - cy
            pz = (positions[vi * 3 + 2] + oz) - cz
            vx, vy, vz = _rotate_vec(px, py, pz, rot_x, rot_y)
            vz_cam = vz - cam_dist
            if vz_cam >= -0.05:
                vz_cam = -0.05
            inv_z = 1.0 / (-vz_cam)
            ndc_x = (vx * fov_scale / aspect) * inv_z
            ndc_y = ((vy + pan_y) * fov_scale) * inv_z
            sx_arr[vi] = (ndc_x * 0.5 + 0.5) * width
            sy_arr[vi] = (0.5 - ndc_y * 0.5) * height
            sz_arr[vi] = vz_cam

            if normals and vi * 3 + 2 < len(normals):
                nx, ny, nz = _rotate_vec(normals[vi * 3], normals[vi * 3 + 1], normals[vi * 3 + 2], rot_x, rot_y)
                nlen = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
                nx /= nlen
                ny /= nlen
                nz /= nlen
                ndotl = max(0.0, nx * lx + ny * ly + nz * lz)
                hemi = 0.5 + 0.5 * ny
                lit_arr[vi] = min(1.45, 0.52 + 0.25 * hemi + 0.78 * ndotl)

        has_uv = len(uvs) >= vcount * 2
        group_items = groups.items() if isinstance(groups, dict) else [("body", groups)]
        for gname, sub_list in group_items:
            use_att = is_weapon_kit_group(str(gname or ""))
            tw, th, tpx = (aw, ah, a_px) if use_att else (dw, dh, d_px)
            variants = sub_list if isinstance(sub_list, list) else []
            if variants and isinstance(variants[0], dict):
                variants = variants[:1]
            elif variants and isinstance(variants[0], int):
                variants = [{"indices": variants}]
            for sm in variants:
                indices = sm.get("indices") or []
                for ti in range(0, len(indices) - 2, 3):
                    i0, i1, i2 = indices[ti], indices[ti + 1], indices[ti + 2]
                    if i0 >= vcount or i1 >= vcount or i2 >= vcount:
                        continue
                    x0, y0, z0 = sx_arr[i0], sy_arr[i0], sz_arr[i0]
                    x1, y1, z1 = sx_arr[i1], sy_arr[i1], sz_arr[i1]
                    x2, y2, z2 = sx_arr[i2], sy_arr[i2], sz_arr[i2]

                    area = (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0)
                    if abs(area) < 0.05:
                        continue
                    inv_area = 1.0 / area

                    min_x = max(0, int(math.floor(min(x0, x1, x2))))
                    max_x = min(width - 1, int(math.ceil(max(x0, x1, x2))))
                    min_y = max(0, int(math.floor(min(y0, y1, y2))))
                    max_y = min(height - 1, int(math.ceil(max(y0, y1, y2))))
                    if min_x > max_x or min_y > max_y:
                        continue

                    u0 = uvs[i0 * 2] if has_uv else 0.0
                    v0 = uvs[i0 * 2 + 1] if has_uv else 0.0
                    u1 = uvs[i1 * 2] if has_uv else 0.0
                    v1 = uvs[i1 * 2 + 1] if has_uv else 0.0
                    u2 = uvs[i2 * 2] if has_uv else 0.0
                    v2 = uvs[i2 * 2 + 1] if has_uv else 0.0
                    l0, l1, l2 = lit_arr[i0], lit_arr[i1], lit_arr[i2]

                    for py_i in range(min_y, max_y + 1):
                        py_c = py_i + 0.5
                        row_z = py_i * width
                        for px_i in range(min_x, max_x + 1):
                            px_c = px_i + 0.5
                            w0 = ((x1 - px_c) * (y2 - py_c) - (y1 - py_c) * (x2 - px_c)) * inv_area
                            w1 = ((x2 - px_c) * (y0 - py_c) - (y2 - py_c) * (x0 - px_c)) * inv_area
                            w2 = 1.0 - w0 - w1
                            if w0 < -1e-4 or w1 < -1e-4 or w2 < -1e-4:
                                continue
                            z = w0 * z0 + w1 * z1 + w2 * z2
                            zi = row_z + px_i
                            if z <= zbuf[zi]:
                                continue
                            if has_uv:
                                u = (w0 * u0 + w1 * u1 + w2 * u2) % 1.0
                                v = (w0 * v0 + w1 * v1 + w2 * v2) % 1.0
                                tx = min(tw - 1, max(0, int(u * tw)))
                                ty = min(th - 1, max(0, int(v * th)))
                                r, g, b, a = tpx[tx, ty]
                            else:
                                r, g, b, a = 180, 175, 165, 255
                            if a < 128:
                                continue
                            zbuf[zi] = z
                            lit = w0 * l0 + w1 * l1 + w2 * l2
                            o = zi * 4
                            out_buf[o] = min(255, int(r * lit))
                            out_buf[o + 1] = min(255, int(g * lit))
                            out_buf[o + 2] = min(255, int(b * lit))
                            out_buf[o + 3] = 255

    return Image.frombytes("RGBA", (width, height), bytes(out_buf))


def render_headless_studio_card_pair(
    mesh_bytes: bytes,
    diffuse_tex_bytes: bytes,
    *,
    att_tex_bytes: bytes | None = None,
    mount_mesh_bytes: bytes | None = None,
    mount_tex_bytes: bytes | None = None,
    rider_offset: tuple[float, float, float] = (0.0, 0.38, 0.70),
    category: str = "infantry",
    card_size: tuple[int, int] = (48, 64),
    info_size: tuple[int, int] = (160, 210),
) -> dict[str, bytes]:
    """Render 3D studio unit cards (`card_48x64` & `card_160x210` TGA) headlessly from `.mesh` + `.texture`."""
    from m2tw_atlas.reskin import decode_texture_bytes
    from m2tw_mesh.mesh import extract_mesh_geometry_bytes

    geom = extract_mesh_geometry_bytes(mesh_bytes)
    if not geom.get("valid"):
        raise ValueError(f"Invalid .mesh geometry for headless studio card: {geom.get('reason')}")

    diff_img, _ = decode_texture_bytes(diffuse_tex_bytes)
    att_img = decode_texture_bytes(att_tex_bytes)[0] if att_tex_bytes else None

    is_cav = (category or "").strip().lower() == "cavalry"
    posed_pos, posed_nrm = _apply_studio_pose(
        geom.get("positions") or [],
        geom.get("normals") or [],
        is_cavalry=is_cav,
    )

    scene: list[dict[str, Any]] = []
    if is_cav and mount_mesh_bytes and mount_tex_bytes:
        m_geom = extract_mesh_geometry_bytes(mount_mesh_bytes)
        if m_geom.get("valid"):
            m_img, _ = decode_texture_bytes(mount_tex_bytes)
            scene.append({"geom": m_geom, "diff_img": m_img, "offset": (0.0, 0.0, 0.0)})
            scene.append({
                "geom": geom,
                "positions": posed_pos,
                "normals": posed_nrm,
                "diff_img": diff_img,
                "att_img": att_img,
                "offset": rider_offset,
            })

    if not scene:
        scene.append({
            "geom": geom,
            "positions": posed_pos,
            "normals": posed_nrm,
            "diff_img": diff_img,
            "att_img": att_img,
            "offset": (0.0, 0.0, 0.0),
        })

    rot_y = 0.62 if is_cav else 0.42
    rot_x = 0.08
    ss_w, ss_h = info_size[0] * 2, info_size[1] * 2

    info_img = _rasterize_scene(
        scene,
        width=ss_w,
        height=ss_h,
        rot_x=rot_x,
        rot_y=rot_y,
        zoom=0.78 if is_cav else 0.68,
        pan_y=-0.05 if is_cav else -0.14,
    )
    # Tight vanilla-style bust/chest-and-horse framing for 48x64 battle bar & roster cards
    bust_img = _rasterize_scene(
        scene,
        width=ss_w,
        height=ss_h,
        rot_x=rot_x,
        rot_y=rot_y,
        zoom=0.62 if is_cav else 0.56,
        pan_y=-0.18 if is_cav else -0.28,
    )

    buf_info = io.BytesIO()
    info_img.resize(info_size, resample=1).save(buf_info, format="TGA")
    buf_card = io.BytesIO()
    bust_img.resize(card_size, resample=1).save(buf_card, format="TGA")
    return {
        "card_48x64": buf_card.getvalue(),
        "card_160x210": buf_info.getvalue(),
    }
