"""Multi-faction diffuse texture deduplication: 1 base template + mask + faction color map.

For models that have 2+ faction variants of the same diffuse texture:
- Extracts ``base_template`` (invariant pixels kept verbatim, variant cloth converted to grayscale shading).
- Extracts ``mask`` (white = faction-colored pixels, black = invariant).
- Extracts ``color_map`` (``{faction: {"rgb": [r, g, b], "hex": "#rrggbb"}}``).
For single-texture models (``len <= 1``), leaves them untouched (``mode="single"``).
"""

from __future__ import annotations

import io
from typing import Any, Mapping
from PIL import Image

from m2tw_atlas.reskin import decode_texture_bytes


def _to_rgb_image(src: bytes | Image.Image) -> Image.Image:
    if isinstance(src, Image.Image):
        return src.convert("RGB")
    raw = bytes(src)
    # Try M2TW .texture first, fall back to standard PNG/DDS/TGA via PIL
    try:
        im, _ = decode_texture_bytes(raw)
        return im.convert("RGB")
    except Exception:
        return Image.open(io.BytesIO(raw)).convert("RGB")


def _parse_color(color: tuple[int, int, int] | list[int] | str) -> tuple[int, int, int]:
    if isinstance(color, str):
        s = color.strip().lstrip("#")
        if len(s) != 6:
            raise ValueError(f"Expected #RRGGBB hex color, got {color!r}")
        return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))
    return (int(color[0]), int(color[1]), int(color[2]))


def decompose_faction_textures(
    faction_textures: Mapping[str, bytes | Image.Image],
    *,
    diff_threshold: int = 8,
) -> dict[str, Any]:
    """Decompose 2+ faction diffuse textures into 1 base template + mask + color map."""
    names = sorted(str(k) for k in faction_textures.keys())
    if len(names) <= 1:
        return {
            "mode": "single",
            "factions": names,
            "base_template_png_bytes": None,
            "mask_png_bytes": None,
            "color_map": {},
            "stats": {"faction_count": len(names)},
        }

    imgs = {k: _to_rgb_image(faction_textures[k]) for k in names}
    w, h = imgs[names[0]].size
    same_size = [k for k in names if imgs[k].size == (w, h)]
    if len(same_size) <= 1:
        return {
            "mode": "single",
            "factions": names,
            "base_template_png_bytes": None,
            "mask_png_bytes": None,
            "color_map": {},
            "stats": {"faction_count": len(names), "reason": "mismatched_dimensions"},
        }

    names = same_size
    n_px = w * h
    arrays = [
        list(imgs[k].get_flattened_data() if hasattr(imgs[k], "get_flattened_data") else imgs[k].getdata())
        for k in names
    ]

    mask_flags = [0] * n_px
    base_tpl_px: list[tuple[int, int, int]] = []
    for i in range(n_px):
        r0, g0, b0 = arrays[0][i]
        max_d = 0
        for arr in arrays[1:]:
            r1, g1, b1 = arr[i]
            d = max(abs(r1 - r0), abs(g1 - g0), abs(b1 - b0))
            if d > max_d:
                max_d = d
        if max_d > diff_threshold:
            mask_flags[i] = 255
            lum = int(0.299 * r0 + 0.587 * g0 + 0.114 * b0)
            base_tpl_px.append((lum, lum, lum))
        else:
            base_tpl_px.append((r0, g0, b0))

    masked_indices = [i for i, f in enumerate(mask_flags) if f]
    if not masked_indices:
        return {
            "mode": "single",
            "factions": names,
            "base_template_png_bytes": None,
            "mask_png_bytes": None,
            "color_map": {},
            "stats": {"faction_count": len(names), "reason": "identical_across_factions"},
        }

    color_map: dict[str, dict[str, Any]] = {}
    cnt = len(masked_indices)
    for idx, fname in enumerate(names):
        arr = arrays[idx]
        sr = sg = sb = 0
        for i in masked_indices:
            r, g, b = arr[i]
            sr += r
            sg += g
            sb += b
        mr, mg, mb = round(sr / cnt), round(sg / cnt), round(sb / cnt)
        color_map[fname] = {"rgb": [mr, mg, mb], "hex": f"#{mr:02x}{mg:02x}{mb:02x}"}

    base_im = Image.new("RGB", (w, h))
    base_im.putdata(base_tpl_px)
    base_buf = io.BytesIO()
    base_im.save(base_buf, format="PNG", optimize=True)

    mask_im = Image.new("L", (w, h))
    mask_im.putdata(mask_flags)
    mask_buf = io.BytesIO()
    mask_im.save(mask_buf, format="PNG", optimize=True)

    return {
        "mode": "palette_dedup",
        "factions": names,
        "base_template_png_bytes": base_buf.getvalue(),
        "mask_png_bytes": mask_buf.getvalue(),
        "color_map": color_map,
        "stats": {
            "width": w,
            "height": h,
            "faction_count": len(names),
            "mask_pixels": cnt,
            "mask_coverage_pct": round(cnt / n_px * 100.0, 2),
            "invariant_pct": round((n_px - cnt) / n_px * 100.0, 2),
        },
    }


