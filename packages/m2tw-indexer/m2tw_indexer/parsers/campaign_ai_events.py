"""Structured parsers and roundtrip serializers for M2TW campaign AI DB and historic events.

Supports:
- ``descr_campaign_ai_db.xml`` (using stdlib ``xml.etree.ElementTree``)
- ``historic_events.txt``
"""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from .projectiles import _coerce_scalar, _normalize_asset_path, _strip_comment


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
    """Format a Python scalar into string representation."""
    if isinstance(val, bool):
        return "true" if val else "false"
    return str(val)


# ---------------------------------------------------------------------------
# descr_campaign_ai_db.xml
# ---------------------------------------------------------------------------


def _xml_element_to_dict(el: ET.Element) -> tuple[dict[str, Any], int]:
    """Recursively convert an ``ET.Element`` into a deterministic dict and element count."""
    attribs = {k: _coerce_scalar(v) for k, v in el.attrib.items()}
    text_val = el.text.strip() if el.text and el.text.strip() else None
    children: list[dict[str, Any]] = []
    count = 1
    for child in el:
        child_doc, child_count = _xml_element_to_dict(child)
        children.append(child_doc)
        count += child_count

    return {
        "tag": el.tag,
        "attribs": attribs,
        "text": text_val,
        "children": children,
    }, count


def _dict_to_xml_element(node: dict[str, Any]) -> ET.Element:
    """Recursively reconstruct an ``ET.Element`` from a parsed node dict."""
    tag = str(node["tag"])
    attribs = {str(k): _format_scalar(v) for k, v in (node.get("attribs") or {}).items()}
    el = ET.Element(tag, attribs)
    if node.get("text") is not None:
        el.text = _format_scalar(node["text"])
    for child in node.get("children") or []:
        el.append(_dict_to_xml_element(child))
    return el


def parse_campaign_ai_db_text(text: str) -> dict[str, Any]:
    """Parse ``descr_campaign_ai_db.xml`` text into a structured dict tree."""
    root_el = ET.fromstring(text.lstrip("\ufeff"))
    root_doc, element_count = _xml_element_to_dict(root_el)
    sections = [child["tag"] for child in root_doc["children"]]
    return {
        "root": root_doc,
        "element_count": element_count,
        "sections": sections,
    }


def parse_campaign_ai_db_file(path: Path | str) -> dict[str, Any]:
    """Read and parse a ``descr_campaign_ai_db.xml`` file."""
    return parse_campaign_ai_db_text(Path(path).read_text(encoding="utf-8-sig", errors="replace"))


def serialize_campaign_ai_db_text(doc: dict[str, Any]) -> str:
    """Serialize a parsed ``descr_campaign_ai_db.xml`` dict back to deterministic XML."""
    root_node = doc.get("root")
    if not isinstance(root_node, dict) or "tag" not in root_node:
        raise ValueError("Expected 'root' node dict with 'tag' in campaign AI DB document")
    root_el = _dict_to_xml_element(root_node)
    ET.indent(root_el, space="   ")
    xml_body = ET.tostring(root_el, encoding="unicode")
    return f'<?xml version="1.0" encoding="utf-8"?>\n{xml_body}\n'


def serialize_campaign_ai_db_file(doc: dict[str, Any], path: Path | str) -> Path:
    """Serialize parsed ``descr_campaign_ai_db.xml`` dict and write to ``path``."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(serialize_campaign_ai_db_text(doc), encoding="utf-8")
    return out_path


def campaign_ai_db_to_json(doc: dict[str, Any], *, indent: int = 2) -> str:
    """Serialize parsed ``descr_campaign_ai_db.xml`` document to deterministic JSON."""
    return json.dumps(doc, indent=indent, ensure_ascii=False)


def campaign_ai_db_from_json(raw: str) -> dict[str, Any]:
    """Load parsed ``descr_campaign_ai_db.xml`` document from JSON."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object for campaign AI DB document")
    return data


# ---------------------------------------------------------------------------
# historic_events.txt
# ---------------------------------------------------------------------------


def _parse_event_date(val: str) -> Any:
    """Parse an event ``date`` value (year, year+season, or year range)."""
    tokens = val.split()
    if len(tokens) == 1:
        return _coerce_scalar(tokens[0])
    if len(tokens) == 2:
        first = _coerce_scalar(tokens[0])
        second = _coerce_scalar(tokens[1])
        if isinstance(first, int) and isinstance(second, str):
            return {"year": first, "season": second}
        if isinstance(first, int) and isinstance(second, int):
            return [first, second]
    return val


