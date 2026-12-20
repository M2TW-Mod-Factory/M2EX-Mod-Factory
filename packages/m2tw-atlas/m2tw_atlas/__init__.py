"""Texture bin-packing & UVTransform package."""

from .atlas import pack_textures_to_atlas
from .uv_island_packer import (
    UVIsland,
    composite_attachment_atlas,
    composite_island_atlas,
    dissect_attachment_patch,
    extract_uv_islands,
    find_shared_vertices,
    has_wrapped_uv,
    pack_uv_islands,
    transform_island_uv_dx,
)

__all__ = [
    "UVIsland",
    "composite_attachment_atlas",
    "composite_island_atlas",
    "dissect_attachment_patch",
    "extract_uv_islands",
    "find_shared_vertices",
    "has_wrapped_uv",
    "pack_textures_to_atlas",
    "pack_uv_islands",
    "transform_island_uv_dx",
]