def synthesize_faction_texture(
    base_template_png_bytes: bytes,
    mask_png_bytes: bytes,
    target_color: tuple[int, int, int] | list[int] | str,
) -> bytes:
    """Re-color masked pixels of ``base_template`` with ``target_color`` while preserving shading."""
    base_im = Image.open(io.BytesIO(base_template_png_bytes)).convert("RGB")
    mask_im = Image.open(io.BytesIO(mask_png_bytes)).convert("L")
    if base_im.size != mask_im.size:
        mask_im = mask_im.resize(base_im.size, Image.Resampling.NEAREST)

    tr, tg, tb = _parse_color(target_color)
    base_px = list(base_im.get_flattened_data() if hasattr(base_im, "get_flattened_data") else base_im.getdata())
    mask_px = list(mask_im.get_flattened_data() if hasattr(mask_im, "get_flattened_data") else mask_im.getdata())

    masked_lums = [base_px[i][0] for i, m in enumerate(mask_px) if m > 127]
    mean_lum = max(1.0, (sum(masked_lums) / len(masked_lums)) if masked_lums else 128.0)

    out_px: list[tuple[int, int, int]] = []
    for i, m in enumerate(mask_px):
        if m <= 127:
            out_px.append(base_px[i])
        else:
            scale = base_px[i][0] / mean_lum
            out_px.append((
                max(0, min(255, int(tr * scale))),
                max(0, min(255, int(tg * scale))),
                max(0, min(255, int(tb * scale))),
            ))

    out_im = Image.new("RGB", base_im.size)
    out_im.putdata(out_px)
    buf = io.BytesIO()
    out_im.save(buf, format="PNG")
    return buf.getvalue()


def decompose_faction_patches(
    faction_textures: Mapping[str, bytes | Image.Image],
    *,
    diff_threshold: int = 8,
) -> dict[str, Any]:
    """Lossless outer-bbox separation for textures whose color AND emblems both differ.

    Stores:
    - 1 shared ``base_png_bytes`` (the invariant pixels across all factions)
    - Per-faction ``patches[faction]``: tight RGBA PNG cropped to the outer diff bbox
      (with invariant pixels transparent ``alpha=0``), preserving exact colors + emblems.
    """
    names = sorted(str(k) for k in faction_textures.keys())
    if len(names) <= 1:
        return {"mode": "single", "factions": names, "base_png_bytes": None, "bbox": None, "patches": {}}

    imgs = {k: _to_rgb_image(faction_textures[k]) for k in names}
    w, h = imgs[names[0]].size
    same_size = [k for k in names if imgs[k].size == (w, h)]
    if len(same_size) <= 1:
        return {"mode": "single", "factions": names, "base_png_bytes": None, "bbox": None, "patches": {}}
    names = same_size
    n_px = w * h
    arrays = [
        list(imgs[k].get_flattened_data() if hasattr(imgs[k], "get_flattened_data") else imgs[k].getdata())
        for k in names
    ]

    mask_flags = [0] * n_px
    x0, y0, x1, y1 = w, h, -1, -1
    for i in range(n_px):
        r0, g0, b0 = arrays[0][i]
        for arr in arrays[1:]:
            r1, g1, b1 = arr[i]
            if max(abs(r1 - r0), abs(g1 - g0), abs(b1 - b0)) > diff_threshold:
                mask_flags[i] = 255
                x = i % w
                y = i // w
                if x < x0: x0 = x
                if y < y0: y0 = y
                if x > x1: x1 = x
                if y > y1: y1 = y
                break

    if x1 < x0 or y1 < y0:
        return {"mode": "single", "factions": names, "base_png_bytes": None, "bbox": None, "patches": {}}

    # Save 1 shared base (copy of first image; invariant pixels are identical across all factions)
    base_buf = io.BytesIO()
    imgs[names[0]].convert("RGBA").save(base_buf, format="PNG", optimize=True)

    bw = x1 - x0 + 1
    bh = y1 - y0 + 1
    patches: dict[str, bytes] = {}
    for idx, fname in enumerate(names):
        arr = arrays[idx]
        patch_px: list[tuple[int, int, int, int]] = []
        for py in range(y0, y1 + 1):
            row_off = py * w
            for px in range(x0, x1 + 1):
                i = row_off + px
                if mask_flags[i]:
                    r, g, b = arr[i]
                    patch_px.append((r, g, b, 255))
                else:
                    patch_px.append((0, 0, 0, 0))
        pim = Image.new("RGBA", (bw, bh))
        pim.putdata(patch_px)
        pbuf = io.BytesIO()
        pim.save(pbuf, format="PNG", optimize=True)
        patches[fname] = pbuf.getvalue()

    cnt = sum(1 for f in mask_flags if f)
    return {
        "mode": "patch_dedup",
        "factions": names,
        "base_png_bytes": base_buf.getvalue(),
        "bbox": [x0, y0, x1 + 1, y1 + 1],
        "patches": patches,
        "stats": {
            "width": w,
            "height": h,
            "patch_size": [bw, bh],
            "mask_pixels": cnt,
            "invariant_pct": round((n_px - cnt) / n_px * 100.0, 2),
        },
    }


def apply_faction_patch(
    base_png_bytes: bytes,
    patch_png_bytes: bytes,
    bbox: list[int] | tuple[int, int, int, int],
) -> bytes:
    """Losslessly composite a cropped RGBA faction patch back onto the shared base image."""
    base_im = Image.open(io.BytesIO(base_png_bytes)).convert("RGBA")
    patch_im = Image.open(io.BytesIO(patch_png_bytes)).convert("RGBA")
    base_im.alpha_composite(patch_im, (int(bbox[0]), int(bbox[1])))
    buf = io.BytesIO()
    base_im.save(buf, format="PNG")
    return buf.getvalue()
