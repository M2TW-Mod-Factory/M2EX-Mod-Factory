"""Atomic structured parsers for `descr_projectile.txt`, `descr_engines.txt`, and `descr_mounted_engines.txt`."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _normalize_asset_path(val: str) -> str:
    return val.strip().replace("\\", "/")


def _coerce_scalar(val: str) -> Any:
    """Convert numeric or boolean tokens to Python primitives when unambiguous."""
    s = val.strip()
    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    try:
        if "." not in s and "e" not in low:
            return int(s)
        return float(s)
    except ValueError:
        return s


def _parse_float_list(val: str) -> list[float]:
    tokens = [tok.strip() for tok in val.replace(",", " ").split() if tok.strip()]
    out: list[float] = []
    for tok in tokens:
        try:
            out.append(float(tok))
        except ValueError:
            continue
    return out


def parse_descr_projectile_text(text: str) -> dict[str, Any]:
    """Parse `data/descr_projectile.txt` into global delays and structured projectile records."""
    delays: dict[str, float] = {}
    projectiles: dict[str, dict[str, Any]] = {}
    order: list[str] = []

    current: dict[str, Any] | None = None
    in_triangle = False

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line)
        if not line:
            continue

        parts = line.split(None, 1)
        key = parts[0].lower()
        val = parts[1].strip() if len(parts) > 1 else ""

        if current is None and key == "delay" and val:
            dparts = val.split(None, 1)
            if len(dparts) == 2:
                try:
                    delays[dparts[0].lower()] = float(dparts[1].strip())
                except ValueError:
                    pass
            continue

        if key == "projectile" and val:
            name = val.split()[0]
            current = {
                "name": name,
                "flags": [],
                "models": [],
                "props": {},
            }
            projectiles[name] = current
            order.append(name)
            in_triangle = False
            continue

        if current is None:
            continue

        if key == "triangle":
            in_triangle = True
            current.setdefault("triangle", {})
            continue

        if key == "end":
            in_triangle = False
            continue

        if in_triangle:
            tri = current.setdefault("triangle", {})
            if key == "texture":
                tri["texture"] = _normalize_asset_path(val)
            elif key in ("tail", "length"):
                tri[key] = _coerce_scalar(val)
            else:
                nums = _parse_float_list(val)
                tri[key] = nums if len(nums) > 1 else _coerce_scalar(val)
            continue

        if not val:
            if key not in current["flags"]:
                current["flags"].append(key)
            continue

        if key == "flaming":
            current["flaming_base"] = val
        elif key == "model":
            m_parts = [p.strip() for p in val.split(",", 1)]
            model_entry: dict[str, Any] = {"path": _normalize_asset_path(m_parts[0])}
            if len(m_parts) > 1 and m_parts[1]:
                model_entry["lod_distance"] = _coerce_scalar(m_parts[1])
            current["models"].append(model_entry)
        elif key == "velocity":
            current["velocity"] = _parse_float_list(val)
        elif key == "display":
            current["display"] = val.split()
        elif key in (
            "damage",
            "damage_to_troops",
            "radius",
            "mass",
            "area",
            "min_angle",
            "max_angle",
            "effect_offset",
            "accuracy_vs_units",
            "accuracy_vs_buildings",
            "accuracy_vs_towers",
        ):
            coerced = _coerce_scalar(val)
            current[key] = coerced
            current["props"][key] = coerced
        else:
            current["props"][key] = _coerce_scalar(val)

    return {
        "delays": delays,
        "projectiles": projectiles,
        "order": order,
    }


def parse_descr_projectile_file(path: Path) -> dict[str, Any]:
    """Read and parse a `descr_projectile.txt` file."""
    return parse_descr_projectile_text(path.read_text(encoding="utf-8", errors="replace"))


def _parse_engines_common(text: str) -> dict[str, Any]:
    """Parse `descr_engines.txt` or `descr_mounted_engines.txt` into structured engine records."""
    records: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    active_groups: list[str] = []
    in_crew = False

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line)
        if not line:
            continue

        parts = line.split(None, 1)
        key = parts[0].lower()
        val = parts[1].strip() if len(parts) > 1 else ""

        if key == "type" and val:
            engine_type = val.split()[0]
            current = {
                "type": engine_type,
                "culture": "",
                "class": "",
                "variant": "",
                "model_groups": {},
                "crew_animations": [],
                "push_points": [],
                "stations": [],
                "props": {},
            }
            records.append(current)
            active_groups = []
            in_crew = False
            continue

        if current is None:
            continue

        if key == "crew_animations":
            in_crew = True
            continue

        if key == "end":
            in_crew = False
            continue

        if in_crew:
            args = [a.strip() for a in val.split(",") if a.strip()] if val else []
            current["crew_animations"].append({"action": key, "args": args})
            continue

        if key == "engine_model_group":
            active_groups = [g.strip().lower() for g in val.split(",") if g.strip()]
            for grp in active_groups:
                current["model_groups"].setdefault(grp, {"meshes": []})
            continue

        if key in ("engine_skeleton", "engine_bone_map", "engine_collision", "engine_mesh"):
            targets = active_groups or ["default"]
            for grp in targets:
                grp_doc = current["model_groups"].setdefault(grp, {"meshes": []})
                if key == "engine_skeleton":
                    grp_doc["skeleton"] = val
                elif key == "engine_bone_map":
                    grp_doc["bone_map"] = _normalize_asset_path(val)
                elif key == "engine_collision":
                    grp_doc["collision"] = _normalize_asset_path(val)
                elif key == "engine_mesh":
                    m_parts = [p.strip() for p in val.split(",", 1)]
                    mesh_entry: dict[str, Any] = {"path": _normalize_asset_path(m_parts[0])}
                    if len(m_parts) > 1 and m_parts[1]:
                        mesh_entry["lod_distance"] = _coerce_scalar(m_parts[1])
                    grp_doc["meshes"].append(mesh_entry)
            continue

        if key in ("culture", "class", "variant"):
            current[key] = val
            continue

        if key == "engine_push_point":
            current["push_points"].append(val)
            continue

        if key == "engine_station":
            current["stations"].append(val)
            continue

        if key in ("pathfinding_data", "reference_points"):
            current["props"][key] = _normalize_asset_path(val) if val.lower() != "none" else "none"
        elif key == "missile_pos":
            current["props"][key] = _parse_float_list(val)
        else:
            current["props"][key] = _coerce_scalar(val) if val else True

    engines: dict[str, dict[str, Any]] = {}
    order: list[str] = []
    for rec in records:
        base = rec["type"]
        variant = rec.get("variant", "")
        rec_key = f"{base}:{variant}" if variant else base
        if rec_key in engines:
            idx = 2
            while f"{rec_key}#{idx}" in engines:
                idx += 1
            rec_key = f"{rec_key}#{idx}"
        engines[rec_key] = rec
        order.append(rec_key)

    return {
        "engines": engines,
        "records": records,
        "order": order,
    }


def parse_descr_engines_text(text: str) -> dict[str, Any]:
    """Parse `data/descr_engines.txt` into structured siege engine records."""
    return _parse_engines_common(text)


def parse_descr_engines_file(path: Path) -> dict[str, Any]:
    """Read and parse a `descr_engines.txt` file."""
    return parse_descr_engines_text(path.read_text(encoding="utf-8", errors="replace"))


def parse_descr_mounted_engines_text(text: str) -> dict[str, Any]:
    """Parse `data/descr_mounted_engines.txt` into structured mounted engine records."""
    return _parse_engines_common(text)


def parse_descr_mounted_engines_file(path: Path) -> dict[str, Any]:
    """Read and parse a `descr_mounted_engines.txt` file."""
    return parse_descr_mounted_engines_text(path.read_text(encoding="utf-8", errors="replace"))
