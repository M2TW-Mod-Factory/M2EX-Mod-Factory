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


def find_shared_vertices(indices_a: Sequence[int], indices_b: Sequence[int]) -> list[int]:
    """Return sorted vertex indices shared between two submesh groups (must be split before UV remap)."""
    return sorted(set(indices_a) & set(indices_b))


def has_wrapped_uv(uvs: Sequence[float], indices: Sequence[int], tol: float = 0.002) -> bool:
    """Return True if any vertex in ``indices`` uses tiling/wrap UVs outside ``[0, 1]``."""
    for vi in set(indices):
        u = uvs[vi * 2]
        v = uvs[vi * 2 + 1]
        if u < -tol or u > 1.0 + tol or v < -tol or v > 1.0 + tol:
            return True
    return False


def extract_uv_islands(
    uvs: Sequence[float],
    indices: Sequence[int],
    width: int,
    height: int,
    *,
    pad_px: int = 2,
    slot: int = 0,
    group: str = "",
    reject_wrapped: bool = False,
    max_area_ratio: float = 1.0,
) -> list[UVIsland]:
    """Split triangle indices into connected UV islands with tight pixel bounding boxes.

    Boundary guards:
      - ``reject_wrapped=True`` raises ``ValueError`` for tiling/wrap UVs outside ``[0, 1]``.
      - ``max_area_ratio`` skips/rejects islands whose bbox exceeds that fraction of source image area.
    """
    if width <= 0 or height <= 0:
        raise ValueError(f"Invalid texture dimensions: {width}x{height}")
    if reject_wrapped and has_wrapped_uv(uvs, indices):
        raise ValueError(f"Group '{group}' uses wrap/tiling UVs outside [0, 1]; cannot crop into atlas safely.")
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
        iw, ih = x1 - x0, y1 - y0
        if max_area_ratio < 1.0 and (iw * ih) / float(width * height) > max_area_ratio:
            raise ValueError(
                f"Island in group '{group}' covers {(iw * ih) / float(width * height):.1%} of texture, "
                f"exceeding max_area_ratio={max_area_ratio:.1%}."
            )
        islands.append(
            UVIsland(
                group=group,
                slot=slot,
                indices=tuple(comp_idxs),
                src_box=(x0, y0, x1, y1),
                src_size=(width, height),
                width=iw,
                height=ih,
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
    max_atlas_size: int = 2048,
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
    if final_w > max_atlas_size or final_h > max_atlas_size:
        raise ValueError(
            f"Packed atlas {final_w}x{final_h} exceeds max_atlas_size={max_atlas_size}; "
            "split into multiple materials or downscale source patches."
        )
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
    max_atlas_size: int = 2048,
    margin: int = 2,
    pad_px: int = 2,
    force_pow2: bool = True,
    strict: bool = True,
    max_area_ratio: float = 1.0,
) -> dict[str, Any]:
    """Dissect sources into UV islands, pack Diffuse (+ optional Normal) synchronously, and remap UVs.

    Each entry in ``sources`` must provide:
      - ``diffuse``: ``PIL.Image.Image`` (RGBA or convertible)
      - ``uvs``: flat sequence of ``float`` UVs (``2 * vertex_count``)
      - ``indices``: triangle vertex indices
    Optional keys: ``normal`` (``PIL.Image.Image``), ``group`` (str), ``slot`` (int).
    When ``strict=True``, tiling/wrap UVs outside ``[0, 1]``, mismatched normal dimensions,
    or atlases exceeding ``max_atlas_size`` raise ``ValueError``.
    """
    src_list = list(sources)
    all_islands: list[UVIsland] = []
    island_meta: list[dict[str, Any]] = []
    skipped_groups: list[dict[str, str]] = []

    for src in src_list:
        diff = src["diffuse"].convert("RGBA")
        norm = src.get("normal").convert("RGBA") if src.get("normal") is not None else None
        sw, sh = diff.size
        uvs = src["uvs"]
        indices = src["indices"]
        slot = int(src.get("slot") or 0)
        group = str(src.get("group") or "")

        if norm is not None and norm.size != (sw, sh) and strict:
            raise ValueError(f"Normal map size {norm.size} does not match diffuse {(sw, sh)} for group '{group}'.")
        if has_wrapped_uv(uvs, indices):
            if strict:
                raise ValueError(f"Group '{group}' uses wrap/tiling UVs outside [0, 1]; cannot pack safely.")
            skipped_groups.append({"group": group, "reason": "wrapped_uv"})
            continue

        for isl in extract_uv_islands(
            uvs, indices, sw, sh, pad_px=pad_px, slot=slot, group=group, max_area_ratio=max_area_ratio
        ):
            all_islands.append(isl)
            island_meta.append({"diffuse": diff, "normal": norm, "uvs": uvs})

    packed = pack_uv_islands(
        all_islands,
        atlas_width=atlas_width,
        max_atlas_size=max_atlas_size,
        margin=margin,
        force_pow2=force_pow2,
    )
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
        "skipped_groups": skipped_groups,
        "islands": remapped,
    }


