"""Structured parsers and roundtrip serializers for M2TW battle rule files.

Supports:
- ``descr_projectile.txt``
- ``descr_engines.txt``
- ``descr_formations.txt``
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .projectiles import (
    _coerce_scalar,
    _normalize_asset_path,
    _strip_comment,
    parse_descr_engines_text,
    parse_descr_projectile_text,
)


def _ordered_keys(mapping: dict[str, Any], order: list[str] | None) -> list[str]:
    """Return keys in ``order`` followed by any remaining keys in ``mapping`` without duplicates."""
    seen: set[str] = set()
    result: list[str] = []
    for k in order or ():
        if k in mapping and k not in seen:
            seen.add(k)
            result.append(k)
        else:
            kl = str(k).lower()
            if kl in mapping and kl not in seen:
                seen.add(kl)
                result.append(kl)
    for k in mapping:
        if k not in seen:
            seen.add(k)
            result.append(k)
    return result


def _format_scalar(val: Any) -> str:
    """Format a Python scalar into M2TW text representation."""
    if isinstance(val, bool):
        return "true" if val else "false"
    return str(val)


def _format_list(values: list[Any], *, sep: str = " ") -> str:
    """Format a list of values with the given separator."""
    return sep.join(_format_scalar(v) for v in values)


def _parse_value(val: str) -> Any:
    """Parse a right-hand-side value into scalar or list of scalars."""
    s = val.strip()
    if not s:
        return True
    if "," in s:
        tokens = [tok.strip() for tok in s.split(",") if tok.strip()]
        return [_coerce_scalar(tok) for tok in tokens]
    tokens = s.split()
    if len(tokens) > 1:
        coerced = [_coerce_scalar(tok) for tok in tokens]
        if all(isinstance(item, (int, float)) for item in coerced):
            return coerced
        return s
    return _coerce_scalar(s)


# ---------------------------------------------------------------------------
# descr_projectile.txt
# ---------------------------------------------------------------------------


def parse_projectile_text(text: str) -> dict[str, Any]:
    """Parse ``descr_projectile.txt`` into delays and structured projectile records."""
    return parse_descr_projectile_text(text)


def parse_projectile_file(path: Path | str) -> dict[str, Any]:
    """Read and parse a ``descr_projectile.txt`` file."""
    return parse_projectile_text(Path(path).read_text(encoding="utf-8-sig", errors="replace"))


def serialize_projectile_text(doc: dict[str, Any]) -> str:
    """Serialize a parsed ``descr_projectile.txt`` dict back to deterministic M2TW text."""
    lines: list[str] = []

    delays = doc.get("delays") or {}
    for dkey, dval in delays.items():
        lines.append(f"delay {dkey} {_format_scalar(dval)}")
    if delays:
        lines.append("")

    projectiles = doc.get("projectiles") or {}
    for pkey in _ordered_keys(projectiles, doc.get("order")):
        proj = projectiles[pkey]
        lines.append(f"projectile {proj.get('name', pkey)}")

        if proj.get("flaming_base"):
            lines.append(f"    flaming {proj['flaming_base']}")

        for flag in proj.get("flags") or []:
            lines.append(f"    {flag}")

        for model in proj.get("models") or []:
            mpath = _normalize_asset_path(str(model.get("path", "")))
            if "lod_distance" in model and model["lod_distance"] is not None:
                lines.append(f"    model {mpath}, {_format_scalar(model['lod_distance'])}")
            else:
                lines.append(f"    model {mpath}")

        if proj.get("velocity"):
            lines.append(f"    velocity {_format_list(proj['velocity'], sep=' ')}")

        if proj.get("display"):
            lines.append(f"    display {_format_list(proj['display'], sep=' ')}")

        props = proj.get("props") or {}
        emitted_props: set[str] = set()
        for k, v in props.items():
            emitted_props.add(k)
            if isinstance(v, list):
                lines.append(f"    {k} {_format_list(v, sep=' ')}")
            else:
                lines.append(f"    {k} {_format_scalar(v)}")

        # Emit any promoted numeric keys if caller constructed dict without duplicating in props
        for promoted in (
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
            if promoted in proj and promoted not in emitted_props:
                lines.append(f"    {promoted} {_format_scalar(proj[promoted])}")

        tri = proj.get("triangle")
        if isinstance(tri, dict) and tri:
            lines.append("    triangle")
            for tk, tv in tri.items():
                if tk == "texture":
                    lines.append(f"        texture {_normalize_asset_path(str(tv))}")
                elif isinstance(tv, list):
                    lines.append(f"        {tk} {_format_list(tv, sep=' ')}")
                else:
                    lines.append(f"        {tk} {_format_scalar(tv)}")
            lines.append("    end")

        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def serialize_projectile_file(doc: dict[str, Any], path: Path | str) -> Path:
    """Serialize parsed ``descr_projectile.txt`` dict and write to ``path``."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(serialize_projectile_text(doc), encoding="utf-8")
    return out_path


