"""Atomic structured parsers for M2EX `*_ex` configuration files.

Covers:
- `descr_campaign_ai_db_ex.xml` (global LTGD thresholds + faction AI label decisions)
- `descr_water_ex.txt` (hierarchical climate/season/ground_type/weather/river/ambient water)
- `descr_water_effects_ex.txt` (effect definitions, effect instances, and effect_sets)
- `descr_strategy_lighting_ex.txt` (linear-space strategy map lighting parameters)
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


def _strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def _normalize_asset_path(val: str) -> str:
    return val.strip().replace("\\", "/")


def _coerce_scalar(raw: str) -> Any:
    """Convert scalar text tokens (bool, int, float with optional 'f' suffix, or str)."""
    s = raw.strip()
    if not s:
        return ""
    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    num_s = s[:-1] if (low.endswith("f") and len(s) > 1 and s[-2].isdigit()) else s
    try:
        if "." not in num_s and "e" not in num_s.lower():
            return int(num_s)
        return float(num_s)
    except ValueError:
        return s


def _coerce_value_tokens(raw: str) -> Any:
    """Parse a setting value: bracketed range, comma/space vector, path, or scalar."""
    s = raw.strip()
    if not s:
        return True
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        return [_coerce_scalar(tok) for tok in inner.replace(",", " ").split() if tok]
    if "," in s:
        parts = [p.strip() for p in s.split(",") if p.strip()]
        return [_coerce_scalar(p) for p in parts]
    tokens = s.split()
    if len(tokens) == 1:
        tok = tokens[0]
        if "/" in tok or "\\" in tok:
            return _normalize_asset_path(tok)
        return _coerce_scalar(tok)
    return [_coerce_scalar(tok) for tok in tokens]


def _read_text_safe(path: Path | str) -> str | None:
    p = Path(path)
    if not p.is_file():
        return None
    return p.read_text(encoding="utf-8", errors="replace")


def _tokenize_braced_lines(text: str) -> list[str]:
    """Strip `;` comments and isolate `{` and `}` as standalone line tokens."""
    tokens: list[str] = []
    for raw_line in text.splitlines():
        clean = _strip_comment(raw_line)
        if not clean:
            continue
        buf: list[str] = []
        for ch in clean:
            if ch in ("{", "}"):
                segment = "".join(buf).strip()
                if segment:
                    tokens.append(segment)
                tokens.append(ch)
                buf.clear()
            else:
                buf.append(ch)
        tail = "".join(buf).strip()
        if tail:
            tokens.append(tail)
    return tokens


def _coerce_xml_attribs(attrib: dict[str, str]) -> dict[str, Any]:
    return {k: _coerce_scalar(v) for k, v in attrib.items()}


def _parse_decision_entry(entry_el: ET.Element) -> dict[str, Any]:
    entry: dict[str, Any] = {}
    for child in entry_el:
        if child.tag in ("min_entry", "max_entry", "faction_attitude"):
            entry[child.tag] = _coerce_xml_attribs(child.attrib)
    return entry


def parse_campaign_ai_db_ex_text(text: str) -> dict[str, Any]:
    """Parse `descr_campaign_ai_db_ex.xml` text into global params and faction AI labels."""
    root = ET.fromstring(text)
    globals_map: dict[str, Any] = {}
    faction_labels: dict[str, dict[str, Any]] = {}
    total_decisions = 0

    for child in root:
        if child.tag != "faction_ai_label":
            if len(child.attrib) == 1:
                only_val = next(iter(child.attrib.values()))
                globals_map[child.tag] = _coerce_scalar(only_val)
            elif child.attrib:
                globals_map[child.tag] = _coerce_xml_attribs(child.attrib)
            elif child.text and child.text.strip():
                globals_map[child.tag] = _coerce_scalar(child.text)
            continue

        label_name = child.attrib.get("name", "default")
        defend_list: list[dict[str, Any]] = []
        invasion_list: list[dict[str, Any]] = []

        for section in child:
            target = defend_list if section.tag == "defend_decisions" else (
                invasion_list if section.tag == "invasion_decisions" else None
            )
            if target is None:
                continue
            for entry_el in section:
                if entry_el.tag == "decision_entry":
                    target.append(_parse_decision_entry(entry_el))

        total_decisions += len(defend_list) + len(invasion_list)
        faction_labels[label_name] = {
            "name": label_name,
            "defend_decisions": defend_list,
            "invasion_decisions": invasion_list,
        }

    return {
        "present": True,
        "globals": globals_map,
        "faction_labels": faction_labels,
        "label_count": len(faction_labels),
        "decision_count": total_decisions,
    }


def parse_campaign_ai_db_ex_file(path: Path | str) -> dict[str, Any]:
    """Parse `descr_campaign_ai_db_ex.xml` from disk."""
    text = _read_text_safe(path)
    if text is None:
        return {"present": False, "globals": {}, "faction_labels": {}, "label_count": 0, "decision_count": 0}
    return parse_campaign_ai_db_ex_text(text)


_WATER_BLOCK_KINDS = frozenset({"default", "climate", "season", "ground_type", "weather", "river", "ambient", "texture"})


def _collect_water_textures(node: dict[str, Any], out: list[str]) -> None:
    for key, val in node["settings"].items():
        if key.endswith("texture") and isinstance(val, str) and val not in out:
            out.append(val)
    for child in node["children"]:
        _collect_water_textures(child, out)


def parse_descr_water_ex_text(text: str) -> dict[str, Any]:
    """Parse `descr_water_ex.txt` hierarchical blocks and water settings."""
    tokens = _tokenize_braced_lines(text)
    root_blocks: list[dict[str, Any]] = []
    stack: list[dict[str, Any]] = []
    pending_header: tuple[str, list[str]] | None = None
    block_count = 0

    for tok in tokens:
        if tok == "{":
            kind, targets = pending_header if pending_header is not None else ("block", [])
            pending_header = None
            node: dict[str, Any] = {
                "kind": kind,
                "targets": targets,
                "settings": {},
                "children": [],
            }
            if stack:
                stack[-1]["children"].append(node)
            else:
                root_blocks.append(node)
            stack.append(node)
            block_count += 1
            continue

        if tok == "}":
            pending_header = None
            if stack:
                stack.pop()
            continue

        parts = tok.split()
        head = parts[0].lower()
        rest = parts[1:]

        if head in _WATER_BLOCK_KINDS and (not rest or head != "default" or not stack or stack[-1]["kind"] == "ambient"):
            pending_header = (head, rest)
            continue

        if stack:
            key = parts[0]
            val_str = tok[len(parts[0]):].strip()
            stack[-1]["settings"][key] = _coerce_value_tokens(val_str) if val_str else True

    default_block: dict[str, Any] | None = None
    climates: dict[str, dict[str, Any]] = {}
    textures: list[str] = []

    for blk in root_blocks:
        _collect_water_textures(blk, textures)
        if blk["kind"] == "default":
            default_block = blk
        elif blk["kind"] == "climate":
            key = " ".join(blk["targets"]) if blk["targets"] else "all"
            climates[key] = blk

    return {
        "present": True,
        "block_count": block_count,
        "default": default_block,
        "climates": climates,
        "blocks": root_blocks,
        "textures": textures,
    }


def parse_descr_water_ex_file(path: Path | str) -> dict[str, Any]:
    """Parse `descr_water_ex.txt` from disk."""
    text = _read_text_safe(path)
    if text is None:
        return {"present": False, "block_count": 0, "default": None, "climates": {}, "blocks": [], "textures": []}
    return parse_descr_water_ex_text(text)


def _parse_braced_tree(text: str) -> list[dict[str, Any]]:
    """Parse generic `header { ... }` nested blocks into a list of node dicts."""
    tokens = _tokenize_braced_lines(text)
    roots: list[dict[str, Any]] = []
    stack: list[dict[str, Any]] = []
    pending_header: str | None = None

    for tok in tokens:
        if tok == "{":
            header = pending_header or ""
            pending_header = None
            node: dict[str, Any] = {"header": header, "lines": [], "children": []}
            if stack:
                stack[-1]["children"].append(node)
            else:
                roots.append(node)
            stack.append(node)
            continue

        if tok == "}":
            if pending_header is not None and stack:
                stack[-1]["lines"].append(pending_header)
            pending_header = None
            if stack:
                stack.pop()
            continue

        if pending_header is not None and stack:
            stack[-1]["lines"].append(pending_header)
        pending_header = tok

    if pending_header is not None and stack:
        stack[-1]["lines"].append(pending_header)
    return roots


def _extract_kv_dict(lines: list[str], textures: list[str]) -> dict[str, Any]:
    params: dict[str, Any] = {}
    for line in lines:
        parts = line.split(None, 1)
        key = parts[0]
        val = _coerce_value_tokens(parts[1]) if len(parts) > 1 else True
        params[key] = val
        if key.endswith("texture") and isinstance(val, str) and val not in textures:
            textures.append(val)
    return params


def parse_descr_water_effects_ex_text(text: str) -> dict[str, Any]:
    """Parse `descr_water_effects_ex.txt` definitions, effects, and effect sets."""
    nodes = _parse_braced_tree(text)
    settings: dict[str, dict[str, Any]] = {}
    effects: dict[str, dict[str, Any]] = {}
    effect_sets: dict[str, list[str]] = {}
    textures: list[str] = []

    for node in nodes:
        hparts = node["header"].split()
        if not hparts:
            continue
        kind = hparts[0].lower()

        if kind == "settings":
            for def_node in node["children"]:
                dparts = def_node["header"].split()
                if len(dparts) < 2 or dparts[0].lower() != "definition":
                    continue
                def_name = dparts[1]
                def_entry: dict[str, Any] = {"default": {}, "classes": {}}
                for cls_node in def_node["children"]:
                    cparts = cls_node["header"].split()
                    if not cparts:
                        continue
                    ckind = cparts[0].lower()
                    if ckind == "default":
                        def_entry["default"] = _extract_kv_dict(cls_node["lines"], textures)
                    elif ckind == "class" and len(cparts) >= 2:
                        cls_name = cparts[1]
                        parent = cparts[3] if len(cparts) >= 4 and cparts[2].lower() == "modifies" else None
                        def_entry["classes"][cls_name] = {
                            "modifies": parent,
                            "params": _extract_kv_dict(cls_node["lines"], textures),
                        }
                settings[def_name] = def_entry

        elif kind == "effect" and len(hparts) >= 2:
            eff_name = hparts[1]
            eff_type = ""
            params: dict[str, Any] = {}
            for sub in node["children"]:
                sparts = sub["header"].split()
                if sparts and sparts[0].lower() == "type" and len(sparts) >= 2:
                    eff_type = sparts[1]
                    params = _extract_kv_dict(sub["lines"], textures)
            effects[eff_name] = {"name": eff_name, "type": eff_type, "params": params}

        elif kind == "effect_set" and len(hparts) >= 2:
            set_name = hparts[1]
            members: list[str] = []
            for line in node["lines"]:
                members.extend(tok for tok in line.split() if tok)
            effect_sets[set_name] = members

    return {
        "present": True,
        "settings": settings,
        "effects": effects,
        "effect_sets": effect_sets,
        "effect_count": len(effects),
        "effect_set_count": len(effect_sets),
        "textures": textures,
    }


def parse_descr_water_effects_ex_file(path: Path | str) -> dict[str, Any]:
    """Parse `descr_water_effects_ex.txt` from disk."""
    text = _read_text_safe(path)
    if text is None:
        return {
            "present": False,
            "settings": {},
            "effects": {},
            "effect_sets": {},
            "effect_count": 0,
            "effect_set_count": 0,
            "textures": [],
        }
    return parse_descr_water_effects_ex_text(text)


def parse_descr_strategy_lighting_ex_text(text: str) -> dict[str, Any]:
    """Parse `descr_strategy_lighting_ex.txt` linear-space lighting parameters."""
    settings: dict[str, Any] = {}
    for raw_line in text.splitlines():
        clean = _strip_comment(raw_line)
        if not clean:
            continue
        parts = clean.split(None, 1)
        key = parts[0]
        settings[key] = _coerce_value_tokens(parts[1]) if len(parts) > 1 else True
    return {
        "present": True,
        "key_count": len(settings),
        "settings": settings,
    }


def parse_descr_strategy_lighting_ex_file(path: Path | str) -> dict[str, Any]:
    """Parse `descr_strategy_lighting_ex.txt` from disk."""
    text = _read_text_safe(path)
    if text is None:
        return {"present": False, "key_count": 0, "settings": {}}
    return parse_descr_strategy_lighting_ex_text(text)
