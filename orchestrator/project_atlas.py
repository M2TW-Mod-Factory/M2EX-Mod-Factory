"""Project-level AttachmentSets (slot 1) mega-atlas packer and M2TW DDS encoder.

Takes a deduplicated list of dissected weapon/shield/scabbard items across a project
and packs them into 1 (or 2+ on overflow) shared power-of-two ``AttachmentSets`` atlases,
optionally compressed with DXT1 / DXT5 via Pillow's native DDS encoder.
"""

from __future__ import annotations

import io
import json
import struct
from pathlib import Path
from typing import Any, Iterable, Sequence

from PIL import Image

from m2tw_atlas import composite_attachment_atlas, has_wrapped_uv

_DEFAULT_TEX_PREFIX = bytearray(48)
struct.pack_into("<III", _DEFAULT_TEX_PREFIX, 0, 1, 48, 0)
_DEFAULT_TEX_PREFIX[12:16] = b"dds\x00"


def encode_m2tw_texture_bytes(
    img: Image.Image,
    *,
    compression: str = "DXT5",
    prefix_template: bytes | None = None,
) -> bytes:
    """Encode a PIL Image as an M2TW ``.texture`` binary (48-byte prefix + DDS payload).

    ``compression`` supports ``"DXT1"``, ``"DXT5"``, or ``"RGBA8"`` (uncompressed BGRA).
    """
    mode = compression.upper()
    rgba = img.convert("RGBA")
    if prefix_template is not None and len(prefix_template) >= 48:
        prefix = bytes(prefix_template[:48])
    else:
        prefix = bytes(_DEFAULT_TEX_PREFIX)

    buf = io.BytesIO()
    if mode in ("DXT1", "DXT5"):
        rgba.save(buf, format="DDS", pixel_format=mode)
    elif mode == "RGBA8":
        rgba.save(buf, format="DDS")
    else:
        raise ValueError(f"Unsupported DDS compression '{compression}'; expected DXT1, DXT5, or RGBA8.")
    return prefix + buf.getvalue()


def pack_project_attachment_atlases(
    items: Iterable[dict[str, Any]],
    *,
    atlas_prefix: str = "att_atlas",
    atlas_width: int = 1024,
    max_atlas_size: int = 2048,
    margin: int = 2,
    pad_px: int = 2,
    compression: str = "DXT5",
    encode_bytes: bool = True,
    prefix_template: bytes | None = None,
) -> dict[str, Any]:
    """Deduplicate project weapons/shields and pack them into 1+ shared ``AttachmentSets`` atlases.

    Each item dict accepts:
      - ``item_id`` (str): unique dedup key (e.g. ``"dlv_ext::arquebus_32"`` or content SHA).
      - ``diffuse`` (``PIL.Image.Image``)
      - ``uvs`` (flat sequence of float UVs)
      - ``indices`` (triangle vertex indices)
    Optional keys: ``normal`` (``PIL.Image.Image``), ``group`` (str), ``role`` (str).

    Automatically spills over to a second/subsequent atlas if adding the next item would
    exceed ``max_atlas_size`` (e.g. ``2048x2048``).
    """
    deduped: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    skipped: list[dict[str, str]] = []

    for idx, raw in enumerate(items):
        item_id = str(raw.get("item_id") or f"item_{idx}")
        if item_id in seen_ids:
            continue
        seen_ids.add(item_id)
        if has_wrapped_uv(raw["uvs"], raw["indices"]):
            skipped.append({"item_id": item_id, "reason": "wrapped_uv"})
            continue
        entry = dict(raw)
        entry["item_id"] = item_id
        entry["source_id"] = item_id
        entry["group"] = str(raw.get("group") or item_id)
        entry["slot"] = 1
        deduped.append(entry)

    buckets: list[list[dict[str, Any]]] = []
    current_bucket: list[dict[str, Any]] = []
    current_packed: dict[str, Any] | None = None

    def _try_pack(bucket: Sequence[dict[str, Any]]) -> dict[str, Any]:
        return composite_attachment_atlas(
            bucket,
            atlas_width=atlas_width,
            max_atlas_size=max_atlas_size,
            margin=margin,
            pad_px=pad_px,
            force_pow2=True,
            strict=True,
        )

    for item in deduped:
        candidate = current_bucket + [item]
        try:
            packed = _try_pack(candidate)
            current_bucket = candidate
            current_packed = packed
        except ValueError:
            if current_bucket:
                buckets.append(current_bucket)
                try:
                    current_packed = _try_pack([item])
                    current_bucket = [item]
                except ValueError as exc:
                    skipped.append({"item_id": item["item_id"], "reason": str(exc)})
                    current_bucket = []
                    current_packed = None
            else:
                skipped.append({"item_id": item["item_id"], "reason": "exceeds_max_atlas_size"})

    if current_bucket:
        buckets.append(current_bucket)

    atlases: list[dict[str, Any]] = []
    item_bindings: dict[str, dict[str, Any]] = {}

    for b_idx, bucket in enumerate(buckets):
        atlas_name = f"{atlas_prefix}_{b_idx + 1:02d}"
        packed = _try_pack(bucket)
        diff_img = packed["diffuse_atlas"]
        norm_img = packed["normal_atlas"]
        diff_bytes = (
            encode_m2tw_texture_bytes(diff_img, compression=compression, prefix_template=prefix_template)
            if encode_bytes
            else None
        )
        norm_bytes = (
            encode_m2tw_texture_bytes(norm_img, compression=compression, prefix_template=prefix_template)
            if (encode_bytes and norm_img is not None)
            else None
        )
        item_ids = [it["item_id"] for it in bucket]
        atlases.append(
            {
                "name": atlas_name,
                "size": packed["atlas_size"],
                "used_height": packed["used_height"],
                "utilization": packed["utilization"],
                "island_count": packed["island_count"],
                "item_ids": item_ids,
                "compression": compression.upper(),
                "diffuse_atlas": diff_img,
                "normal_atlas": norm_img,
                "diffuse_bytes": diff_bytes,
                "normal_bytes": norm_bytes,
            }
        )
        for item_id in item_ids:
            item_bindings[item_id] = {
                "atlas_name": atlas_name,
                "atlas_index": b_idx,
                "uv_map": packed["uv_overrides"].get(item_id, {}),
            }

    return {
        "atlas_count": len(atlases),
        "unique_items_packed": len(item_bindings),
        "skipped": skipped,
        "atlases": atlases,
        "item_bindings": item_bindings,
    }


