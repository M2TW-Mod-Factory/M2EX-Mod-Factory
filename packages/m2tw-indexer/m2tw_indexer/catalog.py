"""Catalog enrichment, CAS dual Mesh×Skin re-scoring, and fast metadata queries for Unit Studio."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.parsers.edu import parse_edu_text
from m2tw_mesh.mesh import grade_mesh_detail, parse_mesh_bytes
from m2tw_modeldb.modeldb import parse_modeldb_text
from m2tw_indexer.parsers.quality import read_texture_dimensions
from m2tw_indexer.reconstruct import load_mod_index


def _decode_m2_text(raw: bytes) -> str:
    for enc in ("utf-16", "utf-16-le", "utf-8-sig", "cp1252"):
        try:
            txt = raw.decode(enc)
            if "{" in txt and "}" in txt:
                return txt
        except Exception:
            continue
    return raw.decode("latin-1", errors="ignore")


def _parse_text_kv(raw: bytes) -> dict[str, str]:
    txt = _decode_m2_text(raw)
    out: dict[str, str] = {}
    for m in re.finditer(r"\{([^}]+)\}\s*([^\r\n]+)", txt):
        out[m.group(1).strip().lower()] = m.group(2).strip()
    return out


def _read_indexed_file_bytes(idx_files: dict[str, dict[str, Any]], rel_lower: str, config: FactoryConfig) -> bytes | None:
    for k, meta in idx_files.items():
        if k.lower() == rel_lower:
            obj_root = config.data_objects_dir if meta["vault"] == "data" else config.media_objects_dir
            p = object_path(obj_root, meta["sha256"])
            if p.is_file():
                return p.read_bytes()
    return None


def _load_official_fallback_paths(config: FactoryConfig) -> set[str]:
    """Collect all relative file paths indexed in official_base (.pack) indexes."""
    paths: set[str] = set()
    if not config.indexes_dir.is_dir():
        return paths
    for p in config.indexes_dir.glob("*.json"):
        try:
            raw = json.loads(p.read_text(encoding="utf-8"))
            if raw.get("tier") == "official_base":
                for rel in raw.get("files", {}).keys():
                    r = rel.lower()
                    paths.add(r)
                    if not r.startswith("data/"):
                        paths.add(f"data/{r}")
        except Exception:
            continue
    return paths


def enrich_units_catalog_from_cas(config: FactoryConfig) -> dict[str, Any]:
    """Enrich & re-score `catalog/units_catalog.json` directly from CAS (no re-copying mods!).

    Populates every catalog unit with:
      - full `stats` (primary/secondary weapon, mount, armour, morale, cost, attributes)
      - `orig_name`, `orig_desc_short`, `orig_desc` from `data/text/export_units.txt`
      - `unit_card_sha256` & `info_card_sha256`
      - **Dual Quality Gate**:
          * `mesh_grade` (S/A/B/C) + exact `soldier_triangles`, `mesh_vertices`, `mesh_submeshes`, `skeletons`
          * `skin_grade` (A/B/C) + `max_texture_res`, `has_normal_map`, official `.pack` fallback check
          * `reskin_candidate` (True when Mesh is S/A and Skin is B/C — prime reskin/ug base!)
    """
    cat_path = config.catalog_dir / "units_catalog.json"
    if not cat_path.is_file():
        return {"enriched": 0, "error": "units_catalog.json not found"}

    cat = json.loads(cat_path.read_text(encoding="utf-8"))
    units: dict[str, dict[str, Any]] = cat.get("units", {})
    official_fallback = _load_official_fallback_paths(config)

    by_mod: dict[str, list[str]] = {}
    for uid, u in units.items():
        by_mod.setdefault(u["source_mod"], []).append(uid)

    enriched = 0
    cards_found = 0
    mesh_grade_counts = {"S": 0, "A": 0, "B": 0, "C": 0}
    skin_grade_counts = {"A": 0, "B": 0, "C": 0}
    reskin_candidates = 0

    # Cache parsed mesh metrics & texture dims per CAS sha256 across all units
    mesh_cache: dict[str, dict[str, Any]] = {}
    tex_cache: dict[str, tuple[int, int] | None] = {}

    for mod_id, uids in by_mod.items():
        try:
            idx = load_mod_index(mod_id, config)
        except FileNotFoundError:
            continue
        files = idx.get("files", {})
        files_lower = {k.lower(): meta for k, meta in files.items()}

        # Parse EDU & modeldb from CAS
        edu_raw = _read_indexed_file_bytes(files, "data/export_descr_unit.txt", config)
        edu_by_dict: dict[str, dict[str, Any]] = {}
        edu_by_type: dict[str, dict[str, Any]] = {}
        if edu_raw:
            for eu in parse_edu_text(edu_raw.decode("latin-1", errors="ignore")):
                if eu.get("dictionary"):
                    edu_by_dict[eu["dictionary"].lower()] = eu
                edu_by_type[eu["type"].lower()] = eu

        mdb_raw = _read_indexed_file_bytes(files, "data/unit_models/battle_models.modeldb", config)
        mdb_models = parse_modeldb_text(mdb_raw.decode("latin-1", errors="ignore")) if mdb_raw else {}

        # Parse export_units.txt from CAS
        eu_txt_raw = _read_indexed_file_bytes(files, "data/text/export_units.txt", config)
        text_kv = _parse_text_kv(eu_txt_raw) if eu_txt_raw else {}

        # Fast card lookup
        unit_cards: dict[str, tuple[str, str]] = {}
        unit_cards_by_faction: dict[tuple[str, str], tuple[str, str]] = {}
        info_cards: dict[str, tuple[str, str]] = {}
        for rel, meta in files.items():
            low = rel.lower()
            if not low.endswith(".tga"):
                continue
            if low.startswith("data/ui/units/"):
                parts = low.split("/")
                fname = parts[-1]
                fac = parts[-2] if len(parts) >= 4 else ""
                if fname.startswith("#"):
                    dkey = fname[1:-4]
                    unit_cards.setdefault(dkey, (rel, meta["sha256"]))
                    if fac:
                        unit_cards_by_faction[(fac, dkey)] = (rel, meta["sha256"])
            elif low.startswith("data/ui/unit_info/"):
                fname = low.split("/")[-1]
                if fname.endswith("_info.tga"):
                    dkey = fname[:-9]
                    info_cards.setdefault(dkey, (rel, meta["sha256"]))

        for uid in uids:
            u = units[uid]
            dkey = (u.get("dictionary") or "").lower()
            tkey = (u.get("original_type") or "").lower()
            eu = edu_by_dict.get(dkey) or edu_by_type.get(tkey)
            if eu:
                u["stats"] = eu["stats"]
                u["armour_models"] = eu.get("armour_models", [])
                u["mount"] = eu.get("mount", "")

            if dkey:
                u["orig_name"] = text_kv.get(dkey, u.get("original_type", ""))
                u["orig_desc_short"] = text_kv.get(f"{dkey}_descr_short", "")
                u["orig_desc"] = text_kv.get(f"{dkey}_descr", "")

                card_hit = None
                for ow in u.get("ownership", []):
                    card_hit = unit_cards_by_faction.get((ow.lower(), dkey))
                    if card_hit:
                        break
                if not card_hit:
                    card_hit = unit_cards.get(dkey)
                if card_hit:
                    u["unit_card_path"] = card_hit[0]
                    u["unit_card_sha256"] = card_hit[1]
                    cards_found += 1

                info_hit = info_cards.get(dkey)
                if info_hit:
                    u["info_card_path"] = info_hit[0]
                    u["info_card_sha256"] = info_hit[1]

            # Dual Mesh×Skin Evaluation directly from CAS objects
            model_keys = u.get("armour_models") or ([u["soldier_model"]] if u.get("soldier_model") else [])
            best_tris = 0
            best_verts = 0
            best_subs = 0
            best_bytes = 0
            best_rig: dict[str, Any] = {}
            lod_count = 0
            mesh_found = False
            max_w = 0
            max_h = 0
            has_normal = False
            missing_models: list[str] = []
            missing_critical: set[str] = set()
            fallback_hits = 0
            skels: set[str] = set()

            for mk in model_keys:
                entry = mdb_models.get(mk.lower())
                if not entry:
                    missing_models.append(mk)
                    continue
                skels.update(entry.get("skeletons", []))
                meshes = entry.get("meshes", [])
                lod_count = max(lod_count, len(meshes))
                lod0_set = set(m for m in meshes if "lod0" in m.lower()) or set(meshes[:1])

                for rel_no_data in meshes + entry.get("textures", []) + entry.get("normals", []):
                    rel_low = rel_no_data.lower() if rel_no_data.lower().startswith("data/") else f"data/{rel_no_data.lower()}"
                    meta = files_lower.get(rel_low)
                    if not meta:
                        if rel_low in official_fallback:
                            fallback_hits += 1
                            if rel_no_data in entry.get("normals", []):
                                has_normal = True
                        else:
                            missing_critical.add(rel_low)
                        continue

                    sha = meta["sha256"]
                    obj_root = config.data_objects_dir if meta["vault"] == "data" else config.media_objects_dir
                    obj_p = object_path(obj_root, sha)

                    if rel_no_data in entry.get("normals", []):
                        has_normal = True
                    if rel_no_data in entry.get("textures", []):
                        if sha not in tex_cache:
                            # read_texture_dimensions checks suffix; read DDS/TGA header directly
                            tex_cache[sha] = _read_cas_tex_dims(obj_p, rel_low)
                        dims = tex_cache[sha]
                        if dims and dims[0] * dims[1] > max_w * max_h:
                            max_w, max_h = dims
                    if rel_no_data in lod0_set and obj_p.is_file():
                        if sha not in mesh_cache:
                            mesh_cache[sha] = parse_mesh_bytes(obj_p.read_bytes(), rel_path=rel_low)
                        mi = mesh_cache[sha]
                        if mi.get("valid"):
                            mesh_found = True
                            if mi["soldier_triangles"] > best_tris:
                                best_tris = mi["soldier_triangles"]
                                best_verts = mi["vertices"]
                                best_subs = mi["submeshes"]
                                best_bytes = mi["file_bytes"]
                                best_rig = mi.get("rig") or {}

            max_dim = max(max_w, max_h)
            if missing_models or missing_critical or (max_dim > 0 and max_dim < config.min_grade_b_texture_px):
                skin_grade = "C"
            elif max_dim >= config.min_grade_a_texture_px and has_normal:
                skin_grade = "A"
            elif max_dim >= config.min_grade_b_texture_px or (max_dim == 0 and not missing_models and not missing_critical):
                skin_grade = "B"
            else:
                skin_grade = "C"

            mesh_grade = grade_mesh_detail(best_tris, missing_mesh=not mesh_found)
            reskin_cand = (mesh_grade in {"S", "A"}) and (skin_grade in {"B", "C"}) and not missing_models

            # Legacy overall quality_grade updated with official_fallback awareness
            if missing_models or missing_critical:
                overall = "C"
            elif skin_grade == "A":
                overall = "A"
            elif skin_grade == "B" or mesh_grade in {"S", "A"}:
                overall = "B"
            else:
                overall = "C"

            u["mesh_grade"] = mesh_grade
            u["skin_grade"] = skin_grade
            u["reskin_candidate"] = reskin_cand
            u["quality_grade"] = overall
            u["checks"] = {
                **(u.get("checks") or {}),
                "mesh_grade": mesh_grade,
                "skin_grade": skin_grade,
                "reskin_candidate": reskin_cand,
                "soldier_triangles": best_tris,
                "mesh_vertices": best_verts,
                "mesh_submeshes": best_subs,
                "mesh_lod0_bytes": best_bytes,
                "mesh_lod_count": lod_count,
                "rig_family": best_rig.get("rig_family"),
                "can_decompose": best_rig.get("can_decompose"),
                "lock_whole_mesh": best_rig.get("lock_whole_mesh"),
                "rig_warning": best_rig.get("rig_warning"),
                "skeletons": sorted(skels),
                "max_texture_res": [max_w, max_h],
                "has_normal_map": has_normal,
                "official_fallback_count": fallback_hits,
                "missing_models": missing_models[:10],
                "missing_critical_count": len(missing_critical),
                "missing_critical_sample": sorted(missing_critical)[:5],
            }

            mesh_grade_counts[mesh_grade] = mesh_grade_counts.get(mesh_grade, 0) + 1
            skin_grade_counts[skin_grade] = skin_grade_counts.get(skin_grade, 0) + 1
            if reskin_cand:
                reskin_candidates += 1
            enriched += 1

    cat["schema"] = "m2ex-units-catalog/v3"
    cat_path.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "enriched": enriched,
        "cards_found": cards_found,
        "total_units": len(units),
        "mesh_grades": mesh_grade_counts,
        "skin_grades": skin_grade_counts,
        "reskin_candidates": reskin_candidates,
    }


def _read_cas_tex_dims(obj_p: Path, orig_rel_low: str) -> tuple[int, int] | None:
    """Read texture dimensions from an extensionless CAS object using original relative filename."""
    import struct

    if not obj_p.is_file():
        return None
    try:
        with obj_p.open("rb") as fp:
            header = fp.read(256)
    except OSError:
        return None
    if len(header) < 18:
        return None
    if orig_rel_low.endswith((".dds", ".texture")):
        idx = header.find(b"DDS ")
        if idx != -1 and idx + 20 <= len(header):
            h, w = struct.unpack("<II", header[idx + 12 : idx + 20])
            return (int(w), int(h))
    elif orig_rel_low.endswith(".tga"):
        w, h = struct.unpack("<HH", header[12:16])
        return (int(w), int(h))
    return None


def list_base_factions_and_mounts(mod_id: str, config: FactoryConfig) -> dict[str, Any]:
    """Read factions (with display names) and mounts from an indexed base mod in CAS."""
    idx = load_mod_index(mod_id, config)
    files = idx.get("files", {})

    factions: list[dict[str, str]] = []
    sm_raw = _read_indexed_file_bytes(files, "data/descr_sm_factions.txt", config)
    exp_raw = _read_indexed_file_bytes(files, "data/text/expanded.txt", config)
    exp_kv = _parse_text_kv(exp_raw) if exp_raw else {}

    if sm_raw:
        sm_txt = sm_raw.decode("latin-1", errors="ignore")
        for blk in re.split(r"(?m)^(?=faction\s+)", sm_txt):
            fm = re.search(r"^faction\s+([^,\r\n]+)", blk, re.M)
            if not fm:
                continue
            fid = fm.group(1).strip()
            cm = re.search(r"^culture\s+(\S+)", blk, re.M)
            rm = re.search(r"^religion\s+(\S+)", blk, re.M)
            dname = exp_kv.get(f"smt_faction_name_{fid.lower()}") or exp_kv.get(fid.lower()) or fid
            factions.append({
                "id": fid,
                "display_name": dname,
                "culture": cm.group(1) if cm else "",
                "religion": rm.group(1) if rm else "",
            })

    mounts: list[str] = []
    mnt_raw = _read_indexed_file_bytes(files, "data/descr_mount.txt", config)
    if mnt_raw:
        mtxt = mnt_raw.decode("latin-1", errors="ignore")
        mounts = sorted(set(m.group(1).strip() for m in re.finditer(r"^type\s+([^\r\n;]+)", mtxt, re.M)))

    return {"mod_id": mod_id, "factions": factions, "mounts": mounts}