def composite_attachment_atlas(
    attachments: Iterable[dict[str, Any]],
    *,
    atlas_width: int = 1024,
    max_atlas_size: int = 2048,
    margin: int = 2,
    pad_px: int = 2,
    force_pow2: bool = True,
    strict: bool = True,
    max_area_ratio: float = 1.0,
) -> dict[str, Any]:
    """Pack cross-mod ``AttachmentSets`` (slot 1) weapons/shields/scabbards into one atlas.

    Each entry in ``attachments`` accepts all ``composite_island_atlas`` keys plus optional:
      - ``source_id`` (str): logical mesh bucket (e.g. ``"A"``, ``"B"``) for grouping ``uv_overrides``.
      - ``role`` (str): semantic attachment role (e.g. ``"primary"``, ``"secondary"``, ``"shield"``).

    Returns the ``composite_island_atlas`` payload plus:
      - ``uv_overrides``: ``dict[source_id, dict[vertex_index, (u, v)]]`` ready for ``merge_mesh_bytes``.
      - ``roles``: list of packed attachment roles in input order.
    """
    att_list = list(attachments)
    sources: list[dict[str, Any]] = []
    source_ids_by_group_slot: list[tuple[str, int, str]] = []
    roles: list[str] = []

    by_source_groups: dict[str, list[tuple[str, Sequence[int]]]] = {}
    for idx, att in enumerate(att_list):
        src_id = str(att.get("source_id") or f"src_{idx}")
        group = str(att.get("group") or f"att_{idx}")
        slot = int(att.get("slot") if att.get("slot") is not None else 1)
        role = str(att.get("role") or group)
        roles.append(role)

        # Reject duplicate vertex sharing across distinct attachment entries from the same source mesh
        if strict:
            for prev_group, prev_indices in by_source_groups.get(src_id, []):
                shared = find_shared_vertices(prev_indices, att["indices"])
                if shared:
                    raise ValueError(
                        f"Attachments '{prev_group}' and '{group}' in source '{src_id}' share "
                        f"{len(shared)} vertices; split shared vertices before remapping slot-1 UVs."
                    )
        by_source_groups.setdefault(src_id, []).append((group, att["indices"]))

        entry = dict(att)
        entry["group"] = f"{src_id}::{group}"
        entry["slot"] = slot
        sources.append(entry)
        source_ids_by_group_slot.append((entry["group"], slot, src_id))

    result = composite_island_atlas(
        sources,
        atlas_width=atlas_width,
        max_atlas_size=max_atlas_size,
        margin=margin,
        pad_px=pad_px,
        force_pow2=force_pow2,
        strict=strict,
        max_area_ratio=max_area_ratio,
    )

    group_to_src = {grp: src_id for grp, _slot, src_id in source_ids_by_group_slot}
    uv_overrides: dict[str, dict[int, tuple[float, float]]] = {}
    for isl in result["islands"]:
        src_id = group_to_src.get(isl["group"], "")
        if not src_id:
            continue
        uv_overrides.setdefault(src_id, {}).update(isl["uv_map"])

    result["uv_overrides"] = uv_overrides
    result["roles"] = roles
    return result


def dissect_attachment_patch(
    uvs: Sequence[float],
    indices: Sequence[int],
    diffuse: Image.Image,
    *,
    normal: Image.Image | None = None,
    group: str = "attachment",
    slot: int = 1,
    atlas_width: int = 256,
    pad_px: int = 2,
    margin: int = 2,
    max_atlas_size: int = 1024,
    force_pow2: bool = False,
    strict: bool = True,
) -> dict[str, Any]:
    """Dissect a single weapon/shield/scabbard out of a shared texture into a minimal standalone patch.

    Drops all unused regions of the original ``AttachmentSets`` sheet so the weapon can be stored
    and reused as a tiny independent atom with local remapped UVs (DirectX top-down).
    """
    src_w, src_h = diffuse.size
    # If not force_pow2, try compact widths from min(atlas_width, ...) upward to avoid tall skinny strips
    candidate_widths = [atlas_width]
    if not force_pow2:
        for cw in (128, 256, 512, max_atlas_size):
            if cw <= max_atlas_size and cw not in candidate_widths:
                candidate_widths.append(cw)
        candidate_widths.sort()

    last_err: ValueError | None = None
    packed: dict[str, Any] | None = None
    for cw in candidate_widths:
        try:
            packed = composite_island_atlas(
                [
                    {
                        "group": group,
                        "slot": slot,
                        "uvs": uvs,
                        "indices": indices,
                        "diffuse": diffuse,
                        "normal": normal,
                    }
                ],
                atlas_width=cw,
                max_atlas_size=max_atlas_size,
                margin=margin,
                pad_px=pad_px,
                force_pow2=force_pow2,
                strict=strict,
            )
            break
        except ValueError as exc:
            last_err = exc
    if packed is None:
        raise last_err or ValueError(f"Failed to dissect patch for group '{group}'.")

    # Tightly crop empty right margin when force_pow2 is False
    pw, ph = packed["atlas_size"]
    diff_atlas = packed["diffuse_atlas"]
    norm_atlas = packed["normal_atlas"]
    if not force_pow2 and packed["islands"]:
        max_x = max(isl["dst_rect"][2] for isl in packed["islands"]) + margin
        if 0 < max_x < pw:
            scale_x = (pw - 1) / float(max(1, max_x - 1))
            diff_atlas = diff_atlas.crop((0, 0, max_x, ph))
            if norm_atlas is not None:
                norm_atlas = norm_atlas.crop((0, 0, max_x, ph))
            for isl in packed["islands"]:
                isl["uv_map"] = {vi: (u * scale_x, v) for vi, (u, v) in isl["uv_map"].items()}
            pw = max_x

    src_pixels = max(1, src_w * src_h)
    patch_pixels = pw * ph
    uv_map: dict[int, tuple[float, float]] = {}
    for isl in packed["islands"]:
        uv_map.update(isl["uv_map"])
    return {
        "group": group,
        "slot": slot,
        "diffuse_patch": diff_atlas,
        "normal_patch": norm_atlas,
        "src_size": (src_w, src_h),
        "patch_size": (pw, ph),
        "area_ratio": round(patch_pixels / float(src_pixels), 4),
        "savings_ratio": round(1.0 - (patch_pixels / float(src_pixels)), 4),
        "island_count": packed["island_count"],
        "uv_map": uv_map,
    }
