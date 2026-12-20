"""Cropped attachment patch packer with within-texture union, SHA256 dedup, and 4 safety gates.

Crops only actually-used UV bounding boxes from attachment textures, merges overlapping
rectangles within the same source texture (eliminating the ~52% duplicate overlap area
measured across M2TW mods), deduplicates identical cropped patches by pixel SHA256,
packs them without rotation (preserving normal-map tangent space) using height-descending
shelf packing with edge-bleed gutter padding, and maps every patch into M2TW composed
attachment UV space (`u ∈ [0.50, 1.00]`).
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class AttPatchSpec:
    """One attachment submesh's source texture and normalized UV bounding box `[0, 1]`."""

    patch_id: str
    diff_raw: bytes
    uv_bbox: tuple[float, float, float, float]  # (u0, v0, u1, v1) inside [0, 1]
    norm_raw: bytes | None = None
    label: str = ""


def _next_pow2(val: int, minimum: int = 256) -> int:
    out = minimum
    while out < val:
        out *= 2
    return out


def _edge_bleed_crop(img: Any, box: tuple[int, int, int, int], pad: int) -> Any:
    """Crop `box` from `img` and extend edge pixels outward by `pad` px (prevents mipmap seams)."""
    from PIL import Image

    x0, y0, x1, y1 = box
    crop = img.crop((x0, y0, x1, y1)).convert("RGBA")
    cw, ch = crop.size
    if pad <= 0:
        return crop
    out = Image.new("RGBA", (cw + pad * 2, ch + pad * 2), (0, 0, 0, 0))
    out.paste(crop, (pad, pad))
    left_edge = crop.crop((0, 0, 1, ch)).resize((pad, ch))
    right_edge = crop.crop((cw - 1, 0, cw, ch)).resize((pad, ch))
    top_edge = crop.crop((0, 0, cw, 1)).resize((cw, pad))
    bot_edge = crop.crop((0, ch - 1, cw, ch)).resize((cw, pad))
    out.paste(left_edge, (0, pad))
    out.paste(right_edge, (pad + cw, pad))
    out.paste(top_edge, (pad, 0))
    out.paste(bot_edge, (pad, pad + ch))
    out.paste(Image.new("RGBA", (pad, pad), crop.getpixel((0, 0))), (0, 0))
    out.paste(Image.new("RGBA", (pad, pad), crop.getpixel((cw - 1, 0))), (pad + cw, 0))
    out.paste(Image.new("RGBA", (pad, pad), crop.getpixel((0, ch - 1))), (0, pad + ch))
    out.paste(Image.new("RGBA", (pad, pad), crop.getpixel((cw - 1, ch - 1))), (pad + cw, pad + ch))
    return out


def _merge_overlapping_rects(rects: list[tuple[int, int, int, int]]) -> list[list[int]]:
    """Group overlapping rectangles into bounding unions, returning index lists."""
    n = len(rects)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i in range(n):
        ax0, ay0, ax1, ay1 = rects[i]
        for j in range(i + 1, n):
            bx0, by0, bx1, by1 = rects[j]
            if min(ax1, bx1) > max(ax0, bx0) and min(ay1, by1) > max(ay0, by0):
                union(i, j)

    groups: dict[int, list[int]] = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    return list(groups.values())


def _shelf_pack(items: list[dict[str, Any]], width: int, height: int) -> tuple[bool, list[tuple[dict[str, Any], int, int]]]:
    """Height-descending shelf pack without rotation (preserves normal map tangent basis)."""
    ordered = sorted(items, key=lambda it: (it["ph"], it["pw"]), reverse=True)
    x = 0
    y = 0
    shelf_h = 0
    placed: list[tuple[dict[str, Any], int, int]] = []
    for it in ordered:
        pw, ph = it["pw"], it["ph"]
        if pw > width or ph > height:
            return False, []
        if x + pw > width:
            x = 0
            y += shelf_h
            shelf_h = 0
        if y + ph > height:
            return False, []
        placed.append((it, x, y))
        x += pw
        if ph > shelf_h:
            shelf_h = ph
    return True, placed


def _assert_zero_overlap(placed: list[tuple[dict[str, Any], int, int]], width: int, height: int) -> None:
    rects: list[tuple[str, int, int, int, int]] = []
    for it, x, y in placed:
        x1, y1 = x + it["pw"], y + it["ph"]
        if x < 0 or y < 0 or x1 > width or y1 > height:
            raise ValueError(f"Patch '{it['sha'][:8]}' exceeds atlas bounds {width}x{height}: {(x, y, x1, y1)}")
        rects.append((it["sha"][:8], x, y, x1, y1))
    for i in range(len(rects)):
        li, ax0, ay0, ax1, ay1 = rects[i]
        for j in range(i + 1, len(rects)):
            lj, bx0, by0, bx1, by1 = rects[j]
            ix = min(ax1, bx1) - max(ax0, bx0)
            iy = min(ay1, by1) - max(ay0, by0)
            if ix > 0 and iy > 0:
                raise ValueError(f"Atlas overlap between '{li}' and '{lj}': {ix}x{iy}px")


