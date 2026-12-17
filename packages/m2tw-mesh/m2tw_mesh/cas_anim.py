"""Pure-Python parser for M2TW `.cas` animation/skeleton files and `descr_skeleton.txt`.

Extracts ordered bone tables (`bone_*`) from `.cas` binary payloads and checks
bone-index compatibility against `.mesh` rig classifications (`classify_mesh_rig_bytes`).
"""

from __future__ import annotations

import hashlib
import json
import re
import struct
from typing import Any

from .cas_idx import read_pack_anim_entry, read_skeleton_dat_entry

_BONE_RE = re.compile(rb"bone_[A-Za-z0-9_]+")
_SKEL_TYPE_RE = re.compile(r"^type\s+(\S+)", re.I)
_SKEL_PARENT_RE = re.compile(r"^parent\s+(\S+)", re.I)
_CAS_PATH_RE = re.compile(r"([^\s,;]+\.cas)\b", re.I)
_EVT_PATH_RE = re.compile(r"-evt:([^\s,;]+\.evt)\b", re.I)
_ATTACK_SUCCESS_RE = re.compile(r"^anim\s+(\S*(?:attack|slash|stab|bash)\S*_success)\b", re.I)


def parse_cas_skeleton_bytes(raw: bytes, *, rel_path: str = "") -> dict[str, Any]:
    """Extract version, ordered bone names, and skeleton family from a `.cas` file."""
    if len(raw) < 16:
        return {
            "valid": False,
            "version": None,
            "bone_count": 0,
            "bones": [],
            "head_bone_indices": [],
            "weapon_bone_indices": [],
            "skeleton_family": "unparsed",
        }

    version = round(struct.unpack_from("<f", raw, 0)[0], 2)
    bones: list[str] = []
    seen: set[str] = set()
    for m in _BONE_RE.finditer(raw):
        name = m.group(0).decode("ascii", errors="ignore")
        if name not in seen:
            seen.add(name)
            bones.append(name)

    head_indices = [i for i, b in enumerate(bones) if "head" in b.lower()]
    weapon_indices = [
        i
        for i, b in enumerate(bones)
        if any(tok in b.lower() for tok in ("weapon", "rhand", "lhand", "righthand", "lefthand", "primary", "shield"))
    ]

    low_bones = {b.lower() for b in bones}
    rel_low = rel_path.replace("\\", "/").lower()
    if "bone_h_saddle" in low_bones or "horse" in rel_low or "mount" in rel_low or "camel" in rel_low or "elephant" in rel_low:
        family = "mount"
    elif "bone_pelvis" in low_bones and "bone_head" in low_bones:
        family = "humanoid"
    elif "bone_root" in low_bones or "engine/" in rel_low:
        family = "siege_or_prop"
    elif len(bones) <= 4 and (
        "primary" in rel_low
        or "shield" in rel_low
        or "weapon" in rel_low
        or any("weapon" in b or "shield" in b for b in low_bones)
    ):
        family = "weapon_attachment"
    elif bones:
        family = "other"
    else:
        family = "unparsed"

    return {
        "valid": len(bones) > 0,
        "version": version,
        "bone_count": len(bones),
        "bones": bones,
        "head_bone_indices": head_indices,
        "weapon_bone_indices": weapon_indices,
        "skeleton_family": family,
    }


