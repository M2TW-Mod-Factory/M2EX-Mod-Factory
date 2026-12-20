"""Binary `.mesh` and `.cas` skeleton/animation parsers."""

from .cas_anim import (
    check_mesh_skeleton_compatibility,
    parse_cas_skeleton_bytes,
    parse_descr_skeleton_text,
    parse_pack_anim_bytes,
    parse_skeleton_hierarchy_bytes,
    validate_skeleton_hit_events,
)
from .cas_idx import read_pack_anim_entry, read_skeleton_dat_entry
from .cas_mesh import (
    extract_cas_texture_refs,
    normalize_cas_texture_ref,
    parse_cas_static_bytes,
    parse_cas_static_file,
)
from .mesh import (
    classify_mesh_rig_bytes,
    classify_submesh_role,
    extract_mesh_geometry_bytes,
    find_true_vcount_in_mesh,
    merge_mesh_bytes,
    parse_mesh_bytes,
    repair_mesh_boost_ids,
    swap_mesh_head_and_weapons,
)

__all__ = [
    "check_mesh_skeleton_compatibility",
    "classify_mesh_rig_bytes",
    "classify_submesh_role",
    "extract_cas_texture_refs",
    "extract_mesh_geometry_bytes",
    "find_true_vcount_in_mesh",
    "merge_mesh_bytes",
    "normalize_cas_texture_ref",
    "parse_cas_skeleton_bytes",
    "parse_cas_static_bytes",
    "parse_cas_static_file",
    "parse_descr_skeleton_text",
    "parse_mesh_bytes",
    "parse_pack_anim_bytes",
    "parse_skeleton_hierarchy_bytes",
    "read_pack_anim_entry",
    "read_skeleton_dat_entry",
    "repair_mesh_boost_ids",
    "swap_mesh_head_and_weapons",
    "validate_skeleton_hit_events",
]
