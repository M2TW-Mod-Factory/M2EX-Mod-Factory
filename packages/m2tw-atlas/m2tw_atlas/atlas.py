"""Texture shelf-packing and UV transform generator."""

from __future__ import annotations

import hashlib
import io
from typing import Any

from m2tw_core.contracts import AtlasResult


def pack_textures_to_atlas(
    parts: list[dict[str, Any]],
    *,
    atlas_size: int = 1024,
) -> tuple[bytes, AtlasResult]:
    """Pack RGBA/PNG part textures into a square atlas PNG and return `AtlasResult`."""
    from PIL import Image

    count = max(1, len(parts))
    cols = 1
    while cols * cols < count:
        cols += 1
    cell = max(64, atlas_size // cols)
    canvas = Image.new("RGBA", (cols * cell, cols * cell), (0, 0, 0, 0))
    uv_transforms: dict[str, dict[str, Any]] = {}

    for idx, part in enumerate(parts):
        pid = str(part.get("part_id") or f"part_{idx}")
        col = idx % cols
        row = idx // cols
        u_scale = 1.0 / cols
        v_scale = 1.0 / cols
        u_off = col * u_scale
        v_off = row * v_scale
        png_bytes = part.get("png_bytes")
        if png_bytes:
            im = Image.open(io.BytesIO(png_bytes)).convert("RGBA").resize((cell, cell), Image.Resampling.LANCZOS)
            canvas.paste(im, (col * cell, row * cell))
        uv_transforms[pid] = {
            "u_offset": round(u_off, 6),
            "v_offset": round(v_off, 6),
            "u_scale": round(u_scale, 6),
            "v_scale": round(v_scale, 6),
            "slot": idx,
        }

    buf = io.BytesIO()
    canvas.save(buf, format="PNG")
    out_bytes = buf.getvalue()
    return out_bytes, AtlasResult(
        atlas_sha256=hashlib.sha256(out_bytes).hexdigest(),
        atlas_format="PNG_RGBA",
        dimensions=canvas.size,
        uv_transforms=uv_transforms,
    )


def compose_2x1_m2tw_texture(
    left_raw: bytes,
    right_raw: bytes,
    *,
    cell_size: int = 1024,
) -> bytes:
    """Compose two M2TW `.texture`/DDS/PNG images side-by-side into a valid `2W x H` `.texture`.

    Single source of truth for both body+head atlases (`[0.00, 0.25]` | `[0.25, 0.50]`)
    and shared 2-unit weapon atlases (`[0.50, 0.75]` | `[0.75, 1.00]`).
    Reuses `reskin.decode_texture_bytes` and `encode_image_to_m2tw_texture`.
    """
    from PIL import Image

    from .reskin import decode_texture_bytes, encode_image_to_m2tw_texture

    img_l, hdr_l = decode_texture_bytes(left_raw)
    img_r, _ = decode_texture_bytes(right_raw)
    img_l = img_l.convert("RGBA").resize((cell_size, cell_size), Image.Resampling.LANCZOS)
    img_r = img_r.convert("RGBA").resize((cell_size, cell_size), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (cell_size * 2, cell_size), (0, 0, 0, 255))
    canvas.paste(img_l, (0, 0))
    canvas.paste(img_r, (cell_size, 0))
    out = encode_image_to_m2tw_texture(canvas, header_48=hdr_l)
    if len(out) < 52 or out[0x30:0x34] != b"DDS ":
        raise ValueError("Encoded 2x1 M2TW .texture is missing DDS magic at 0x30")
    return out