def projectile_to_json(doc: dict[str, Any], *, indent: int = 2) -> str:
    """Serialize parsed ``descr_projectile.txt`` document to deterministic JSON."""
    return json.dumps(doc, indent=indent, ensure_ascii=False)


def projectile_from_json(raw: str) -> dict[str, Any]:
    """Load parsed ``descr_projectile.txt`` document from JSON."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object for projectile document")
    return data


# ---------------------------------------------------------------------------
# descr_engines.txt
# ---------------------------------------------------------------------------


def parse_engines_text(text: str) -> dict[str, Any]:
    """Parse ``descr_engines.txt`` into structured siege engine records."""
    return parse_descr_engines_text(text)


def parse_engines_file(path: Path | str) -> dict[str, Any]:
    """Read and parse a ``descr_engines.txt`` file."""
    return parse_engines_text(Path(path).read_text(encoding="utf-8-sig", errors="replace"))


def serialize_engines_text(doc: dict[str, Any]) -> str:
    """Serialize a parsed ``descr_engines.txt`` dict back to deterministic M2TW text."""
    lines: list[str] = []
    records = doc.get("records")
    if not isinstance(records, list):
        engines = doc.get("engines") or {}
        records = [engines[k] for k in _ordered_keys(engines, doc.get("order"))]

    for rec in records:
        lines.append(f"type {rec.get('type', '')}".rstrip())
        if rec.get("culture"):
            lines.append(f"    culture {rec['culture']}")
        if rec.get("class"):
            lines.append(f"    class {rec['class']}")
        if rec.get("variant"):
            lines.append(f"    variant {rec['variant']}")

        model_groups = rec.get("model_groups") or {}
        for grp_name, grp_doc in model_groups.items():
            lines.append(f"    engine_model_group {grp_name}")
            if grp_doc.get("skeleton"):
                lines.append(f"        engine_skeleton {grp_doc['skeleton']}")
            if grp_doc.get("bone_map"):
                lines.append(f"        engine_bone_map {_normalize_asset_path(str(grp_doc['bone_map']))}")
            if grp_doc.get("collision"):
                lines.append(f"        engine_collision {_normalize_asset_path(str(grp_doc['collision']))}")
            for mesh in grp_doc.get("meshes") or []:
                mpath = _normalize_asset_path(str(mesh.get("path", "")))
                if "lod_distance" in mesh and mesh["lod_distance"] is not None:
                    lines.append(f"        engine_mesh {mpath}, {_format_scalar(mesh['lod_distance'])}")
                else:
                    lines.append(f"        engine_mesh {mpath}")

        for pp in rec.get("push_points") or []:
            lines.append(f"    engine_push_point {pp}")

        for st in rec.get("stations") or []:
            lines.append(f"    engine_station {st}")

        crew_anims = rec.get("crew_animations") or []
        if crew_anims:
            lines.append("    crew_animations")
            for anim in crew_anims:
                action = anim.get("action", "")
                args = anim.get("args") or []
                if args:
                    lines.append(f"        {action} {', '.join(str(a) for a in args)}")
                else:
                    lines.append(f"        {action}")
            lines.append("    end")

        for k, v in (rec.get("props") or {}).items():
            if v is True:
                lines.append(f"    {k}")
            elif isinstance(v, list):
                lines.append(f"    {k} {_format_list(v, sep=' ')}")
            else:
                lines.append(f"    {k} {_format_scalar(v)}")

        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def serialize_engines_file(doc: dict[str, Any], path: Path | str) -> Path:
    """Serialize parsed ``descr_engines.txt`` dict and write to ``path``."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(serialize_engines_text(doc), encoding="utf-8")
    return out_path