def parse_descr_skeleton_text(text: str, *, resolve_parents: bool = True) -> dict[str, dict[str, Any]]:
    """Parse `descr_skeleton.txt` into `{skel_name_lower: {name, parent, default_cas, cas_paths, slots, raw_slot_count}}`."""
    out: dict[str, dict[str, Any]] = {}
    cur: dict[str, Any] | None = None

    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith(";"):
            continue
        m_type = _SKEL_TYPE_RE.match(s)
        if m_type:
            raw_name = m_type.group(1)
            cur = {"name": raw_name, "parent": None, "default_cas": None, "cas_paths": [], "slots": {}}
            out[raw_name.lower()] = cur
            continue
        if cur is not None:
            m_par = _SKEL_PARENT_RE.match(s)
            if m_par:
                cur["parent"] = m_par.group(1).lower()
                continue
        if cur is not None and s.lower().startswith("anim"):
            m_cas = _CAS_PATH_RE.search(s)
            if m_cas:
                rel = m_cas.group(1).replace("\\", "/").lstrip("/")
                if not rel.lower().startswith(("data/", "mods/")):
                    rel = f"data/animations/{rel}" if "/" not in rel else f"data/{rel}"
                cur["cas_paths"].append(rel)
                parts = s.split()
                if len(parts) >= 2:
                    slot_name = parts[1].lower()
                    cur["slots"].setdefault(slot_name, rel)
                    if slot_name == "default" and cur["default_cas"] is None:
                        cur["default_cas"] = rel

    for entry in out.values():
        entry["raw_slot_count"] = len(entry["slots"])

    if resolve_parents:
        merged_cache: dict[str, dict[str, str]] = {}

        def _merge_slots(key: str, visiting: set[str]) -> dict[str, str]:
            if key in merged_cache:
                return merged_cache[key]
            if key in visiting or key not in out:
                return {}
            visiting.add(key)
            par = out[key].get("parent")
            base = dict(_merge_slots(par, visiting)) if par else {}
            base.update(out[key]["slots"])
            merged_cache[key] = base
            return base

        for k, entry in out.items():
            merged = _merge_slots(k, set())
            entry["slots"] = merged
            if entry["default_cas"] is None and "default" in merged:
                entry["default_cas"] = merged["default"]
            if merged:
                existing = set(entry["cas_paths"])
                for rel in merged.values():
                    if rel not in existing:
                        entry["cas_paths"].append(rel)
                        existing.add(rel)

    return out


def check_mesh_skeleton_compatibility(
    mesh_rig: dict[str, Any], skel_info: dict[str, Any]
) -> tuple[bool, str | None]:
    """Cross-check a `.mesh` rig classification against a `.cas` skeleton's bone table."""
    rf = mesh_rig.get("rig_family", "unparsed")
    if rf in ("anomalous_rig", "unparsed"):
        return False, mesh_rig.get("rig_warning") or f"mesh_rig={rf}"

    bone_count = int(skel_info.get("bone_count") or 0)
    if bone_count <= 0:
        return False, "skeleton_unparsed_or_empty"

    max_bone = mesh_rig.get("max_bone")
    sf = skel_info.get("skeleton_family", "unparsed")
    skel_heads = set(skel_info.get("head_bone_indices") or [])
    mesh_heads = set(mesh_rig.get("head_bones") or [])

    if rf in ("humanoid_std", "humanoid_ext"):
        if sf != "humanoid":
            return False, f"mesh={rf} incompatible with skeleton_family={sf}"
        if bone_count < 20:
            return False, f"humanoid skeleton bone_count={bone_count} < 20"
        if skel_heads and 6 not in skel_heads:
            return False, f"skeleton missing bone 6 for head (skel_heads={sorted(skel_heads)})"
        return True, None

    if max_bone is not None and max_bone >= bone_count:
        return False, f"mesh max_bone={max_bone} >= skeleton bone_count={bone_count}"

    if rf == "humanoid_head_shifted":
        if sf != "humanoid":
            return False, f"mesh={rf} incompatible with skeleton_family={sf}"
        if mesh_heads and skel_heads and not (mesh_heads & skel_heads):
            return False, f"head bone mismatch: mesh={sorted(mesh_heads)} vs skel={sorted(skel_heads)}"
        return True, None

    if rf == "non_humanoid_mount":
        if sf != "mount":
            return False, f"mount mesh incompatible with skeleton_family={sf}"
        if mesh_heads and skel_heads and not (mesh_heads & skel_heads):
            return False, f"mount head bone mismatch: mesh={sorted(mesh_heads)} vs skel={sorted(skel_heads)}"
        return True, None

    return False, f"unsupported_rig_family={rf}"