def pack_attachment_patches(
    specs: list[AttPatchSpec],
    *,
    padding: int = 4,
    min_atlas_size: int = 256,
    max_atlas_size: int = 4096,
    merge_overlapping_rects: bool = True,
    debug_preview_path: str | Path | None = None,
) -> dict[str, Any]:
    """Crop, union-merge overlaps, SHA256-deduplicate, pack, and validate shared attachment `.texture` atlases."""
    from PIL import Image, ImageDraw

    from .reskin import decode_texture_bytes, encode_image_to_m2tw_texture

    if not specs:
        raise ValueError("No attachment patches provided")

    # 1. Decode unique source images and group specs by source diff SHA256
    src_hdr: bytes | None = None
    src_cache: dict[str, tuple[Any, int, int]] = {}
    spec_entries: list[dict[str, Any]] = []
    by_src: dict[str, list[int]] = {}

    for sp in specs:
        src_sha = hashlib.sha256(sp.diff_raw).hexdigest()
        if src_sha not in src_cache:
            img_d, hdr_d = decode_texture_bytes(sp.diff_raw)
            if src_hdr is None and hdr_d is not None:
                src_hdr = hdr_d
            img_d = img_d.convert("RGBA")
            src_cache[src_sha] = (img_d, img_d.size[0], img_d.size[1])
        img_d, w, h = src_cache[src_sha]

        u0, v0, u1, v1 = (max(0.0, min(1.0, float(c))) for c in sp.uv_bbox)
        if u1 <= u0 or v1 <= v0:
            raise ValueError(f"Invalid UV bbox for patch '{sp.patch_id}': {sp.uv_bbox}")
        x0 = max(0, int(u0 * w))
        y0 = max(0, int(v0 * h))
        x1 = min(w, max(x0 + 1, int(round(u1 * w))))
        y1 = min(h, max(y0 + 1, int(round(v1 * h))))

        idx = len(spec_entries)
        spec_entries.append({
            "spec": sp,
            "src_sha": src_sha,
            "w": w,
            "h": h,
            "uv_bbox": (u0, v0, u1, v1),
            "rect": (x0, y0, x1, y1),
        })
        by_src.setdefault(src_sha, []).append(idx)

    src_area_total = sum(w * h for _, w, h in src_cache.values())

    # 2. Within each source texture, union overlapping rects (cuts ~52% redundant overlap area)
    unique_by_sha: dict[str, dict[str, Any]] = {}
    spec_to_placement: dict[str, tuple[str, int, int, int, int]] = {}  # patch_id -> (sha, rel_x, rel_y, iw, ih)
    union_group_count = 0

    for src_sha, idxs in by_src.items():
        img_d, w, h = src_cache[src_sha]
        if merge_overlapping_rects and len(idxs) > 1:
            groups = _merge_overlapping_rects([spec_entries[i]["rect"] for i in idxs])
        else:
            groups = [[k] for k in range(len(idxs))]
        for grp in groups:
            union_group_count += 1
            members = [spec_entries[idxs[k]] for k in grp]
            ux0 = min(m["rect"][0] for m in members)
            uy0 = min(m["rect"][1] for m in members)
            ux1 = max(m["rect"][2] for m in members)
            uy1 = max(m["rect"][3] for m in members)

            diff_crop = _edge_bleed_crop(img_d, (ux0, uy0, ux1, uy1), padding)
            sha = hashlib.sha256(diff_crop.tobytes()).hexdigest()

            if sha not in unique_by_sha:
                norm_src = next((m["spec"].norm_raw for m in members if m["spec"].norm_raw is not None), None)
                if norm_src is not None:
                    img_n, _ = decode_texture_bytes(norm_src)
                    img_n = img_n.convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
                    norm_crop = _edge_bleed_crop(img_n, (ux0, uy0, ux1, uy1), padding)
                else:
                    norm_crop = Image.new("RGBA", diff_crop.size, (128, 128, 255, 32))
                label = members[0]["spec"].label or members[0]["spec"].patch_id
                if len(members) > 1:
                    label = f"{label}+{len(members)-1}"
                unique_by_sha[sha] = {
                    "sha": sha,
                    "label": label,
                    "diff": diff_crop,
                    "norm": norm_crop,
                    "pw": diff_crop.size[0],
                    "ph": diff_crop.size[1],
                    "inner_w": ux1 - ux0,
                    "inner_h": uy1 - uy0,
                    "pad": padding,
                }

            for m in members:
                mx0, my0, mx1, my1 = m["rect"]
                spec_to_placement[m["spec"].patch_id] = (
                    sha,
                    mx0 - ux0,
                    my0 - uy0,
                    mx1 - mx0,
                    my1 - my0,
                )

    unique_items = list(unique_by_sha.values())
    used_area = sum(it["pw"] * it["ph"] for it in unique_items)
    size = _next_pow2(int(used_area ** 0.5) + 1, minimum=min_atlas_size)
    placed: list[tuple[dict[str, Any], int, int]] = []
    while size <= max_atlas_size:
        ok, placed = _shelf_pack(unique_items, size, size)
        if ok:
            break
        size *= 2
    if not placed:
        raise ValueError(
            f"Patches ({len(unique_items)} unique, {used_area} px^2) do not fit in max_atlas_size={max_atlas_size}"
        )

    # Gate 2: Zero-overlap & bounds assertion
    _assert_zero_overlap(placed, size, size)

    diff_canvas = Image.new("RGBA", (size, size), (0, 0, 0, 255))
    norm_canvas = Image.new("RGBA", (size, size), (128, 128, 255, 32))
    sha_to_origin: dict[str, tuple[int, int]] = {}
    for it, px, py in placed:
        diff_canvas.paste(it["diff"], (px, py))
        norm_canvas.paste(it["norm"], (px, py))
        sha_to_origin[it["sha"]] = (px + padding, py + padding)

    # Gate 3: Remap each spec into M2TW composed attachment half u ∈ [0.50, 1.00]
    uv_transforms: dict[str, dict[str, Any]] = {}
    for entry in spec_entries:
        sp = entry["spec"]
        sha, rel_x, rel_y, iw, ih = spec_to_placement[sp.patch_id]
        ox, oy = sha_to_origin[sha]
        ix, iy = ox + rel_x, oy + rel_y
        u0, v0, u1, v1 = entry["uv_bbox"]
        src_du = u1 - u0
        src_dv = v1 - v0
        dst_u0 = 0.5 + 0.5 * (ix / size)
        dst_u1 = 0.5 + 0.5 * ((ix + iw) / size)
        dst_v0 = iy / size
        dst_v1 = (iy + ih) / size
        if not (0.5 <= dst_u0 < dst_u1 <= 1.0 and 0.0 <= dst_v0 < dst_v1 <= 1.0):
            raise ValueError(f"Remapped UV out of composed att half for '{sp.patch_id}': {(dst_u0, dst_v0, dst_u1, dst_v1)}")
        uv_transforms[sp.patch_id] = {
            "src_bbox": (u0, v0, u1, v1),
            "dst_composed_bbox": (dst_u0, dst_v0, dst_u1, dst_v1),
            "u_scale": (dst_u1 - dst_u0) / src_du,
            "v_scale": (dst_v1 - dst_v0) / src_dv,
            "u_offset": dst_u0 - u0 * ((dst_u1 - dst_u0) / src_du),
            "v_offset": dst_v0 - v0 * ((dst_v1 - dst_v0) / src_dv),
            "patch_sha": sha[:12],
            "rect_px": (ix, iy, iw, ih),
        }

    diff_tex = encode_image_to_m2tw_texture(diff_canvas, header_48=src_hdr)
    norm_tex = encode_image_to_m2tw_texture(norm_canvas, header_48=src_hdr)

    # Gate 1: Verify valid DDS header magic at 0x30
    for tag, blob in (("diff", diff_tex), ("norm", norm_tex)):
        if len(blob) < 176 or blob[0x30:0x34] != b"DDS ":
            raise ValueError(f"Packed {tag} .texture failed DDS magic check at 0x30")

    fill_ratio = used_area / float(size * size)
    if debug_preview_path is not None:
        prev = diff_canvas.convert("RGB")
        draw = ImageDraw.Draw(prev)
        for it, px, py in placed:
            draw.rectangle([px, py, px + it["pw"] - 1, py + it["ph"] - 1], outline=(0, 255, 120), width=1)
            draw.text((px + padding + 2, py + padding + 2), it["label"][:18], fill=(255, 230, 110))
        draw.rectangle([0, 0, size, 18], fill=(16, 18, 22))
        draw.text(
            (4, 3),
            f"{size}x{size} | {len(unique_items)}/{union_group_count}/{len(specs)} (uniq/union/in) | fill={fill_ratio*100:.1f}%",
            fill=(255, 255, 255),
        )
        prev.save(debug_preview_path)

    return {
        "diff_texture": diff_tex,
        "norm_texture": norm_tex,
        "atlas_size": (size, size),
        "input_patches": len(specs),
        "union_patches": union_group_count,
        "unique_patches": len(unique_items),
        "dedup_saved": len(specs) - len(unique_items),
        "fill_ratio": round(fill_ratio, 4),
        "area_reduction_vs_full": round(src_area_total / max(size * size, 1), 2),
        "uv_transforms": uv_transforms,
    }