def compile_attachment_recipe_json(
    recipe_path: Path,
    out_dir: Path,
    *,
    compression: str = "DXT5",
    atlas_width: int = 1024,
    max_atlas_size: int = 2048,
) -> dict[str, Any]:
    """Compile a JSON recipe of attachment items into `.texture` atlases + manifest JSON.

    Recipe schema::

        {
          "atlas_prefix": "att_atlas",
          "items": [
            {
              "item_id": "dlv_ext::arquebus_32",
              "group": "primaryactive0",
              "diffuse_path": "path/to/diffuse.png",
              "normal_path": "path/to/normal.png",
              "uvs": [0.1, 0.1, ...],
              "indices": [0, 1, 2, ...]
            }
          ]
        }
    """
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    base_dir = recipe_path.parent
    loaded_items: list[dict[str, Any]] = []
    for raw in recipe.get("items", []):
        diff_p = Path(raw["diffuse_path"])
        if not diff_p.is_absolute():
            diff_p = base_dir / diff_p
        diff_img = Image.open(diff_p).convert("RGBA")
        norm_img = None
        if raw.get("normal_path"):
            norm_p = Path(raw["normal_path"])
            if not norm_p.is_absolute():
                norm_p = base_dir / norm_p
            norm_img = Image.open(norm_p).convert("RGBA")
        loaded_items.append(
            {
                "item_id": raw["item_id"],
                "group": raw.get("group", raw["item_id"]),
                "role": raw.get("role", "attachment"),
                "uvs": raw["uvs"],
                "indices": raw["indices"],
                "diffuse": diff_img,
                "normal": norm_img,
            }
        )

    packed = pack_project_attachment_atlases(
        loaded_items,
        atlas_prefix=str(recipe.get("atlas_prefix") or "att_atlas"),
        atlas_width=atlas_width,
        max_atlas_size=max_atlas_size,
        compression=compression,
        encode_bytes=True,
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    written_atlases: list[dict[str, Any]] = []
    for atl in packed["atlases"]:
        diff_file = out_dir / f"{atl['name']}_diff.texture"
        diff_file.write_bytes(atl["diffuse_bytes"])
        norm_file_str = None
        if atl["normal_bytes"] is not None:
            norm_file = out_dir / f"{atl['name']}_norm.texture"
            norm_file.write_bytes(atl["normal_bytes"])
            norm_file_str = norm_file.name
        written_atlases.append(
            {
                "name": atl["name"],
                "size": list(atl["size"]),
                "used_height": atl["used_height"],
                "utilization": atl["utilization"],
                "island_count": atl["island_count"],
                "compression": atl["compression"],
                "diffuse_file": diff_file.name,
                "diffuse_bytes": len(atl["diffuse_bytes"]),
                "normal_file": norm_file_str,
                "normal_bytes": len(atl["normal_bytes"]) if atl["normal_bytes"] else 0,
                "item_ids": atl["item_ids"],
            }
        )

    manifest = {
        "atlas_count": packed["atlas_count"],
        "unique_items_packed": packed["unique_items_packed"],
        "skipped": packed["skipped"],
        "atlases": written_atlases,
        "item_bindings": {
            iid: {
                "atlas_name": b["atlas_name"],
                "atlas_index": b["atlas_index"],
                "uv_map": {str(k): [round(v[0], 6), round(v[1], 6)] for k, v in b["uv_map"].items()},
            }
            for iid, b in packed["item_bindings"].items()
        },
    }
    manifest_path = out_dir / "attachment_atlas_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return {
        "ok": True,
        "out_dir": str(out_dir),
        "manifest_path": str(manifest_path),
        "atlas_count": packed["atlas_count"],
        "unique_items_packed": packed["unique_items_packed"],
        "skipped": packed["skipped"],
        "atlases": written_atlases,
    }
