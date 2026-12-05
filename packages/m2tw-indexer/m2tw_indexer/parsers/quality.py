"""Zero-dependency pure-Python dual Quality Gate: 3D Mesh Geometry (S/A/B/C) + Skin Texture (A/B/C)."""

from __future__ import annotations

import re
import struct
from pathlib import Path
from typing import Any

from m2tw_mesh.mesh import grade_mesh_detail, parse_mesh_file


def read_texture_dimensions(path: Path) -> tuple[int, int] | None:
    """Read (width, height) from M2TW .texture, .dds, or .tga files without Pillow."""
    try:
        with path.open("rb") as fp:
            header = fp.read(256)
    except OSError:
        return None
    if len(header) < 18:
        return None

    low = path.suffix.lower()
    if low in {".dds", ".texture"}:
        idx = header.find(b"DDS ")
        if idx != -1 and idx + 20 <= len(header):
            height, width = struct.unpack("<II", header[idx + 12 : idx + 20])
            return (int(width), int(height))
        return None

    if low == ".tga":
        width, height = struct.unpack("<HH", header[12:16])
        return (int(width), int(height))

    return None


def load_skeleton_names(skel_path: Path) -> set[str]:
    """Extract defined skeleton names from descr_skeleton.txt."""
    text = skel_path.read_text(encoding="latin-1", errors="ignore")
    return set(re.findall(r"^type\s+(\S+)", text, re.M))


def evaluate_unit_quality(
    unit: dict[str, Any],
    mdb_models: dict[str, dict[str, Any]],
    known_skeletons: set[str],
    source_dir: Path,
    *,
    grade_a_px: int = 1024,
    grade_b_px: int = 512,
    official_fallback_paths: set[str] | None = None,
) -> tuple[str, dict[str, Any], list[str]]:
    """Evaluate a unit on BOTH 3D Mesh geometry detail (`mesh_grade`: S/A/B/C) and Skin quality (`skin_grade`: A/B/C).

    Returns (overall_grade: 'A'|'B'|'C', checks_dict, dependency_rel_paths).
    """
    model_keys = unit.get("armour_models") or ([unit["soldier_model"]] if unit.get("soldier_model") else [])
    fallback = official_fallback_paths or set()

    dep_paths: set[str] = set()
    missing_critical: set[str] = set()
    missing_sprites: set[str] = set()
    fallback_hits: set[str] = set()
    missing_models: list[str] = []
    unknown_skeletons: list[str] = []
    skeletons_used: set[str] = set()

    max_w = 0
    max_h = 0
    has_normal = False

    best_soldier_tris = 0
    best_vertices = 0
    best_submeshes = 0
    best_mesh_bytes = 0
    lod_levels = 0
    mesh_found = False

    for mk in model_keys:
        entry = mdb_models.get(mk.lower())
        if not entry:
            missing_models.append(mk)
            continue

        for sk in entry.get("skeletons", []):
            skeletons_used.add(sk)
            if known_skeletons and sk not in known_skeletons:
                unknown_skeletons.append(sk)

        meshes = entry.get("meshes", [])
        lod_levels = max(lod_levels, len(meshes))
        # Inspect LOD0 mesh first (or largest mesh if naming lacks lod0)
        lod0_candidates = [m for m in meshes if "lod0" in m.lower()] or meshes[:1]

        for rel_no_data in meshes + entry.get("textures", []) + entry.get("normals", []) + entry.get("sprites", []):
            rel = rel_no_data if rel_no_data.lower().startswith("data/") else f"data/{rel_no_data}"
            dep_paths.add(rel)
            fp = source_dir / Path(*rel.split("/"))
            if not fp.is_file():
                if rel.lower() in fallback:
                    fallback_hits.add(rel)
                    if rel_no_data in entry.get("normals", []):
                        has_normal = True
                    continue
                if rel.lower().endswith(".spr"):
                    missing_sprites.add(rel)
                else:
                    missing_critical.add(rel)
                continue

            if rel_no_data in entry.get("normals", []):
                has_normal = True
            if rel_no_data in entry.get("textures", []):
                dims = read_texture_dimensions(fp)
                if dims:
                    w, h = dims
                    if w * h > max_w * max_h:
                        max_w, max_h = w, h
            if rel_no_data in lod0_candidates:
                m_info = parse_mesh_file(fp)
                if m_info.get("valid"):
                    mesh_found = True
                    if m_info["soldier_triangles"] > best_soldier_tris:
                        best_soldier_tris = m_info["soldier_triangles"]
                        best_vertices = m_info["vertices"]
                        best_submeshes = m_info["submeshes"]
                        best_mesh_bytes = m_info["file_bytes"]

    max_dim = max(max_w, max_h)
    if missing_models or missing_critical or unknown_skeletons or (max_dim > 0 and max_dim < grade_b_px):
        skin_grade = "C"
    elif max_dim >= grade_a_px and has_normal:
        skin_grade = "A"
    elif max_dim >= grade_b_px or (max_dim == 0 and not missing_models and not missing_critical):
        skin_grade = "B"
    else:
        skin_grade = "C"

    mesh_grade = grade_mesh_detail(best_soldier_tris, missing_mesh=not mesh_found)
    # Overall legacy quality_grade stays backward-compatible (skin + completeness) while mesh_grade & skin_grade are exposed independently
    if missing_models or missing_critical or unknown_skeletons:
        overall_grade = "C"
    elif skin_grade == "A":
        overall_grade = "A"
    elif skin_grade == "B" or mesh_grade in {"S", "A"}:
        overall_grade = "B"
    else:
        overall_grade = "C"

    reskin_candidate = (mesh_grade in {"S", "A"}) and (skin_grade in {"B", "C"}) and not missing_models

    checks = {
        "mesh_grade": mesh_grade,
        "skin_grade": skin_grade,
        "reskin_candidate": reskin_candidate,
        "soldier_triangles": best_soldier_tris,
        "mesh_vertices": best_vertices,
        "mesh_submeshes": best_submeshes,
        "mesh_lod0_bytes": best_mesh_bytes,
        "mesh_lod_count": lod_levels,
        "skeletons": sorted(skeletons_used),
        "max_texture_res": [max_w, max_h],
        "has_normal_map": has_normal,
        "official_fallback_count": len(fallback_hits),
        "missing_models": missing_models[:10],
        "missing_critical_count": len(missing_critical),
        "missing_critical_sample": sorted(missing_critical)[:5],
        "missing_sprites_count": len(missing_sprites),
        "unknown_skeletons": sorted(set(unknown_skeletons)),
    }
    return overall_grade, checks, sorted(dep_paths)