def _parse_event_position(val: str) -> list[int | float]:
    """Parse an event ``position`` coordinate pair."""
    tokens = [tok.strip() for tok in val.replace(",", " ").split() if tok.strip()]
    coords: list[int | float] = []
    for tok in tokens:
        coerced = _coerce_scalar(tok)
        if isinstance(coerced, (int, float)) and not isinstance(coerced, bool):
            coords.append(coerced)
    return coords


def parse_historic_events_text(text: str) -> dict[str, Any]:
    """Parse ``historic_events.txt`` into structured event records."""
    events: dict[str, dict[str, Any]] = {}
    order: list[str] = []
    current: dict[str, Any] | None = None

    def _finalize_event() -> None:
        nonlocal current
        if current is not None:
            key = str(current["name"]).lower()
            if key in events:
                idx = 2
                while f"{key}#{idx}" in events:
                    idx += 1
                key = f"{key}#{idx}"
            events[key] = current
            order.append(key)
        current = None

    for raw_line in text.splitlines():
        line = _strip_comment(raw_line)
        if not line:
            continue

        parts = line.split(None, 1)
        key = parts[0].lower()
        val = parts[1].strip() if len(parts) > 1 else ""

        if key == "event" and val:
            _finalize_event()
            eparts = val.split(None, 1)
            if len(eparts) == 2:
                category = eparts[0]
                name = eparts[1].split()[0]
            else:
                category = ""
                name = eparts[0]
            current = {
                "name": name,
                "category": category,
                "date": None,
                "position": None,
                "flags": [],
                "props": {},
            }
            continue

        if current is None:
            continue

        if not val:
            if key not in current["flags"]:
                current["flags"].append(key)
            continue

        if key == "date":
            current["date"] = _parse_event_date(val)
        elif key == "position":
            current["position"] = _parse_event_position(val)
        elif key in ("movie", "image"):
            current["props"][key] = _normalize_asset_path(val)
        elif "," in val:
            current["props"][key] = [_coerce_scalar(tok.strip()) for tok in val.split(",") if tok.strip()]
        else:
            current["props"][key] = _coerce_scalar(val)

    _finalize_event()
    return {
        "events": events,
        "order": order,
    }


def parse_historic_events_file(path: Path | str) -> dict[str, Any]:
    """Read and parse a ``historic_events.txt`` file."""
    return parse_historic_events_text(Path(path).read_text(encoding="utf-8-sig", errors="replace"))


def serialize_historic_events_text(doc: dict[str, Any]) -> str:
    """Serialize a parsed ``historic_events.txt`` dict back to deterministic M2TW text."""
    lines: list[str] = []
    events = doc.get("events") or {}

    for ekey in _ordered_keys(events, doc.get("order")):
        ev = events[ekey]
        name = ev.get("name", ekey)
        category = ev.get("category", "")
        if category:
            lines.append(f"event {category} {name}")
        else:
            lines.append(f"event {name}")

        date_val = ev.get("date")
        if date_val is not None:
            if isinstance(date_val, dict):
                year = date_val.get("year", "")
                season = date_val.get("season", "")
                lines.append(f"    date {year} {season}".rstrip())
            elif isinstance(date_val, list):
                lines.append(f"    date {' '.join(_format_scalar(x) for x in date_val)}")
            else:
                lines.append(f"    date {_format_scalar(date_val)}")

        pos_val = ev.get("position")
        if isinstance(pos_val, list) and pos_val:
            lines.append(f"    position {', '.join(_format_scalar(x) for x in pos_val)}")

        for flag in ev.get("flags") or []:
            lines.append(f"    {flag}")

        for k, v in (ev.get("props") or {}).items():
            if k in ("movie", "image"):
                lines.append(f"    {k} {_normalize_asset_path(str(v))}")
            elif isinstance(v, list):
                lines.append(f"    {k} {', '.join(_format_scalar(x) for x in v)}")
            else:
                lines.append(f"    {k} {_format_scalar(v)}")

        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def serialize_historic_events_file(doc: dict[str, Any], path: Path | str) -> Path:
    """Serialize parsed ``historic_events.txt`` dict and write to ``path``."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(serialize_historic_events_text(doc), encoding="utf-8")
    return out_path


def historic_events_to_json(doc: dict[str, Any], *, indent: int = 2) -> str:
    """Serialize parsed ``historic_events.txt`` document to deterministic JSON."""
    return json.dumps(doc, indent=indent, ensure_ascii=False)


def historic_events_from_json(raw: str) -> dict[str, Any]:
    """Load parsed ``historic_events.txt`` document from JSON."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object for historic events document")
    return data