def validate_skeleton_hit_events(
    text: str,
    *,
    evt_reader: Any = None,
) -> list[dict[str, str]]:
    """Check `descr_skeleton.txt` `*_success` attack animations for missing `-evt:`, `-id:`, or empty `.evt`."""
    issues: list[dict[str, str]] = []
    cur_skel = ""
    for line_no, raw_line in enumerate(text.splitlines(), 1):
        s = raw_line.strip()
        if not s or s.startswith(";"):
            continue
        m_type = _SKEL_TYPE_RE.match(s)
        if m_type:
            cur_skel = m_type.group(1)
            continue
        m_atk = _ATTACK_SUCCESS_RE.match(s)
        if not m_atk:
            continue
        slot = m_atk.group(1)
        low = s.lower()
        has_evt = _EVT_PATH_RE.search(s)
        has_if = "-if:" in low
        has_id = "-id:" in low

        missing: list[str] = []
        if not has_evt:
            missing.append("-evt")
        if not has_id:
            missing.append("-id")
        if not has_evt and not has_if:
            missing.append("-if")
        if missing:
            issues.append({
                "skeleton": cur_skel,
                "slot": slot,
                "line": str(line_no),
                "rule": "skeleton.missing_hit_metadata",
                "message": f"L{line_no} {cur_skel}:{slot} missing {', '.join(missing)}",
            })
            continue

        if has_evt and evt_reader is not None:
            evt_rel = has_evt.group(1).replace("\\", "/").lstrip("/")
            if not evt_rel.lower().startswith("data/"):
                evt_rel = f"data/animations/{evt_rel}" if "/" not in evt_rel else f"data/{evt_rel}"
            evt_txt = evt_reader(evt_rel)
            if evt_txt is not None and "event " not in evt_txt.lower():
                issues.append({
                    "skeleton": cur_skel,
                    "slot": slot,
                    "line": str(line_no),
                    "rule": "skeleton.empty_evt",
                    "message": f"L{line_no} {cur_skel}:{slot} evt file '{evt_rel}' has no event lines",
                })
    return issues


def parse_skeleton_hierarchy_bytes(raw: bytes) -> dict[str, Any]:
    """Parse bone hierarchy (`name`, `parent`, `world_pos`, `inv_bind`) from a `skeletons.dat` blob."""
    if len(raw) < 96:
        return {"valid": False, "bones": []}
    matches = list(re.finditer(rb"bone_[A-Za-z0-9_]+\x00", raw))
    if not matches:
        return {"valid": False, "bones": []}

    bones: list[dict[str, Any]] = []
    for m in matches:
        if m.start() < 76:
            return {"valid": False, "bones": []}
        bname = m.group(0)[:-1].decode("ascii", errors="ignore")
        rec = raw[m.start() - 76 : m.start()]
        parent_idx = struct.unpack_from("<i", rec, 16)[0]
        inv_bind = struct.unpack_from("<12f", rec, 28)
        world_pos = [round(-inv_bind[3], 5), round(-inv_bind[7], 5), round(-inv_bind[11], 5)]
        bones.append({
            "name": bname,
            "parent": parent_idx,
            "world_pos": world_pos,
            "inv_bind": [round(x, 6) for x in inv_bind],
        })

    # Compute local offset relative to parent
    for i, b in enumerate(bones):
        p = b["parent"]
        if 0 <= p < len(bones):
            pp = bones[p]["world_pos"]
            b["local_pos"] = [
                round(b["world_pos"][0] - pp[0], 5),
                round(b["world_pos"][1] - pp[1], 5),
                round(b["world_pos"][2] - pp[2], 5),
            ]
        else:
            b["local_pos"] = list(b["world_pos"])

    topo = [[b["name"], b["parent"]] for b in bones]
    topo_sha256 = hashlib.sha256(json.dumps(topo).encode("utf-8")).hexdigest()
    return {
        "valid": True,
        "bone_count": len(bones),
        "topo_sha256": topo_sha256[:12],
        "topo_sha256_full": topo_sha256,
        "bones": bones,
    }


def parse_pack_anim_bytes(raw: bytes) -> dict[str, Any]:
    """Parse per-frame bone quaternions `(qx, qy, qz, qw)` from a `pack.dat` animation blob."""
    if len(raw) < 5:
        return {"valid": False, "nframes": 0, "nbones": 0, "quats": []}
    nframes, nbones, _ = struct.unpack_from("<HHB", raw, 0)
    needed = 5 + nframes * nbones * 16
    if nframes == 0 or nbones == 0 or len(raw) < needed:
        return {"valid": False, "nframes": 0, "nbones": 0, "quats": []}
    q_floats = struct.unpack_from(f"<{nframes * nbones * 4}f", raw, 5)
    return {
        "valid": True,
        "nframes": nframes,
        "nbones": nbones,
        "quats": [round(x, 5) for x in q_floats],
    }