def engines_to_json(doc: dict[str, Any], *, indent: int = 2) -> str:
    """Serialize parsed ``descr_engines.txt`` document to deterministic JSON."""
    return json.dumps(doc, indent=indent, ensure_ascii=False)


def engines_from_json(raw: str) -> dict[str, Any]:
    """Load parsed ``descr_engines.txt`` document from JSON."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object for engines document")
    return data


# ---------------------------------------------------------------------------
# descr_formations.txt
# ---------------------------------------------------------------------------


def parse_formations_text(text: str) -> dict[str, Any]:
    """Parse ``descr_formations.txt`` into structured formation and block definitions."""
    formations: dict[str, dict[str, Any]] = {}
    order: list[str] = []

    current: dict[str, Any] | None = None
    current_block: dict[str, Any] | None = None

    def _finalize_block() -> None:
        nonlocal current_block
        if current is not None and current_block is not None:
            current["blocks"].append(current_block)
        current_block = None

    def _finalize_formation() -> None:
        nonlocal current
        _finalize_block()
        if current is not None:
            key = str(current["name"]).lower()
            if key in formations:
                idx = 2
                while f"{key}#{idx}" in formations:
                    idx += 1
                key = f"{key}#{idx}"
            formations[key] = current
            order.append(key)
        current = None

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line)
        if not line:
            continue

        parts = line.split(None, 1)
        key = parts[0].lower()
        val = parts[1].strip() if len(parts) > 1 else ""

        if key == "formation" and val:
            _finalize_formation()
            current = {
                "name": val.split()[0],
                "flags": [],
                "props": {},
                "blocks": [],
            }
            continue

        if current is None:
            continue

        if key == "block":
            _finalize_block()
            current_block = {
                "flags": [],
                "props": {},
            }
            if val:
                current_block["name"] = val
            continue

        if key == "end":
            if current_block is not None:
                _finalize_block()
            else:
                _finalize_formation()
            continue

        target = current_block if current_block is not None else current
        if not val:
            if key not in target["flags"]:
                target["flags"].append(key)
        else:
            target["props"][key] = _parse_value(val)

    _finalize_formation()
    return {
        "formations": formations,
        "order": order,
    }


def parse_formations_file(path: Path | str) -> dict[str, Any]:
    """Read and parse a ``descr_formations.txt`` file."""
    return parse_formations_text(Path(path).read_text(encoding="utf-8-sig", errors="replace"))


def serialize_formations_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``descr_formations.txt`` dict back to deterministic M2TW text."""
    lines: list[str] = []
    formations = doc.get("formations") or {}

    for fkey in _ordered_keys(formations, doc.get("order")):
        form = formations[fkey]
        lines.append(f"formation {form.get('name', fkey)}")

        for flag in form.get("flags") or []:
            lines.append(f"    {flag}")

        for k, v in (form.get("props") or {}).items():
            if isinstance(v, list):
                sep = ", " if not all(isinstance(x, (int, float)) for x in v) or k in ("spacing", "position", "offset") else " "
                lines.append(f"    {k} {_format_list(v, sep=sep)}")
            else:
                lines.append(f"    {k} {_format_scalar(v)}")

        for blk in form.get("blocks") or []:
            if blk.get("name"):
                lines.append(f"    block {blk['name']}")
            else:
                lines.append("    block")

            for flag in blk.get("flags") or []:
                lines.append(f"        {flag}")

            for k, v in (blk.get("props") or {}).items():
                if isinstance(v, list):
                    sep = ", " if not all(isinstance(x, (int, float)) for x in v) or k in ("spacing", "position", "offset") else " "
                    lines.append(f"        {k} {_format_list(v, sep=sep)}")
                else:
                    lines.append(f"        {k} {_format_scalar(v)}")

            lines.append("    end")

        lines.append("end")
        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def serialize_formations_file(doc: dict[str, Any], path: Path | str) -> Path:
    """Serialize parsed ``descr_formations.txt`` dict and write to ``path``."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(serialize_formations_text(doc), encoding="utf-8")
    return out_path


def formations_to_json(doc: dict[str, Any], *, indent: int = 2) -> str:
    """Serialize parsed ``descr_formations.txt`` document to deterministic JSON."""
    return json.dumps(doc, indent=indent, ensure_ascii=False)


def formations_from_json(raw: str) -> dict[str, Any]:
    """Load parsed ``descr_formations.txt`` document from JSON."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object for formations document")
    return data
