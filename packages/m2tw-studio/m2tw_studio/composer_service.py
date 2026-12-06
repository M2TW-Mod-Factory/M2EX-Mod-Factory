"""Pure Python atomic service functions for Asset Composer & 3D preview."""

from __future__ import annotations

import base64
import functools
import gzip
import hashlib
import io
import json
import logging
import struct
from typing import Any

from m2tw_core.cas import object_path
from m2tw_studio.composer import (
    atlas_parts_and_remap_uvs,
    build_m2tw_mesh_bytes,
    extract_mesh_parts,
    reassemble_mesh_parts,
    split_and_hash_mesh_bytes,
)
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect
from m2tw_mesh.cas_anim import (
    parse_descr_skeleton_text,
    parse_pack_anim_bytes,
    parse_skeleton_hierarchy_bytes,
)
from m2tw_mesh.cas_idx import read_pack_anim_entry, read_skeleton_dat_entry
from m2tw_mesh.mesh import classify_mesh_rig_bytes, classify_submesh_role, extract_mesh_geometry_bytes
from m2tw_modeldb.modeldb import parse_modeldb_text
from m2tw_atlas.reskin import apply_reskin_style, decode_texture_bytes

logger = logging.getLogger(__name__)

_WEAPON_TYPE_KEYWORDS: dict[str, tuple[str, ...]] = {
    "sword": ("sword", "sabre", "falchion", "scimitar", "estoc"),
    "spear": ("spear", "lance", "pike", "halberd", "glaive", "bill"),
    "axe": ("axe", "mace", "hammer", "club", "flail"),
    "bow": ("bow", "longbow"),
    "crossbow": ("crossbow", "arbalest", "pavise"),
    "gun": ("musket", "arquebus", "gun", "pistol", "caliver", "hand_gun"),
    "shield": ("shield", "buckler", "kite", "heater", "pavise"),
    "quiver": ("quiver", "bolts"),
}

_WEAPON_TAG_LABELS: dict[str, str] = {
    "gun": "🔫火槍",
    "crossbow": "🎯十字弓",
    "bow": "🏹弓",
    "spear": "🔱槍矛",
    "sword": "⚔劍",
    "axe": "🪓斧錘",
    "shield": "🛡盾",
    "quiver": "🪶箭袋",
}

# Ordered (category, keywords, compatible_weapon_types) rules for skeleton classification.
_SKELETON_CATEGORY_RULES: tuple[tuple[str, tuple[str, ...], tuple[str, ...]], ...] = (
    ("two_handed_sword", ("2hswordsman",), ("sword",)),
    ("two_handed_axe", ("2h_axe", "2haxe"), ("axe",)),
    ("pike_halberd", ("pike", "halberd"), ("spear",)),
    ("lance", ("lance",), ("spear", "shield")),
    ("spear", ("spear", "javelin"), ("spear", "shield")),
    ("crossbow", ("crossbow", "pavise_crossbow"), ("crossbow", "quiver", "shield")),
    ("bow", ("bowman", "bow"), ("bow", "quiver", "sword")),
    ("gun", ("arquebus", "musket", "handgun", "pistol"), ("gun", "sword")),
    ("axe_mace", ("mace", "axe"), ("axe", "shield")),
    ("non_shield", ("non_shield",), ("sword", "axe", "spear")),
    ("sword", ("swordsman", "sword", "knifeman", "knife", "peasant"), ("sword", "shield")),
)


def classify_skeleton(name: str) -> dict[str, Any]:
    """Classify a skeleton name into track (infantry/cavalry/mount/other), category, and compatible weapons."""
    raw = str(name or "").strip()
    low = raw.lower()
    if not low:
        return {"name": raw, "track": "other", "category": "other", "compatible_weapon_types": []}

    if low.startswith("fs_") and any(k in low for k in ("horse", "camel", "elephant")):
        return {"name": raw, "track": "mount", "category": "mount", "compatible_weapon_types": []}

    is_cavalry = (
        "_hr_" in low
        or "_cr_" in low
        or "elephant_crew" in low
        or "elephant_artillery_crew" in low
        or "elephant_rockett_crew" in low
        or low.startswith("cavalry_")
    )
    is_other = (
        low.startswith(("strat_", "fs_test_"))
        or low in {"princess", "witch"}
        or low.endswith("_pole")
        or "crew_" in low
        or low == "mtw2_knifeman_crew"
        or low in {"mtw2_ballista", "mtw2_catapult", "mtw2_trebuchet"}
    )

    if is_cavalry and not low.endswith("_pole"):
        track = "cavalry"
    elif is_other:
        track = "other"
    elif low.startswith("mtw2_"):
        track = "infantry"
    else:
        track = "other"

    if track == "other":
        return {"name": raw, "track": "other", "category": "other", "compatible_weapon_types": []}

    if "elephant" in low:
        return {"name": raw, "track": track, "category": "elephant", "compatible_weapon_types": ["spear", "bow", "gun"]}

    for cat, kws, compat in _SKELETON_CATEGORY_RULES:
        if any(kw in low for kw in kws):
            return {"name": raw, "track": track, "category": cat, "compatible_weapon_types": list(compat)}

    return {"name": raw, "track": track, "category": "other", "compatible_weapon_types": []}


def weapon_types_for_skeleton(skeleton: str) -> tuple[str, ...]:
    """Return compatible weapon types for a skeleton (empty tuple means unrestricted)."""
    return tuple(classify_skeleton(skeleton).get("compatible_weapon_types") or ())


def detect_weapon_types_in_text(hay: str) -> list[str]:
    """Detect all weapon types matching keywords in a lowercased search string."""
    low = hay.lower()
    return [wt for wt, kws in _WEAPON_TYPE_KEYWORDS.items() if any(k in low for k in kws)]


def resolve_effective_weapon_types(weapon_type: str = "", skeleton: str = "") -> tuple[str, ...] | None:
    """Resolve effective allowed weapon types from optional weapon_type and skeleton constraints.

    Returns None when unrestricted, or a tuple of allowed weapon_type keys (empty tuple = no match).
    """
    wt = str(weapon_type or "").strip().lower()
    compat = weapon_types_for_skeleton(skeleton) if str(skeleton or "").strip() else ()
    if compat:
        if wt:
            return (wt,) if wt in compat else ()
        return compat
    if wt:
        return (wt,)
    return None


def matches_weapon_types(hay: str, allowed_types: tuple[str, ...] | list[str] | None) -> bool:
    """Check whether lowercased text matches any keyword for the allowed weapon types."""
    if allowed_types is None:
        return True
    if not allowed_types:
        return False
    low = hay.lower()
    return any(kw in low for wt in allowed_types for kw in _WEAPON_TYPE_KEYWORDS.get(wt, ()))


def read_media_blob(cfg: FactoryConfig, sha256: str) -> bytes:
    """Read raw or gzipped media blob from CAS by SHA-256."""
    p = object_path(cfg.media_objects_dir, sha256)
    if not p.is_file():
        gz = p.with_suffix(".gz")
        if gz.is_file():
            return gzip.decompress(gz.read_bytes())
        raise FileNotFoundError(f"CAS object not found: {sha256}")
    return p.read_bytes()


_CULTURE_HINTS: dict[str, tuple[str, ...]] = {
    "northern_european": ("england", "france", "hre", "scotland", "denmark", "norway", "teutonic", "en_", "fr_", "hre_", "western", "prussia", "swed", "gothic", "knights"),
    "southern_european": ("spain", "portugal", "milan", "venice", "sicily", "papal", "aragon", "ln_", "se_", "italian", "crusader"),
    "eastern_european": ("poland", "hungary", "russia", "rus", "ee_", "lithuania", "novgorod", "kiev", "bohemia", "baltic"),
    "middle_eastern": ("egypt", "turks", "moors", "mongol", "timurid", "me_", "arab", "saracen", "mamluk", "camel", "persia", "kwarezm"),
    "greek": ("byzantine", "byz", "greek", "varangian", "kataphrakt"),
    "mesoamerican": ("aztec", "maya", "apache", "americas", "chichimeca"),
}


