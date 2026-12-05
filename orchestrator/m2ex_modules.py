"""Modular serializer & registry for official M2EX engine features and extension configs.

Supports selective, composable export of official M2EX modules into a mod directory
(or standalone feature pack):
- `caps_ex` (`data/descr_caps_ex.txt`)
- `toggles_ex` (`data/descr_toggles_ex.txt`)
- `descr_ex` (`data/descr_ex.txt`)
- `font_db_ex` (`data/descr_font_db_ex.txt`)
- `water_ex` (`data/descr_water_ex.txt`)
- `water_effects_ex` (`data/descr_water_effects_ex.txt`)
- `strategy_lighting_ex` (`data/descr_strategy_lighting_ex.txt`)
- `campaign_ai_db_ex` (`data/descr_campaign_ai_db_ex.xml`)
- `squirrel_scripts` (`modules/*.nut` via `nut_compiler`)
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Callable
import xml.etree.ElementTree as ET

from orchestrator.nut_compiler import write_nut_modules

M2EX_OFFICIAL_MODULES: dict[str, str] = {
    "caps_ex": "data/descr_caps_ex.txt",
    "toggles_ex": "data/descr_toggles_ex.txt",
    "descr_ex": "data/descr_ex.txt",
    "font_db_ex": "data/descr_font_db_ex.txt",
    "water_ex": "data/descr_water_ex.txt",
    "water_effects_ex": "data/descr_water_effects_ex.txt",
    "strategy_lighting_ex": "data/descr_strategy_lighting_ex.txt",
    "battle_map_lighting": "data/descr_battle_map_lighting_and_fog_control.txt",
    "aerial_map_ex": "data/descr_aerial_map_ex.txt",
    "unit_campaign_voicelines": "data/unit_campaign_voicelines.txt",
    "campaign_ai_db_ex": "data/descr_campaign_ai_db_ex.xml",
    "squirrel_scripts": "script/modules/",
}


def _format_scalar(val: Any) -> str:
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, (list, tuple)):
        return ", ".join(_format_scalar(v) for v in val)
    return str(val)


def _serialize_kv_or_raw(doc: Any, *, header_comment: str) -> str:
    """Serialize either a raw text string or nested dict/section mapping cleanly."""
    if isinstance(doc, str):
        return doc.rstrip() + "\n"
    if not isinstance(doc, dict):
        raise ValueError(f"Expected dict or str for M2EX config module, got {type(doc).__name__}")
    if isinstance(doc.get("raw_text"), str):
        return str(doc["raw_text"]).rstrip() + "\n"

    lines: list[str] = [f"; {header_comment}"]
    for k, v in doc.items():
        if k in {"enabled", "raw_text"}:
            continue
        if isinstance(v, dict):
            lines.append("")
            lines.append(f"{k}")
            lines.append("{")
            for sk, sv in v.items():
                lines.append(f"    {sk:<28} {_format_scalar(sv)}")
            lines.append("}")
        else:
            lines.append(f"{k:<32} {_format_scalar(v)}")
    return "\n".join(lines).rstrip() + "\n"


def _serialize_campaign_ai_xml(doc: Any) -> str:
    if isinstance(doc, str):
        return doc.rstrip() + "\n"
    if isinstance(doc, dict) and isinstance(doc.get("raw_xml"), str):
        return str(doc["raw_xml"]).rstrip() + "\n"
    if not isinstance(doc, dict):
        raise ValueError("campaign_ai_db_ex must be a dict or XML string")

    root = ET.Element("campaign_ai_db")
    for sec_name, entries in doc.items():
        if sec_name in {"enabled", "raw_xml"}:
            continue
        sec_el = ET.SubElement(root, str(sec_name))
        if isinstance(entries, dict):
            for k, v in entries.items():
                ET.SubElement(sec_el, "entry", {"name": str(k), "value": _format_scalar(v)})
        elif isinstance(entries, list):
            for item in entries:
                if isinstance(item, dict):
                    attrs = {str(ak): _format_scalar(av) for ak, av in item.items()}
                    ET.SubElement(sec_el, "entry", attrs)
    ET.indent(root, space="  ")
    return '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"


_TEXT_SERIALIZERS: dict[str, Callable[[Any], str]] = {
    "caps_ex": lambda d: _serialize_kv_or_raw(d, header_comment="M2EX capabilities (descr_caps_ex.txt)"),
    "toggles_ex": lambda d: _serialize_kv_or_raw(d, header_comment="M2EX feature toggles (descr_toggles_ex.txt)"),
    "descr_ex": lambda d: _serialize_kv_or_raw(d, header_comment="M2EX extended engine parameters (descr_ex.txt)"),
    "font_db_ex": lambda d: _serialize_kv_or_raw(d, header_comment="M2EX font database (descr_font_db_ex.txt)"),
    "water_ex": lambda d: _serialize_kv_or_raw(d, header_comment="M2EX HD water configuration (descr_water_ex.txt)"),
    "water_effects_ex": lambda d: _serialize_kv_or_raw(
        d, header_comment="M2EX water & volumetric splash effects (descr_water_effects_ex.txt)"
    ),
    "strategy_lighting_ex": lambda d: _serialize_kv_or_raw(
        d, header_comment="M2EX campaign lighting (descr_strategy_lighting_ex.txt)"
    ),
    "battle_map_lighting": lambda d: _serialize_kv_or_raw(
        d, header_comment="M2EX battle lighting & volumetric fog (descr_battle_map_lighting_and_fog_control.txt)"
    ),
    "aerial_map_ex": lambda d: _serialize_kv_or_raw(
        d, header_comment="M2EX per-climate roads, cliffs, mountains & trade (descr_aerial_map_ex.txt)"
    ),
    "unit_campaign_voicelines": lambda d: _serialize_kv_or_raw(
        d, header_comment="M2EX campaign-card selection voice overrides (unit_campaign_voicelines.txt)"
    ),
    "campaign_ai_db_ex": _serialize_campaign_ai_xml,
}


def compile_m2ex_modules(
    spec: dict[str, Any],
    out_dir: Path | str,
    *,
    only_modules: list[str] | tuple[str, ...] | None = None,
) -> dict[str, Any]:
    """Compile selected official M2EX modules from ``spec['m2ex_modules']`` into ``out_dir``."""
    out_path = Path(out_dir)
    mods_cfg = spec.get("m2ex_modules")
    if not isinstance(mods_cfg, dict) or not mods_cfg:
        return {"modules_written": [], "files_written": []}

    selected = {str(m).strip() for m in only_modules} if only_modules is not None else None
    unknown = [m for m in mods_cfg if m not in M2EX_OFFICIAL_MODULES]
    if unknown:
        raise ValueError(f"Unknown M2EX module(s): {', '.join(sorted(unknown))}")

    modules_written: list[str] = []
    files_written: list[str] = []

    for mod_key, mod_payload in mods_cfg.items():
        if selected is not None and mod_key not in selected:
            continue
        if isinstance(mod_payload, dict) and mod_payload.get("enabled") is False:
            continue
        if mod_payload is None:
            continue

        if mod_key == "squirrel_scripts":
            if isinstance(mod_payload, dict):
                log_spec = mod_payload.get("logistics_spec")
                mgl_spec = mod_payload.get("mongol_ai_spec") or mod_payload.get("mongol_spec")
                if log_spec is not None or mgl_spec is not None:
                    written = write_nut_modules(
                        out_path,
                        logistics_spec=log_spec,
                        mongol_ai_spec=mgl_spec,
                    )
                    for p in written.values():
                        files_written.append(str(p))
                    if written:
                        modules_written.append(mod_key)
            continue

        rel_target = M2EX_OFFICIAL_MODULES[mod_key]
        rendered = _TEXT_SERIALIZERS[mod_key](mod_payload)
        target = out_path / rel_target
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rendered, encoding="utf-8")
        modules_written.append(mod_key)
        files_written.append(str(target))

    return {
        "modules_written": modules_written,
        "files_written": files_written,
    }
