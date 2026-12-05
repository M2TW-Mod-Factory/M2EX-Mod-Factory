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