@functools.lru_cache(maxsize=2048)
def _cached_mesh_split_shas(
    media_objects_dir: str, mesh_sha: str, rel_path: str
) -> tuple[bool, str | None, str | None, tuple[dict[str, str], ...], str]:
    """Check splittability and compute canonical body & weapon_kit SHA-256s (cached by mesh_sha)."""
    from pathlib import Path

    p = object_path(Path(media_objects_dir), mesh_sha)
    if not p.is_file():
        return False, None, None, (), "missing_blob"
    try:
        res = split_and_hash_mesh_bytes(p.read_bytes(), rel_path=rel_path)
    except Exception as exc:
        return False, None, None, (), f"split_error:{exc}"
    wk_list = tuple(res.get("weapon_kit_sha256s") or ())
    wk_set_sha: str | None = None
    if res["splittable"] and wk_list:
        h = hashlib.sha256()
        for wk in sorted(wk_list, key=lambda x: (x["group"], x["name"], x["sha256"])):
            h.update(f"{wk['group']}:{wk['name']}:{wk['sha256']};".encode("utf-8"))
        wk_set_sha = h.hexdigest()
    return (
        bool(res["splittable"]),
        res.get("body_sha256"),
        wk_set_sha,
        wk_list,
        str(res.get("reason") or "unknown"),
    )


def _dedup_items_by_split_sha(
    cfg: FactoryConfig, items: list[dict[str, Any]], *, mode: str
) -> list[dict[str, Any]]:
    """Deduplicate `body` or `weapon_kit` items using canonical split SHA-256 when pre-split check passes."""
    media_dir = str(cfg.media_objects_dir)
    by_key: dict[str, dict[str, Any]] = {}
    for it in items:
        ok, body_sha, wk_set_sha, wk_list, reason = _cached_mesh_split_shas(
            media_dir, it["mesh_sha"], it["rel_path"]
        )
        it["body_sha256"] = body_sha if ok else None
        it["weapon_kit_set_sha256"] = wk_set_sha if ok else None
        it["weapon_kit_sha256s"] = list(wk_list) if ok else []
        it["split_check"] = reason
        target_sha = body_sha if mode == "body" else wk_set_sha
        dedup_key = f"{mode}:{target_sha}" if (ok and target_sha) else f"raw:{it['mesh_sha']}"
        existing = by_key.get(dedup_key)
        if existing is None:
            it["alt_mesh_shas"] = [it["mesh_sha"]]
            by_key[dedup_key] = it
        else:
            merged_mods = sorted(set(existing.get("mods", [])) | set(it.get("mods", [])))
            existing["mods"] = merged_mods[:6]
            existing["cultures"] = sorted(set(existing.get("cultures", [])) | set(it.get("cultures", [])))
            if it["mesh_sha"] not in existing["alt_mesh_shas"]:
                existing["alt_mesh_shas"].append(it["mesh_sha"])
    return list(by_key.values())


def _classify_slot_category(group_name: str) -> str:
    """Classify a weapon_kit submesh group into `primary`, `secondary`, `shield`, or `equipment`."""
    g = group_name.strip().lower()
    if g.startswith(("shield", "buckler")):
        return "shield"
    if g.startswith("primary"):
        return "primary"
    if g.startswith("secondary"):
        return "secondary"
    return "equipment"


def _expand_and_dedup_weapon_kits(
    cfg: FactoryConfig, items: list[dict[str, Any]], *, slot_filter: str = ""
) -> list[dict[str, Any]]:
    """Expand splittable meshes into individual weapon_kit items deduplicated by submesh SHA-256."""
    media_dir = str(cfg.media_objects_dir)
    slot_low = (slot_filter if isinstance(slot_filter, str) else "").strip().lower()
    by_key: dict[str, dict[str, Any]] = {}
    for it in items:
        ok, _body_sha, _wk_set_sha, wk_list, reason = _cached_mesh_split_shas(
            media_dir, it["mesh_sha"], it["rel_path"]
        )
        if not ok or not wk_list:
            if slot_low and slot_low != "bundle":
                continue
            key = f"raw:{it['mesh_sha']}"
            if key not in by_key:
                entry = dict(it)
                entry["part_sha256"] = None
                entry["group"] = (it.get("weapon_kit_groups") or [""])[0]
                entry["submesh_name"] = ""
                entry["slot_category"] = "bundle"
                entry["split_check"] = reason
                entry["alt_mesh_shas"] = [it["mesh_sha"]]
                by_key[key] = entry
            continue

        base_name = it["name"]
        for wk in wk_list:
            grp = str(wk["group"])
            sm_name = str(wk["name"])
            part_sha = str(wk["sha256"])
            slot_cat = _classify_slot_category(grp)
            if slot_low and slot_cat != slot_low:
                continue
            key = f"wk:{part_sha}"
            existing = by_key.get(key)
            if existing is None:
                entry = dict(it)
                entry["name"] = f"{base_name} · {grp}"
                entry["base_name"] = base_name
                entry["group"] = grp
                entry["submesh_name"] = sm_name
                entry["part_sha256"] = part_sha
                entry["slot_category"] = slot_cat
                entry["split_check"] = reason
                entry["weapon_kit_groups"] = [grp]
                entry["alt_mesh_shas"] = [it["mesh_sha"]]
                by_key[key] = entry
            else:
                existing["mods"] = sorted(set(existing.get("mods", [])) | set(it.get("mods", [])))[:6]
                existing["cultures"] = sorted(set(existing.get("cultures", [])) | set(it.get("cultures", [])))
                if it["mesh_sha"] not in existing["alt_mesh_shas"]:
                    existing["alt_mesh_shas"].append(it["mesh_sha"])
    return list(by_key.values())


def list_composer_parts(
    cfg: FactoryConfig,
    *,
    category: str = "body",
    q: str = "",
    mod_id: str = "",
    culture: str = "",
    rig_family: str = "",
    weapon_type: str = "",
    slot_category: str = "",
    skeleton: str = "",
    track: str = "",
    limit: int = 24,
    offset: int = 0,
) -> dict[str, Any]:
    """Query decomposable geometry atoms filtered by mod, culture, category, rig, skeleton, or weapon tags."""
    try:
        conn = connect(config=cfg)
    except Exception:
        return {"total": 0, "offset": offset, "limit": limit, "compatible_weapon_types": [], "items": []}

    asset_rig_by_sha: dict[str, str] = {}
    has_assets_rig = "rig_family" in {
        r[1] for r in conn.execute("PRAGMA table_info(assets)").fetchall()
    }
    if has_assets_rig:
        for a_sha, a_rf in conn.execute(
            "SELECT sha256, rig_family FROM assets WHERE kind='geometry' AND rig_family IS NOT NULL AND rig_family != ''"
        ).fetchall():
            asset_rig_by_sha[a_sha] = str(a_rf)

    has_atoms = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='atoms'"
    ).fetchone()
    rows = (
        conn.execute(
            "SELECT sha256, meta_json FROM atoms WHERE kind='geometry' AND meta_json IS NOT NULL"
        ).fetchall()
        if has_atoms
        else []
    )

    # Map mesh_sha -> set of source mod names & culture tags
    sha_mods: dict[str, set[str]] = {}
    for m_sha, m_name in conn.execute(
        "SELECT DISTINCT f.sha256, m.name FROM files f JOIN mods m ON f.mod_id = m.mod_id WHERE LOWER(f.rel_path) LIKE '%_lod0.mesh'"
    ).fetchall():
        sha_mods.setdefault(m_sha, set()).add(m_name)

    sha_cultures: dict[str, set[str]] = {}
    try:
        for a_sha, c_json in conn.execute(
            "SELECT ua.atom_sha256, u.doc_json ->> '$.culture_tags' FROM unit_atoms ua JOIN units u ON ua.unit_id = u.unit_id"
        ).fetchall():
            if c_json:
                for c in json.loads(c_json):
                    if c:
                        sha_cultures.setdefault(a_sha, set()).add(str(c).lower())
    except Exception:
        pass

    q_low = q.strip().lower()
    mod_low = mod_id.strip().lower()
    cul_low = culture.strip().lower()
    track_low = track.strip().lower()
    allowed_rigs = {r.strip() for r in str(rig_family or "").split(",") if r.strip()}
    compat_types = weapon_types_for_skeleton(skeleton) if skeleton.strip() else ()
    allowed_wt = resolve_effective_weapon_types(weapon_type=weapon_type, skeleton=skeleton)
    items: list[dict[str, Any]] = []
    for sha, mj in rows:
        m = json.loads(mj)
        rp = str(m.get("sample_rel_path") or "")
        rp_low = rp.lower()
        if "_lod0.mesh" not in rp_low:
            continue
        mods_for_sha = sorted(sha_mods.get(sha, set()))
        if mod_low and not any(mod_low in mn.lower() for mn in mods_for_sha):
            continue
        culs = set(sha_cultures.get(sha, set()))
        for ck, kws in _CULTURE_HINTS.items():
            if any(kw in rp_low for kw in kws):
                culs.add(ck)
        if cul_low and cul_low not in culs:
            continue
        rf = asset_rig_by_sha.get(sha) or m.get("rig_family") or "unparsed"
        if allowed_rigs and rf not in allowed_rigs:
            continue
        w_groups = m.get("weapon_kit_groups") or []
        if category == "mount":
            if rf != "non_humanoid_mount" and "/mounts/" not in rp_low:
                continue
        elif category == "weapon_kit":
            if not m.get("can_decompose") or not w_groups:
                continue
        elif category == "body":
            if not m.get("can_decompose"):
                continue
        hay = f"{rp_low} {' '.join(w_groups).lower()}"
        if not matches_weapon_types(hay, allowed_wt):
            continue
        if q_low and q_low not in hay:
            continue
        matched_wts = detect_weapon_types_in_text(hay)
        tags = [_WEAPON_TAG_LABELS[wt] for wt in _WEAPON_TAG_LABELS if wt in matched_wts]
        items.append({
            "mesh_sha": sha,
            "rel_path": rp,
            "name": rp.rsplit("/", 1)[-1].replace("_lod0.mesh", ""),
            "mods": mods_for_sha[:4],
            "cultures": sorted(culs),
            "rig_family": rf,
            "can_decompose": bool(m.get("can_decompose")),
            "max_bone": m.get("max_bone"),
            "soldier_triangles": m.get("soldier_triangles", 0),
            "body_groups": m.get("body_groups") or [],
            "weapon_kit_groups": w_groups,
            "matched_weapon_types": matched_wts,
            "tags": tags[:3],
        })
    if category == "body":
        items = _dedup_items_by_split_sha(cfg, items, mode="body")
    elif category == "weapon_kit":
        items = _expand_and_dedup_weapon_kits(cfg, items, slot_filter=slot_category)
    items.sort(key=lambda x: (-int(x["soldier_triangles"]), x["name"].lower()))
    return {
        "total": len(items),
        "offset": offset,
        "limit": limit,
        "track": track_low,
        "skeleton": skeleton.strip(),
        "rig_family": rig_family.strip(),
        "compatible_weapon_types": list(compat_types),
        "items": items[offset : offset + limit],
    }


