"""Slot-aware connected UV-island dissection, shelf packing, and DirectX UV remapping.

Pure functions operating on vertex UV arrays, triangle indices, and PIL Images.
Uses DirectX top-down UV convention (`x = u * (W - 1)`, `y = v * (H - 1)`),
matching M2TW / `tpose_render` rasterization.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, Sequence

from PIL import Image, ImageDraw, ImageFilter


@dataclass(frozen=True)
class UVIsland:
    group: str
    slot: int
    indices: tuple[int, ...]
    src_box: tuple[int, int, int, int]
    src_size: tuple[int, int]
    width: int
    height: int


def _next_pow2(val: int, minimum: int = 64) -> int:
    p = minimum
    while p < val:
        p *= 2
    return p


def extract_uv_islands(
    uvs: Sequence[float],
    indices: Sequence[int],
    width: int,
    height: int,
    *,
    pad_px: int = 2,
    slot: int = 0,
    group: str = "",
) -> list[UVIsland]:
    """Split triangle indices into connected UV islands with tight pixel bounding boxes."""
    tris = [tuple(indices[t : t + 3]) for t in range(0, len(indices) - 2, 3)]
    if not tris:
        return []

    parent = list(range(len(tris)))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    by_vert: dict[int, int] = {}
    for ti, tri in enumerate(tris):
        for vi in tri:
            prev = by_vert.get(vi)
            if prev is not None:
                union(ti, prev)
            else:
                by_vert[vi] = ti

    comps: dict[int, list[int]] = {}
    for ti, tri in enumerate(tris):
        comps.setdefault(find(ti), []).extend(tri)

    islands: list[UVIsland] = []
    for comp_idxs in comps.values():
        mask = Image.new("L", (width, height), 0)
        draw = ImageDraw.Draw(mask)
        for t in range(0, len(comp_idxs) - 2, 3):
            pts = [
                (
                    (uvs[comp_idxs[t + k] * 2] % 1.0) * (width - 1),
                    (uvs[comp_idxs[t + k] * 2 + 1] % 1.0) * (height - 1),
                )
                for k in range(3)
            ]
            draw.polygon(pts, fill=255)
        if pad_px > 0:
            mask = mask.filter(ImageFilter.MaxFilter(pad_px * 2 + 1))
        box = mask.getbbox()
        if not box:
            continue
        x0, y0, x1, y1 = box
        if x1 <= x0 or y1 <= y0:
            continue
        islands.append(
            UVIsland(
                group=group,
                slot=slot,
                indices=tuple(comp_idxs),
                src_box=(x0, y0, x1, y1),
                src_size=(width, height),
                width=x1 - x0,
                height=y1 - y0,
            )
        )
    return islands


def transform_island_uv_dx(
    u: float,
    v: float,
    src_box: tuple[int, int, int, int],
    src_size: tuple[int, int],
    dst_pos: tuple[int, int],
    dst_size: tuple[int, int],
) -> tuple[float, float]:
    """Linearly remap a DirectX top-down UV coordinate from a cropped patch into an atlas."""
    sw, sh = src_size
    dw, dh = dst_size
    x0, y0 = src_box[0], src_box[1]
    x1, y1 = dst_pos[0], dst_pos[1]
    uw = u % 1.0
    vw = v % 1.0
    nu = (x1 + (uw * (sw - 1) - x0)) / max(1, dw - 1)
    nv = (y1 + (vw * (sh - 1) - y0)) / max(1, dh - 1)
    return nu, nv


def pack_uv_islands(
    islands: Sequence[UVIsland],
    *,
    atlas_width: int = 1024,
    margin: int = 2,
    force_pow2: bool = True,
) -> dict[str, Any]:
    """Shelf-pack UV islands tallest-first into a strictly non-overlapping atlas."""
    order = sorted(range(len(islands)), key=lambda i: -islands[i].height)
    placements: list[dict[str, Any]] = []
    max_w = atlas_width
    x = margin
    y = margin
    row_h = 0
    raw_area = 0

    for idx in order:
        isl = islands[idx]
        if isl.width + margin * 2 > max_w:
            max_w = _next_pow2(isl.width + margin * 2) if force_pow2 else (isl.width + margin * 2)
        if x + isl.width + margin > max_w:
            x = margin
            y += row_h + margin
            row_h = 0
        placements.append(
            {
                "island_index": idx,
                "dst_pos": (x, y),
                "dst_rect": (x, y, x + isl.width, y + isl.height),
            }
        )
        raw_area += isl.width * isl.height
        x += isl.width + margin
        row_h = max(row_h, isl.height)

    used_h = y + row_h + margin
    final_w = _next_pow2(max_w) if force_pow2 else max_w
    final_h = _next_pow2(used_h) if force_pow2 else used_h
    util = (raw_area / float(final_w * final_h)) if (final_w * final_h) > 0 else 0.0
    return {
        "atlas_width": final_w,
        "atlas_height": final_h,
        "used_height": used_h,
        "raw_area": raw_area,
        "utilization": round(util, 4),
        "placements": placements,
    }


def composite_island_atlas(
    sources: Iterable[dict[str, Any]],
    *,
    atlas_width: int = 1024,
    margin: int = 2,
    pad_px: int = 2,
    force_pow2: bool = True,
) -> dict[str, Any]:
    """Dissect sources into UV islands, pack Diffuse (+ optional Normal) synchronously, and remap UVs.

    Each entry in ``sources`` must provide:
      - ``diffuse``: ``PIL.Image.Image`` (RGBA or convertible)
      - ``uvs``: flat sequence of ``float`` UVs (``2 * vertex_count``)
      - ``indices``: triangle vertex indices
    Optional keys: ``normal`` (``PIL.Image.Image``), ``group`` (str), ``slot`` (int).
    """
    src_list = list(sources)
    all_islands: list[UVIsland] = []
    island_meta: list[dict[str, Any]] = []

    for src in src_list:
        diff = src["diffuse"].convert("RGBA")
        norm = src.get("normal").convert("RGBA") if src.get("normal") is not None else None
        sw, sh = diff.size
        uvs = src["uvs"]
        indices = src["indices"]
        slot = int(src.get("slot") or 0)
        group = str(src.get("group") or "")

        for isl in extract_uv_islands(uvs, indices, sw, sh, pad_px=pad_px, slot=slot, group=group):
            all_islands.append(isl)
            island_meta.append({"diffuse": diff, "normal": norm, "uvs": uvs})

    packed = pack_uv_islands(all_islands, atlas_width=atlas_width, margin=margin, force_pow2=force_pow2)
    aw = packed["atlas_width"]
    ah = packed["atlas_height"]
    diff_atlas = Image.new("RGBA", (aw, ah), (0, 0, 0, 0))
    has_any_normal = any(m["normal"] is not None for m in island_meta)
    norm_atlas = Image.new("RGBA", (aw, ah), (128, 128, 255, 255)) if has_any_normal else None

    remapped: list[dict[str, Any]] = []
    for pl in packed["placements"]:
        i = pl["island_index"]
        isl = all_islands[i]
        meta = island_meta[i]
        sw, sh = isl.src_size
        mask = Image.new("L", (sw, sh), 0)
        draw = ImageDraw.Draw(mask)
        uvs = meta["uvs"]
        for t in range(0, len(isl.indices) - 2, 3):
            pts = [
                (
                    (uvs[isl.indices[t + k] * 2] % 1.0) * (sw - 1),
                    (uvs[isl.indices[t + k] * 2 + 1] % 1.0) * (sh - 1),
                )
                for k in range(3)
            ]
            draw.polygon(pts, fill=255)
        if pad_px > 0:
            mask = mask.filter(ImageFilter.MaxFilter(pad_px * 2 + 1))

        mask_crop = mask.crop(isl.src_box)
        diff_atlas.paste(meta["diffuse"].crop(isl.src_box), pl["dst_pos"], mask_crop)
        if norm_atlas is not None and meta["normal"] is not None:
            n_img = meta["normal"] if meta["normal"].size == (sw, sh) else meta["normal"].resize((sw, sh), Image.Resampling.BILINEAR)
            norm_atlas.paste(n_img.crop(isl.src_box), pl["dst_pos"], mask_crop)

        uv_map: dict[int, tuple[float, float]] = {}
        for vi in set(isl.indices):
            uv_map[vi] = transform_island_uv_dx(uvs[vi * 2], uvs[vi * 2 + 1], isl.src_box, (sw, sh), pl["dst_pos"], (aw, ah))

        remapped.append(
            {
                "group": isl.group,
                "slot": isl.slot,
                "src_box": isl.src_box,
                "dst_rect": pl["dst_rect"],
                "indices": isl.indices,
                "uv_map": uv_map,
            }
        )

    return {
        "diffuse_atlas": diff_atlas,
        "normal_atlas": norm_atlas,
        "atlas_size": (aw, ah),
        "used_height": packed["used_height"],
        "utilization": packed["utilization"],
        "island_count": len(all_islands),
        "islands": remapped,
    }
