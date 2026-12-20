"""Texture bin-packing & UVTransform package."""

from .atlas import compose_2x1_m2tw_texture, pack_textures_to_atlas
from .att_patch_packer import AttPatchSpec, pack_attachment_patches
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
    "AttPatchSpec",
    "UVIsland",
    "compose_2x1_m2tw_texture",
    "composite_attachment_atlas",
    "composite_island_atlas",
    "dissect_attachment_patch",
    "extract_uv_islands",
    "find_shared_vertices",
    "has_wrapped_uv",
    "pack_attachment_patches",
    "pack_textures_to_atlas",
    "pack_uv_islands",
    "transform_island_uv_dx",
]