def _detect_recommended_flip_y(geom: dict[str, Any], tex_bytes: bytes) -> bool:
    """Detect whether a mesh + texture pair needs vertical UV flip (`UNPACK_FLIP_Y_WEBGL`)."""
    try:
        groups = geom.get("groups") or {}
        target_list = groups.get("head") or groups.get("body") or next(iter(groups.values()), [])
        idxs = (target_list[0].get("indices") if target_list else None) or []
        uvs = geom.get("uvs") or []
        if not idxs or not uvs:
            return False
        im, _ = decode_texture_bytes(tex_bytes)
        w, h = im.size
        px = im.load()
        pts = idxs[:: max(1, len(idxs) // 50)][:50]
        score_noflip = 0
        score_flip = 0
        for i in pts:
            u = max(0.0, min(0.999, float(uvs[i * 2])))
            v = max(0.0, min(0.999, float(uvs[i * 2 + 1])))
            x = int(u * w)
            y0 = int(v * h)
            y1 = h - 1 - y0
            r0, g0, b0, _ = px[x, y0]
            r1, g1, b1, _ = px[x, y1]
            if r0 + g0 + b0 > 40:
                score_noflip += 1
            if r1 + g1 + b1 > 40:
                score_flip += 1
            if r0 > 90 and r0 >= g0 >= b0:
                score_noflip += 2
            if r1 > 90 and r1 >= g1 >= b1:
                score_flip += 2
        return score_flip > score_noflip + 8
    except Exception:
        return False


def detect_uv_layout(geom: dict[str, Any]) -> dict[str, float]:
    """Detect whether body submeshes use [0, 0.5] and attachment submeshes use [0.5, 1.0]."""
    uvs = geom.get("uvs") or []
    groups = geom.get("groups") or {}
    body_u_max: float | None = None
    att_u_min: float | None = None
    if uvs:
        for grp, items in groups.items():
            for it in items or []:
                idxs = it.get("indices") or []
                if not idxs:
                    continue
                role = classify_submesh_role(grp, it.get("name") or "", tri_count=it.get("tri_count", 0))
                slot = role.get("texture_slot")
                for idx in idxs:
                    u = float(uvs[idx * 2])
                    if slot == "attachment":
                        att_u_min = u if att_u_min is None else min(att_u_min, u)
                    else:
                        body_u_max = u if body_u_max is None else max(body_u_max, u)

    att_half = att_u_min is not None and att_u_min >= 0.49
    body_half = body_u_max is not None and body_u_max <= 0.51 and (att_u_min is None or att_half)
    return {
        "body_uv_u_scale": 2.0 if body_half else 1.0,
        "body_uv_u_offset": 0.0,
        "att_uv_u_scale": 2.0 if att_half else 1.0,
        "att_uv_u_offset": -1.0 if att_half else 0.0,
    }


def resolve_cas_asset_sha(
    conn: Any,
    rel_path: str,
    files_lower: dict[str, tuple[str, dict[str, Any]]] | None = None,
) -> tuple[str | None, str | None]:
    """Resolve a modeldb asset path to (sha256, canonical_rel_path) without blind guessing."""
    raw = str(rel_path or "").strip().replace("\\", "/").lstrip("/")
    if not raw:
        return None, None
    low = raw.lower()
    if low.startswith("mods/"):
        parts = low.split("/", 2)
        if len(parts) == 3:
            low = parts[2]
    data_low = low if low.startswith("data/") else f"data/{low}"

    if files_lower is not None:
        hit = files_lower.get(data_low)
        if hit:
            return hit[1]["sha256"], hit[0]

    if conn is not None:
        row = conn.execute(
            "SELECT f.sha256, f.rel_path FROM files f JOIN blobs b ON f.sha256=b.sha256 WHERE LOWER(f.rel_path)=? LIMIT 1",
            (data_low,),
        ).fetchone()
        if row:
            return row[0], row[1]
        fname = data_low.rsplit("/", 1)[-1]
        row = conn.execute(
            "SELECT f.sha256, f.rel_path FROM files f JOIN blobs b ON f.sha256=b.sha256 WHERE LOWER(f.rel_path) LIKE ? LIMIT 1",
            (f"%/{fname}",),
        ).fetchone()
        if row:
            return row[0], row[1]
    return None, None


def resolve_modeldb_skins(
    conn: Any,
    mdoc: dict[str, Any],
    files_lower: dict[str, tuple[str, dict[str, Any]]] | None = None,
) -> dict[str, Any]:
    """Resolve per-faction (diffuse, normal, att_diffuse, att_normal) SHA-256s from modeldb pairings."""
    faction_textures = mdoc.get("faction_textures") or []
    faction_attachments = mdoc.get("faction_attachments") or []

    att_by_fac: dict[str, dict[str, str]] = {}
    for fa in faction_attachments:
        fac_key = str(fa.get("faction") or "").strip().lower()
        if fac_key and fac_key not in att_by_fac:
            att_by_fac[fac_key] = fa

    faction_skins: list[dict[str, Any]] = []
    available_textures: list[dict[str, str]] = []
    seen_tex_sha: set[str] = set()

    if faction_textures:
        for ft in faction_textures:
            fac = str(ft.get("faction") or "").strip()
            diff_sha, diff_rel = resolve_cas_asset_sha(conn, ft.get("diffuse_path") or "", files_lower)
            norm_sha, _ = resolve_cas_asset_sha(conn, ft.get("normal_path") or "", files_lower)

            fa = att_by_fac.get(fac.lower())
            if fa is None and len(faction_attachments) == 1 and not fac:
                fa = faction_attachments[0]
            att_diff_sha, _ = resolve_cas_asset_sha(conn, (fa or {}).get("att_diffuse_path") or "", files_lower)
            att_norm_sha, _ = resolve_cas_asset_sha(conn, (fa or {}).get("att_normal_path") or "", files_lower)

            faction_skins.append({
                "faction": fac,
                "diffuse_sha256": diff_sha,
                "normal_sha256": norm_sha,
                "att_diffuse_sha256": att_diff_sha,
                "att_normal_sha256": att_norm_sha,
                "diffuse_rel_path": diff_rel,
            })
            if diff_sha and diff_sha not in seen_tex_sha:
                seen_tex_sha.add(diff_sha)
                available_textures.append({
                    "sha256": diff_sha,
                    "name": (diff_rel or ft.get("diffuse_path") or "").replace("\\", "/").rsplit("/", 1)[-1],
                    "faction": fac,
                    "slot": "body",
                })
    else:
        # Fallback for simplified/legacy modeldb records without faction_textures
        att_set = {str(a).replace("\\", "/").lstrip("/").lower() for a in (mdoc.get("att_textures") or [])}
        first_att_diff: str | None = None
        for tp in mdoc.get("textures") or []:
            tl_raw = str(tp).replace("\\", "/").lstrip("/").lower()
            tsha, trel = resolve_cas_asset_sha(conn, tl_raw, files_lower)
            if not tsha:
                continue
            is_att = (tl_raw in att_set) or ("/attachments/" in tl_raw) or ("/attachmentsets/" in tl_raw)
            if is_att:
                if first_att_diff is None:
                    first_att_diff = tsha
                continue
            if tsha not in seen_tex_sha:
                seen_tex_sha.add(tsha)
                available_textures.append({
                    "sha256": tsha,
                    "name": (trel or tl_raw).replace("\\", "/").rsplit("/", 1)[-1],
                    "slot": "body",
                })

        first_norm: str | None = None
        first_att_norm: str | None = None
        for np in mdoc.get("normals") or []:
            nl_raw = str(np).replace("\\", "/").lstrip("/").lower()
            nsha, _ = resolve_cas_asset_sha(conn, nl_raw, files_lower)
            if not nsha:
                continue
            if ("/attachments/" in nl_raw) or ("/attachmentsets/" in nl_raw):
                if first_att_norm is None:
                    first_att_norm = nsha
            elif first_norm is None:
                first_norm = nsha

        if available_textures or first_att_diff:
            faction_skins.append({
                "faction": "",
                "diffuse_sha256": available_textures[0]["sha256"] if available_textures else None,
                "normal_sha256": first_norm,
                "att_diffuse_sha256": first_att_diff,
                "att_normal_sha256": first_att_norm,
                "diffuse_rel_path": None,
            })

    first_skin = faction_skins[0] if faction_skins else {}
    return {
        "faction_skins": faction_skins,
        "available_textures": available_textures,
        "default_texture_sha256": first_skin.get("diffuse_sha256"),
        "default_normal_texture_sha256": first_skin.get("normal_sha256"),
        "attachment_texture_sha256": first_skin.get("att_diffuse_sha256"),
        "attachment_normal_sha256": first_skin.get("att_normal_sha256"),
    }


def _normalize_modeldb_rel_path(rp_norm: str) -> str:
    """Strip optional `mods/<mod>/` and `data/` prefixes for `modeldb` path matching."""
    rp_modeldb = rp_norm
    if rp_modeldb.startswith("mods/"):
        parts = rp_modeldb.split("/", 2)
        if len(parts) == 3:
            rp_modeldb = parts[2]
    if rp_modeldb.startswith("data/"):
        rp_modeldb = rp_modeldb[5:]
    return rp_modeldb


def _resolve_sha256_bundle_relations(
    conn: Any,
    sha256: str,
    rp_norm: str,
    is_mount_mesh: bool,
) -> dict[str, Any]:
    """Resolve diffuse/normal/attachment textures for a mesh SHA-256 via `asset_relations` and `modeldb`."""
    rp_modeldb = _normalize_modeldb_rel_path(rp_norm)
    mesh_file = rp_norm.rsplit("/", 1)[-1]
    tex_sha = att_tex_sha = att_norm_sha = norm_tex_sha = None
    faction_skins: list[dict[str, Any]] = []
    available_textures: list[dict[str, str]] = []
    seen_tex_sha: set[str] = set()

    def _add_avail(csha: str, cpath: str, rfaction: str | None) -> None:
        if csha not in seen_tex_sha:
            seen_tex_sha.add(csha)
            available_textures.append({
                "sha256": csha,
                "name": (cpath.replace("\\", "/").rsplit("/", 1)[-1] if cpath else csha[:12]),
                "faction": rfaction or "",
            })

    rel_rows = conn.execute(
        """
        SELECT r2.relation_type, r2.faction, r2.child_sha256, COALESCE(MIN(f.rel_path), '')
        FROM asset_relations r1
        JOIN asset_relations r2 ON r1.parent_sha256 = r2.parent_sha256
        LEFT JOIN files f ON f.sha256 = r2.child_sha256
        WHERE r1.child_sha256 = ?
          AND r1.relation_type IN ('uses_mount_mesh', 'uses_soldier_mesh', 'uses_armour_mesh')
          AND r2.relation_type IN (
              'uses_mount_diffuse', 'uses_mount_normal',
              'uses_diffuse', 'uses_normal',
              'uses_att_diffuse', 'uses_att_normal'
          )
        GROUP BY r2.relation_type, r2.faction, r2.child_sha256
        ORDER BY r2.faction, r2.child_sha256
        """,
        (sha256,),
    ).fetchall()
    for rtype, rfaction, csha, cpath in rel_rows:
        if is_mount_mesh and rtype == "uses_mount_diffuse":
            tex_sha = tex_sha or csha
            _add_avail(csha, cpath, rfaction)
        elif is_mount_mesh and rtype == "uses_mount_normal" and not norm_tex_sha:
            norm_tex_sha = csha
        elif not is_mount_mesh and rtype == "uses_diffuse":
            tex_sha = tex_sha or csha
            _add_avail(csha, cpath, rfaction)
        elif not is_mount_mesh and rtype == "uses_normal" and not norm_tex_sha:
            norm_tex_sha = csha
        elif not is_mount_mesh and rtype == "uses_att_diffuse" and not att_tex_sha:
            att_tex_sha = csha
        elif not is_mount_mesh and rtype == "uses_att_normal" and not att_norm_sha:
            att_norm_sha = csha

    if not available_textures:
        mdb_rows = conn.execute(
            "SELECT doc_json FROM config_records WHERE kind='modeldb' AND LOWER(doc_json) LIKE ?",
            (f"%{rp_modeldb}%",),
        ).fetchall()
        if not mdb_rows:
            mdb_rows = conn.execute(
                "SELECT doc_json FROM config_records WHERE kind='modeldb' AND LOWER(doc_json) LIKE ?",
                (f"%{mesh_file}%",),
            ).fetchall()
        for mdr in mdb_rows:
            resolved = resolve_modeldb_skins(conn, json.loads(mdr[0]) or {})
            if not faction_skins and resolved["faction_skins"]:
                faction_skins = resolved["faction_skins"]
                tex_sha = tex_sha or resolved["default_texture_sha256"]
                norm_tex_sha = norm_tex_sha or resolved["default_normal_texture_sha256"]
                att_tex_sha = att_tex_sha or resolved["attachment_texture_sha256"]
                att_norm_sha = att_norm_sha or resolved["attachment_normal_sha256"]
            for at in resolved["available_textures"]:
                if at["sha256"] not in seen_tex_sha:
                    seen_tex_sha.add(at["sha256"])
                    available_textures.append(at)

    return {
        "tex_sha": tex_sha,
        "att_tex_sha": att_tex_sha,
        "att_norm_sha": att_norm_sha,
        "norm_tex_sha": norm_tex_sha,
        "faction_skins": faction_skins,
        "available_textures": available_textures,
    }


def _resolve_mount_bundle_info(conn: Any, rp_norm: str, raw_stem: str, stem: str) -> dict[str, Any]:
    """Resolve mount metadata and rider offset from `config_records` or mount class defaults."""
    mount_candidates = {raw_stem, f"mount_{stem}", stem}
    for cand in list(mount_candidates):
        if "armored" in cand:
            mount_candidates.add(cand.replace("armored", "armoured"))
        if "armoured" in cand:
            mount_candidates.add(cand.replace("armoured", "armored"))
    placeholders = ",".join("?" for _ in mount_candidates)
    crow = conn.execute(
        f"""
        SELECT record_sha256, doc_json FROM config_records
        WHERE kind = 'mount' AND LOWER(json_extract(doc_json, '$.model')) IN ({placeholders})
        LIMIT 1
        """,
        tuple(mount_candidates),
    ).fetchone()
    matched = json.loads(crow[1]) if crow else None
    if matched and isinstance(matched.get("rider_offset"), list) and len(matched["rider_offset"]) == 3:
        mcls = str(matched.get("class") or "horse").lower()
        mskel = "fs_camel" if mcls == "camel" else ("fs_elephant" if mcls == "elephant" else "fs_heavy_horse")
        return {
            "mount_type": matched.get("type", raw_stem),
            "mount_class": mcls,
            "mount_skeleton": mskel,
            "rider_offset": [float(x) for x in matched["rider_offset"]],
            "record_sha256": crow[0],
            "source": "db:config_records",
        }
    if "camel" in rp_norm:
        return {"mount_type": raw_stem, "mount_class": "camel", "mount_skeleton": "fs_camel", "rider_offset": [0.0, 0.60, -0.23], "source": "class_default"}
    if "elephant" in rp_norm:
        return {"mount_type": raw_stem, "mount_class": "elephant", "mount_skeleton": "fs_elephant", "rider_offset": [0.0, 1.22, 0.40], "source": "class_default"}
    return {"mount_type": raw_stem, "mount_class": "horse", "mount_skeleton": "fs_heavy_horse", "rider_offset": [0.0, 0.38, 0.70], "source": "class_default"}


def get_mesh3d_bundle(cfg: FactoryConfig, sha256: str) -> dict[str, Any]:
    """Decode `.mesh` geometry/rig and resolve exact `modeldb` textures & `descr_mount` offsets."""
    raw = read_media_blob(cfg, sha256)
    geom = extract_mesh_geometry_bytes(raw)
    if not geom.get("valid"):
        raise ValueError("Could not parse .mesh geometry")
    rig = classify_mesh_rig_bytes(raw)
    uv_layout = detect_uv_layout(geom)

    tex_sha = att_tex_sha = att_norm_sha = norm_tex_sha = mount_tex_sha = mount_norm_sha = None
    faction_skins: list[dict[str, Any]] = []
    available_textures: list[dict[str, str]] = []
    mount_info = None
    warnings: list[str] = []
    try:
        conn = connect(config=cfg)
        rp_row = conn.execute("SELECT MIN(rel_path) FROM files WHERE sha256=?", (sha256,)).fetchone()
        if rp_row and rp_row[0]:
            rp_norm = rp_row[0].replace("\\", "/").lower()
            raw_stem = rp_norm.rsplit("/", 1)[-1].replace("_lod0.mesh", "")
            stem = raw_stem.replace("mount_", "")
            is_mount_mesh = rig.get("rig_family") == "non_humanoid_mount" or "/mounts/" in rp_norm

            rel = _resolve_sha256_bundle_relations(conn, sha256, rp_norm, is_mount_mesh)
            tex_sha = rel["tex_sha"]
            att_tex_sha = rel["att_tex_sha"]
            att_norm_sha = rel["att_norm_sha"]
            norm_tex_sha = rel["norm_tex_sha"]
            faction_skins = rel["faction_skins"]
            available_textures = rel["available_textures"]
            if not available_textures:
                warnings.append("no_sha256_texture_relations_found")

            if is_mount_mesh:
                mount_info = _resolve_mount_bundle_info(conn, rp_norm, raw_stem, stem)
                mount_tex_sha = tex_sha
                mount_norm_sha = norm_tex_sha
    except Exception as exc:
        logger.warning("get_mesh3d_bundle DB resolution failed for %s: %s", sha256, exc, exc_info=True)
        warnings.append(f"db_resolution_error: {exc}")

    recommended_flip_y = False
    if tex_sha:
        try:
            recommended_flip_y = _detect_recommended_flip_y(geom, read_media_blob(cfg, tex_sha))
        except Exception as exc:
            logger.warning("flip_y detection failed for %s: %s", tex_sha, exc)
            recommended_flip_y = False

    return {
        "mesh_sha": sha256,
        "rig": rig,
        "uv_layout": uv_layout,
        "default_texture_sha256": tex_sha,
        "default_att_texture_sha256": att_tex_sha,
        "attachment_texture_sha256": att_tex_sha,
        "attachment_normal_sha256": att_norm_sha,
        "default_normal_texture_sha256": norm_tex_sha,
        "mount_texture_sha256": mount_tex_sha,
        "mount_normal_sha256": mount_norm_sha,
        "faction_skins": faction_skins,
        "recommended_flip_y": recommended_flip_y,
        "available_textures": available_textures[:25],
        "mount_info": mount_info,
        "geometry": geom,
        "warnings": warnings,
    }


def _resolve_extra_att_texture_sha(conn: Any, mesh_sha: str) -> str:
    """Resolve attachment diffuse SHA-256 for an extra part mesh from asset_relations or modeldb."""
    if conn is None or len(mesh_sha) != 64:
        return ""
    row = conn.execute(
        "SELECT child_sha256 FROM asset_relations WHERE parent_sha256=? AND relation_type='modeldb_att_diffuse' LIMIT 1",
        (mesh_sha,),
    ).fetchone()
    if row and row[0]:
        return str(row[0])
    rp_row = conn.execute("SELECT MIN(rel_path) FROM files WHERE sha256=?", (mesh_sha,)).fetchone()
    if rp_row and rp_row[0]:
        rp_norm = rp_row[0].replace("\\", "/").lower()
        mesh_file = rp_norm.rsplit("/", 1)[-1]
        for mdr in conn.execute(
            "SELECT doc_json FROM config_records WHERE kind='modeldb' AND LOWER(doc_json) LIKE ?",
            (f"%{mesh_file}%",),
        ).fetchall():
            mdoc = json.loads(mdr[0]) or {}
            att_sha = resolve_modeldb_skins(conn, mdoc).get("attachment_texture_sha256")
            if att_sha:
                return str(att_sha)
    return ""


def _is_part_compatible_with_types(
    picked: dict[str, Any],
    wt_hint: str,
    allowed_types: tuple[str, ...] | None,
) -> bool:
    """Check if a picked submesh part is compatible with allowed skeleton weapon types."""
    if not allowed_types:
        return True
    wt_low = wt_hint.strip().lower()
    if wt_low:
        return wt_low in allowed_types
    sub = (picked.get("submeshes") or [{}])[0]
    hay = f"{sub.get('name', '')} {sub.get('group', '')}".lower()
    detected = detect_weapon_types_in_text(hay)
    if not detected:
        return True
    return any(wt in allowed_types for wt in detected)


def _assemble_track_mesh(
    cfg: FactoryConfig,
    base_parts: dict[str, Any],
    base_att_sha: str,
    extra_parts: list[dict[str, Any]],
    keep_base_weapons: bool,
    allowed_weapon_types: tuple[str, ...] | None = None,
    db_conn: Any = None,
) -> tuple[dict[str, Any], list[str], Any]:
    """Assemble body + track-compatible extra parts + texture atlas into a mesh bundle."""
    assemble_list: list[dict[str, Any]] = [base_parts["body"]]
    atlas_specs: list[dict[str, Any]] = []
    resolved_extras: list[tuple[dict[str, Any], str]] = []
    replaced_groups: set[str] = set()
    skipped_incompatible: list[str] = []

    for ep in extra_parts or []:
        em_sha = str(ep.get("mesh_sha") or "").strip()
        et_sha = str(ep.get("texture_sha") or "").strip()
        target_grp = str(ep.get("group") or "").lower()
        target_name = str(ep.get("submesh_name") or "").lower()
        wt_filter = str(ep.get("weapon_type") or "").lower()
        if len(em_sha) != 64:
            continue
        if len(et_sha) != 64:
            try:
                if db_conn is None:
                    db_conn = connect(config=cfg)
                et_sha = _resolve_extra_att_texture_sha(db_conn, em_sha)
            except Exception as exc:
                logger.warning("Failed to resolve extra_parts attachment texture for %s: %s", em_sha, exc)
                et_sha = ""
        ep_parts = extract_mesh_parts(read_media_blob(cfg, em_sha))
        candidates = (ep_parts.get("weapon_kits") or []) + (ep_parts.get("cosmetic_attachments") or [])
        picked = None
        if target_grp and target_name:
            picked = next(
                (
                    c
                    for c in candidates
                    if c["submeshes"][0]["group"].lower() == target_grp
                    and c["submeshes"][0]["name"].lower() == target_name
                ),
                None,
            )
        if picked is None and target_grp:
            picked = next((c for c in candidates if c["submeshes"][0]["group"].lower() == target_grp), None)
        if picked is None and wt_filter:
            picked = next(
                (
                    c
                    for c in candidates
                    if matches_weapon_types(
                        f"{c['submeshes'][0]['name']} {c['submeshes'][0]['group']}",
                        (wt_filter,),
                    )
                ),
                None,
            )
        if picked is None and candidates:
            picked = next(
                (c for c in candidates if c["submeshes"][0]["group"].lower().startswith(("primaryactive", "shieldactive", "secondaryactive"))),
                candidates[0],
            )
        if picked:
            if not _is_part_compatible_with_types(picked, wt_filter, allowed_weapon_types):
                skipped_incompatible.append(str(ep.get("name") or picked["submeshes"][0]["name"]))
                continue
            replaced_groups.add(picked["submeshes"][0]["group"].lower())
            resolved_extras.append((picked, et_sha))

    def _part_atlas_spec(part: dict[str, Any], tex_bytes: bytes) -> dict[str, Any]:
        vc = int(part.get("vcount") or 0)
        uv_raw = struct.unpack_from(f"<{vc * 2}f", part["uv"], 0) if vc and part.get("uv") else ()
        us = [uv_raw[i * 2] for i in range(vc)]
        if us and min(us) >= 0.49:
            return {"part": part, "texture_bytes": tex_bytes, "uv_u_scale": 2.0, "uv_u_offset": -1.0}
        return {"part": part, "texture_bytes": tex_bytes, "uv_u_scale": 1.0, "uv_u_offset": 0.0}

    if keep_base_weapons:
        for wk in base_parts.get("weapon_kits") or []:
            if wk["submeshes"][0]["group"].lower() in replaced_groups:
                continue
            if len(base_att_sha) == 64:
                atlas_specs.append(_part_atlas_spec(wk, read_media_blob(cfg, base_att_sha)))
            else:
                assemble_list.append(wk)

    for picked, et_sha in resolved_extras:
        if len(et_sha) == 64:
            atlas_specs.append(_part_atlas_spec(picked, read_media_blob(cfg, et_sha)))
        else:
            assemble_list.append(picked)

    att_png_b64 = None
    placements = []
    if atlas_specs:
        atlased = atlas_parts_and_remap_uvs(atlas_specs, atlas_size=1024, padding=4)
        assemble_list.extend(atlased["remapped_parts"])
        placements = atlased["placements"]
        im, _ = decode_texture_bytes(atlased["atlas_texture_bytes"])
        buf = io.BytesIO()
        im.convert("RGBA").save(buf, format="PNG")
        att_png_b64 = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")

    merged_bytes = build_m2tw_mesh_bytes(reassemble_mesh_parts(assemble_list))
    geom = extract_mesh_geometry_bytes(merged_bytes)
    rig = classify_mesh_rig_bytes(merged_bytes)
    group_roles = {
        grp: classify_submesh_role(grp, items[0]["name"], tri_count=items[0]["tri_count"])
        for grp, items in (geom.get("groups") or {}).items()
        if items
    }
    uv_layout = detect_uv_layout(geom)
    if att_png_b64 is not None:
        body_uvs = geom.get("uvs") or []
        body_u_max = None
        for grp, items in (geom.get("groups") or {}).items():
            for it in items or []:
                role = group_roles.get(grp) or {}
                if role.get("texture_slot") != "attachment":
                    for idx in it.get("indices") or []:
                        u = float(body_uvs[idx * 2])
                        body_u_max = u if body_u_max is None else max(body_u_max, u)
        uv_layout["body_uv_u_scale"] = 2.0 if (body_u_max is not None and body_u_max <= 0.51) else 1.0
        uv_layout["body_uv_u_offset"] = 0.0
        uv_layout["att_uv_u_scale"] = 1.0
        uv_layout["att_uv_u_offset"] = 0.0

    bundle = {
        "valid": True,
        "rig": rig,
        "group_roles": group_roles,
        "uv_layout": uv_layout,
        "geometry": geom,
        "att_atlas_png": att_png_b64,
        "placements": placements,
        "applied_extra_count": len(resolved_extras),
        "skipped_incompatible": skipped_incompatible,
    }
    return bundle, skipped_incompatible, db_conn


def preview_composed_3d(cfg: FactoryConfig, payload: dict[str, Any]) -> dict[str, Any]:
    """Assemble body + extra weapon/cosmetic parts + texture atlas into a 3D preview payload.

    Supports both legacy single-track payloads and dual-track (`infantry_track` / `cavalry_track`) payloads.
    """
    body_sha = str(payload.get("body_mesh_sha") or "").strip()
    if len(body_sha) != 64:
        raise ValueError("Invalid body_mesh_sha")

    body_raw = read_media_blob(cfg, body_sha)
    base_parts = extract_mesh_parts(body_raw)
    base_att_sha = str(payload.get("base_att_texture_sha") or "").strip()
    db_conn = None

    has_dual = "infantry_track" in payload or "cavalry_track" in payload
    if not has_dual:
        bundle, _, _ = _assemble_track_mesh(
            cfg,
            base_parts,
            base_att_sha,
            payload.get("extra_parts") or [],
            bool(payload.get("keep_base_weapons", True)),
            allowed_weapon_types=None,
            db_conn=db_conn,
        )
        mount_geom = None
        mount_sha = str(payload.get("mount_mesh_sha") or "").strip()
        if len(mount_sha) == 64:
            mount_geom = extract_mesh_geometry_bytes(read_media_blob(cfg, mount_sha))
        bundle["mount_geometry"] = mount_geom
        return bundle

    inf_cfg = payload.get("infantry_track") or {}
    cav_cfg = payload.get("cavalry_track") or {}
    inf_enabled = bool(inf_cfg.get("enabled", False))
    cav_enabled = bool(cav_cfg.get("enabled", False))
    inf_skel = str(inf_cfg.get("skeleton") or "").strip()
    cav_skel = str(cav_cfg.get("skeleton") or "").strip()
    inf_compat = weapon_types_for_skeleton(inf_skel) if inf_skel else ()
    cav_compat = weapon_types_for_skeleton(cav_skel) if cav_skel else ()

    inf_bundle = None
    cav_bundle = None
    if inf_enabled:
        inf_bundle, _, db_conn = _assemble_track_mesh(
            cfg,
            base_parts,
            base_att_sha,
            inf_cfg.get("extra_parts") or [],
            bool(inf_cfg.get("keep_base_weapons", payload.get("keep_base_weapons", True))),
            allowed_weapon_types=inf_compat or None,
            db_conn=db_conn,
        )
    if cav_enabled:
        cav_bundle, _, db_conn = _assemble_track_mesh(
            cfg,
            base_parts,
            base_att_sha,
            cav_cfg.get("extra_parts") or [],
            bool(cav_cfg.get("keep_base_weapons", payload.get("keep_base_weapons", True))),
            allowed_weapon_types=cav_compat or None,
            db_conn=db_conn,
        )

    mount_geom = None
    cav_mount_sha = str(cav_cfg.get("mount_mesh_sha") or payload.get("mount_mesh_sha") or "").strip() if cav_enabled else ""
    if cav_enabled and len(cav_mount_sha) == 64:
        mount_geom = extract_mesh_geometry_bytes(read_media_blob(cfg, cav_mount_sha))

    if inf_bundle is not None:
        primary = dict(inf_bundle)
    elif cav_bundle is not None:
        primary = dict(cav_bundle)
    else:
        primary, _, _ = _assemble_track_mesh(
            cfg,
            base_parts,
            base_att_sha,
            [],
            False,
            allowed_weapon_types=None,
            db_conn=db_conn,
        )

    primary["mount_geometry"] = mount_geom
    primary["infantry_preview"] = inf_bundle
    primary["cavalry_preview"] = cav_bundle
    primary["tracks"] = {
        "infantry": {
            "enabled": inf_enabled,
            "skeleton": inf_skel,
            "compatible_weapon_types": list(inf_compat),
            "applied_extra_count": inf_bundle["applied_extra_count"] if inf_bundle else 0,
            "skipped_incompatible": inf_bundle["skipped_incompatible"] if inf_bundle else [],
        },
        "cavalry": {
            "enabled": cav_enabled,
            "skeleton": cav_skel,
            "compatible_weapon_types": list(cav_compat),
            "mount_mesh_sha": cav_mount_sha,
            "applied_extra_count": cav_bundle["applied_extra_count"] if cav_bundle else 0,
            "skipped_incompatible": cav_bundle["skipped_incompatible"] if cav_bundle else [],
        },
    }
    return primary


def list_anim_slots(cfg: FactoryConfig, skeleton: str) -> dict[str, Any]:
    """Return ordered animation slots for a skeleton from `config_records` (or CAS fallback)."""
    conn = connect(config=cfg)
    slots: dict[str, str] = {}
    try:
        srec = conn.execute(
            "SELECT doc_json FROM config_records WHERE kind='skeleton' AND record_key=? LIMIT 1",
            (skeleton.lower(),),
        ).fetchone()
        if srec:
            slots = (json.loads(srec[0]) or {}).get("slots") or {}
    except Exception:
        slots = {}

    if not slots:
        for srow in conn.execute(
            "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256=b.sha256 WHERE LOWER(f.rel_path) LIKE '%descr_skeleton.txt' LIMIT 5"
        ).fetchall():
            rt = cfg.data_objects_dir if srow[1] == "data" else cfg.media_objects_dir
            p = object_path(rt, srow[0])
            if not p.is_file():
                continue
            smap = parse_descr_skeleton_text(p.read_bytes().decode("utf-8", errors="replace"))
            sk_entry = smap.get(skeleton.lower())
            if sk_entry and sk_entry.get("slots"):
                slots = sk_entry["slots"]
                break

    priority = ("stand_a_idle", "ready", "walk", "run", "charge_attack", "charge")
    ordered = [{"slot": k, "cas": slots[k]} for k in priority if k in slots]
    ordered.extend({"slot": k, "cas": slots[k]} for k in sorted(slots) if k not in priority and k != "default")
    return {"skeleton": skeleton, "total": len(ordered), "slots": ordered}


def load_skeleton_anim(cfg: FactoryConfig, skeleton: str, slot: str) -> dict[str, Any]:
    """Load skeleton hierarchy and decoded animation keyframes with horse slot inheritance."""
    conn = connect(config=cfg)
    row = conn.execute(
        "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256=b.sha256 WHERE LOWER(f.rel_path) = ? LIMIT 1",
        (f"data/animations/_skeletons/{skeleton.lower()}.cas",),
    ).fetchone()
    skel_bytes = object_path(cfg.media_objects_dir, row[0]).read_bytes() if row else None
    if skel_bytes is None and cfg.game_root:
        skel_bytes = read_skeleton_dat_entry(cfg.game_root / "data/animations", skeleton)
    if not skel_bytes:
        raise FileNotFoundError(f"Skeleton '{skeleton}' not found in DB or skeletons.dat")

    hier = parse_skeleton_hierarchy_bytes(skel_bytes)
    if not hier.get("valid"):
        raise ValueError(f"Could not parse skeleton hierarchy: {skeleton}")

    slot_low = slot.lower()
    cand_slots = [slot_low]
    if slot_low in {"ready": "stand_a_idle", "charge_attack": "charge"}:
        cand_slots.append({"ready": "stand_a_idle", "charge_attack": "charge"}[slot_low])
    if slot_low.startswith("attack"):
        cand_slots.append("stand_a_idle")
    if "stand_a_idle" not in cand_slots:
        cand_slots.append("stand_a_idle")

    skel_chain = [skeleton.lower()]
    if skeleton.lower() in ("fs_heavy_horse", "fs_fast_horse"):
        skel_chain.append("fs_horse")

    found_cas = None
    try:
        for sk_name in skel_chain:
            srec = conn.execute(
                "SELECT doc_json FROM config_records WHERE kind='skeleton' AND record_key=? LIMIT 1",
                (sk_name,),
            ).fetchone()
            if not srec:
                continue
            sk_entry = json.loads(srec[0]) or {}
            for cs in cand_slots:
                exact = (sk_entry.get("slots") or {}).get(cs)
                if exact:
                    found_cas = exact
                    break
                match = next((c for c in sk_entry.get("cas_paths", []) if cs in c.lower()), None)
                if match:
                    found_cas = match
                    break
            if found_cas:
                break
    except Exception:
        found_cas = None

    cas_rel = found_cas or f"data/animations/{skeleton}/{skeleton}_{slot}.cas"
    anim_data = None
    anim_row = conn.execute(
        "SELECT f.sha256 FROM files f WHERE LOWER(f.rel_path) = ? LIMIT 1",
        (cas_rel.lower(),),
    ).fetchone()
    if anim_row:
        anim_path = object_path(cfg.media_objects_dir, anim_row[0])
        if anim_path.is_file():
            anim_data = parse_pack_anim_bytes(anim_path.read_bytes())
    if anim_data is None and cfg.game_root:
        anim_bytes = read_pack_anim_entry(cfg.game_root / "data/animations", cas_rel)
        if not anim_bytes and cas_rel.lower().startswith("mods/"):
            dlc = cas_rel.split("/")[1]
            anim_bytes = read_pack_anim_entry(cfg.game_root / f"mods/{dlc}/data/animations", cas_rel)
        if anim_bytes:
            anim_data = parse_pack_anim_bytes(anim_bytes)

    return {
        "skeleton": skeleton,
        "slot": slot,
        "cas_rel": cas_rel,
        "bones": hier["bones"],
        "anim": anim_data if (anim_data and anim_data.get("valid")) else None,
    }


@functools.lru_cache(maxsize=512)
def render_tga_to_png(tga_path_str: str) -> bytes | None:
    """Convert a `.tga` file on disk to cached PNG bytes."""
    try:
        from PIL import Image

        with Image.open(tga_path_str) as im:
            buf = io.BytesIO()
            im.convert("RGBA").save(buf, format="PNG")
            return buf.getvalue()
    except Exception:
        return None


@functools.lru_cache(maxsize=128)
def render_texture_preview_png(
    tex_path_str: str,
    tier: str,
    tint_hex: str,
    strength_pct: int,
    *,
    max_px: int = 512,
    keep_alpha: bool = False,
) -> bytes | None:
    """Decode a `.texture`/`.gz` CAS blob, apply optional reskin preview, and encode as PNG."""
    try:
        from PIL import Image

        with open(tex_path_str, "rb") as fp:
            raw = fp.read()
        if tex_path_str.endswith(".gz"):
            raw = gzip.decompress(raw)
        im, _ = decode_texture_bytes(raw)
        im.thumbnail((max_px, max_px), Image.Resampling.LANCZOS)
        if tier in {"ug0", "ug1", "ug2"}:
            im = apply_reskin_style(im, tier=tier, tint_hex=tint_hex or None, tint_strength=strength_pct / 100.0)
        buf = io.BytesIO()
        (im.convert("RGBA") if keep_alpha else im.convert("RGB")).save(buf, format="PNG")
        return buf.getvalue()
    except Exception as exc:
        logger.warning("Failed to render texture preview PNG for %s: %s", tex_path_str, exc)
        return None


def render_composer_envmap_png(cfg: FactoryConfig) -> bytes:
    """Load `envmap_generic.texture` from CAS and return PNG bytes."""
    conn = connect(config=cfg)
    row = conn.execute(
        "SELECT f.sha256 FROM files f JOIN blobs b ON f.sha256=b.sha256 WHERE LOWER(f.rel_path) = ? LIMIT 1",
        ("data/unit_sprites/spritegenerationdata/envmap_generic.texture",),
    ).fetchone()
    if not row:
        row = conn.execute(
            "SELECT f.sha256 FROM files f JOIN blobs b ON f.sha256=b.sha256 WHERE LOWER(f.rel_path) LIKE ? LIMIT 1",
            ("%/envmap_generic.texture",),
        ).fetchone()
    if not row:
        raise FileNotFoundError("envmap_generic.texture not found in CAS")
    raw = read_media_blob(cfg, row[0])
    im, _ = decode_texture_bytes(raw)
    buf = io.BytesIO()
    im.convert("RGBA").save(buf, format="PNG")
    return buf.getvalue()


def list_composer_skeletons(
    cfg: FactoryConfig,
    *,
    track: str = "",
    category: str = "",
) -> dict[str, Any]:
    """Return sorted skeleton metadata from `config_records WHERE kind='skeleton'` with track/category classification."""
    conn = connect(config=cfg)
    rows = conn.execute("SELECT record_key, doc_json FROM config_records WHERE kind='skeleton'").fetchall()
    track_low = str(track or "").strip().lower()
    cat_low = str(category or "").strip().lower()
    items: list[dict[str, Any]] = []
    track_counts: dict[str, int] = {"infantry": 0, "cavalry": 0, "mount": 0, "other": 0}
    categories_by_track: dict[str, set[str]] = {"infantry": set(), "cavalry": set(), "mount": set(), "other": set()}

    for rkey, djson in rows:
        doc = json.loads(djson) or {}
        name = str(doc.get("name") or rkey or "").strip()
        slots = doc.get("slots") or {}
        cas_paths = doc.get("cas_paths") or []
        info = classify_skeleton(name)
        tr = info["track"]
        cat = info["category"]
        track_counts[tr] = track_counts.get(tr, 0) + 1
        categories_by_track.setdefault(tr, set()).add(cat)
        if track_low and tr != track_low:
            continue
        if cat_low and cat != cat_low:
            continue
        items.append({
            "name": name,
            "track": tr,
            "category": cat,
            "compatible_weapon_types": info["compatible_weapon_types"],
            "slot_count": len(slots),
            "cas_count": len(cas_paths),
        })

    def _skel_sort_key(item: dict[str, Any]) -> tuple[int, str]:
        low = item["name"].lower()
        if low.startswith("mtw2_") and not low.endswith("_primary"):
            tier = 0
        elif low.startswith("fs_"):
            tier = 1
        else:
            tier = 2
        return (tier, low)

    items.sort(key=_skel_sort_key)
    return {
        "skeletons": items,
        "tracks": track_counts,
        "categories": {k: sorted(v) for k, v in categories_by_track.items()},
    }


def _resolve_unit_mount_bundle(
    conn: Any,
    unit_entry: dict[str, Any],
    mdb_models: dict[str, dict[str, Any]],
    files_lower: dict[str, tuple[str, dict[str, Any]]],
    faction_skins: list[dict[str, Any]],
) -> tuple[str | None, str | None, str | None, str | None]:
    mnt_key = str(unit_entry.get("mount") or "").strip().lower()
    if not mnt_key:
        return None, None, None, None
    mrec = conn.execute(
        "SELECT doc_json FROM config_records WHERE kind='mount' AND record_key=? LIMIT 1",
        (mnt_key,),
    ).fetchone()
    if not mrec:
        return None, None, None, None
    m_model = str((json.loads(mrec[0]) or {}).get("model") or "").strip().lower()
    mentry = mdb_models.get(m_model)
    if not mentry or not mentry.get("meshes"):
        return None, None, None, None

    mount_mesh_sha = None
    mount_name = None
    mlod0 = next((m for m in mentry["meshes"] if "lod0" in m.lower()), mentry["meshes"][0])
    mlow2 = mlod0.lower() if mlod0.lower().startswith("data/") else f"data/{mlod0.lower()}"
    mhit2 = files_lower.get(mlow2)
    if mhit2:
        mount_mesh_sha = mhit2[1]["sha256"]
        mount_name = m_model

    m_skins = resolve_modeldb_skins(conn, mentry, files_lower)["faction_skins"]
    default_fac = str((faction_skins[0].get("faction") if faction_skins else "") or "").lower()
    picked_ms = (
        next((ms for ms in m_skins if (ms.get("faction") or "").lower() == default_fac), None)
        if default_fac
        else None
    )
    if picked_ms is None and m_skins:
        picked_ms = m_skins[0]
    mount_tex_sha = picked_ms.get("diffuse_sha256") if picked_ms else None
    mount_norm_sha = picked_ms.get("normal_sha256") if picked_ms else None
    return mount_mesh_sha, mount_name, mount_tex_sha, mount_norm_sha


def _collect_unit_texture_list(faction_skins: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Collect deduplicated body and attachment texture entries from resolved faction skins."""
    tex_list: list[dict[str, str]] = []
    seen_tex_sha: set[str] = set()
    for fs in faction_skins:
        diff_sha = fs.get("diffuse_sha256")
        if diff_sha and diff_sha not in seen_tex_sha:
            seen_tex_sha.add(diff_sha)
            tex_list.append({
                "rel_path": fs.get("diffuse_rel_path") or "",
                "sha256": diff_sha,
                "slot": "body",
                "faction": fs.get("faction") or "",
            })
        att_sha = fs.get("att_diffuse_sha256")
        if att_sha and att_sha not in seen_tex_sha:
            seen_tex_sha.add(att_sha)
            tex_list.append({
                "rel_path": "",
                "sha256": att_sha,
                "slot": "attachment",
                "faction": fs.get("faction") or "",
            })
    return tex_list


def _build_unit_lod0_bundle(
    cfg: FactoryConfig,
    unit_id: str,
    mk: str,
    model_keys: list[str],
    entry: dict[str, Any],
    mhit: tuple[str, dict[str, Any]],
    m_bytes: bytes,
    geom: dict[str, Any],
    unit_entry: dict[str, Any],
    mdb_models: dict[str, dict[str, Any]],
    files_lower: dict[str, tuple[str, dict[str, Any]]],
) -> dict[str, Any]:
    """Assemble the complete 3D response dictionary for a matched unit LOD0 mesh."""
    rig = classify_mesh_rig_bytes(m_bytes, rel_path=mhit[0])
    group_roles = {
        grp: classify_submesh_role(grp, items[0]["name"], tri_count=items[0]["tri_count"])
        for grp, items in (geom.get("groups") or {}).items()
        if items
    }
    uv_layout = detect_uv_layout(geom)
    conn = connect(config=cfg)
    warnings: list[str] = []

    resolved = resolve_modeldb_skins(conn, entry, files_lower)
    faction_skins = resolved["faction_skins"]
    def_tex_sha = resolved["default_texture_sha256"]
    norm_tex_sha = resolved["default_normal_texture_sha256"]
    att_sha = resolved["attachment_texture_sha256"]
    att_norm_sha = resolved["attachment_normal_sha256"]
    tex_list = _collect_unit_texture_list(faction_skins)

    mount_mesh_sha = mount_name = mount_tex_sha = mount_norm_sha = None
    recommended_flip_y = False
    try:
        if def_tex_sha:
            recommended_flip_y = _detect_recommended_flip_y(geom, read_media_blob(cfg, def_tex_sha))
        mount_mesh_sha, mount_name, mount_tex_sha, mount_norm_sha = _resolve_unit_mount_bundle(
            conn, unit_entry, mdb_models, files_lower, faction_skins
        )
    except Exception as exc:
        logger.warning("get_unit_mesh3d_bundle auxiliary resolution failed for %s: %s", unit_id, exc, exc_info=True)
        warnings.append(f"auxiliary_resolution_error: {exc}")

    return {
        "unit_id": unit_id,
        "model_key": mk,
        "available_models": model_keys,
        "mesh_rel_path": mhit[0],
        "uv_layout": uv_layout,
        "default_texture_sha256": def_tex_sha,
        "att_texture_sha256": att_sha,
        "attachment_texture_sha256": att_sha,
        "attachment_normal_sha256": att_norm_sha,
        "default_normal_texture_sha256": norm_tex_sha,
        "faction_skins": faction_skins,
        "recommended_flip_y": recommended_flip_y,
        "mount_mesh_sha": mount_mesh_sha,
        "mount_name": mount_name,
        "mount_texture_sha256": mount_tex_sha,
        "mount_normal_sha256": mount_norm_sha,
        "default_skeleton": (entry.get("skeletons") or [None])[0],
        "textures": tex_list,
        "rig": rig,
        "group_roles": group_roles,
        "geometry": geom,
        "warnings": warnings,
    }


def get_unit_mesh3d_bundle(cfg: FactoryConfig, unit_id: str, model_key: str = "") -> dict[str, Any]:
    """Assemble full 3D mesh, texture-pair, UV-layout, skeleton, and mount bundle for a catalog unit."""
    from m2tw_indexer.reconstruct import load_mod_index

    cat_path = cfg.catalog_dir / "units_catalog.json"
    cat = json.loads(cat_path.read_text(encoding="utf-8")).get("units", {}) if cat_path.is_file() else {}
    u = cat.get(unit_id)
    if not u:
        raise KeyError(f"Unit '{unit_id}' not found")

    idx = load_mod_index(u["source_mod"], cfg)
    files_lower = {k.lower(): (k, v) for k, v in idx.get("files", {}).items()}
    mdb_hit = files_lower.get("data/unit_models/battle_models.modeldb")
    if not mdb_hit:
        raise FileNotFoundError("battle_models.modeldb not found in source mod")
    mdb_p = object_path(cfg.data_objects_dir, mdb_hit[1]["sha256"])
    mdb_models = parse_modeldb_text(mdb_p.read_text(encoding="latin-1", errors="ignore")) if mdb_p.is_file() else {}

    model_keys = u.get("armour_models") or ([u["soldier_model"]] if u.get("soldier_model") else [])
    chosen_keys = [model_key] if model_key else model_keys

    for mk in chosen_keys:
        entry = mdb_models.get(mk.lower())
        if not entry:
            continue
        meshes = entry.get("meshes", [])
        lod0s = [m for m in meshes if "lod0" in m.lower()] or meshes[:1]
        for mrel in lod0s:
            mlow = mrel.lower() if mrel.lower().startswith("data/") else f"data/{mrel.lower()}"
            mhit = files_lower.get(mlow)
            if not mhit:
                continue
            mp = object_path(cfg.media_objects_dir, mhit[1]["sha256"])
            if not mp.is_file():
                continue
            m_bytes = mp.read_bytes()
            geom = extract_mesh_geometry_bytes(m_bytes)
            if not geom.get("valid"):
                continue
            return _build_unit_lod0_bundle(
                cfg, unit_id, mk, model_keys, entry, mhit, m_bytes, geom, u, mdb_models, files_lower
            )
    raise FileNotFoundError("No parseable LOD0 .mesh found in CAS for this unit (may inherit vanilla .pack)")
