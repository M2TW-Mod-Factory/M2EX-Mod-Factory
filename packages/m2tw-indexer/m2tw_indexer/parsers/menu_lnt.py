from __future__ import annotations

import re
from typing import Any

_SLOT_RE = re.compile(
    r"([ \t]*<UI piece>CFP_symbol48_(\d+)\s*\r?\n"
    r"\s*<identifier>UIP_CAMPAIGN_FACTION_SELECT</identifier>.*?"
    r"</UI piece>)",
    re.DOTALL,
)


def parse_mtw2_lnt_slots(lnt_text: str) -> dict[str, Any]:
    """Parse campaign faction selection slots from an M2TW `mtw2.lnt` layout file."""
    matches = list(_SLOT_RE.finditer(lnt_text))
    slots: list[dict[str, Any]] = []
    for m in matches:
        blk = m.group(1)
        idx = int(m.group(2))
        x_m = re.search(r"<x>(-?\d+)</x>", blk)
        y_m = re.search(r"<y>(-?\d+)</y>", blk)
        w_m = re.search(r"<width>(-?\d+)</width>", blk)
        h_m = re.search(r"<height>(-?\d+)</height>", blk)
        slots.append(
            {
                "slot": idx,
                "x": int(x_m.group(1)) if x_m else 0,
                "y": int(y_m.group(1)) if y_m else 0,
                "width": int(w_m.group(1)) if w_m else 59,
                "height": int(h_m.group(1)) if h_m else 59,
            }
        )
    custom_count = len(re.findall(r"<identifier>UIP_CUSTOM_FACTION_SELECT</identifier>", lnt_text))
    return {
        "campaign_faction_slots": slots,
        "campaign_slot_count": len(slots),
        "custom_slot_count": custom_count,
    }


def ensure_campaign_faction_slots(lnt_text: str, needed_count: int) -> str:
    """Ensure `mtw2.lnt` has at least `needed_count` UIP_CAMPAIGN_FACTION_SELECT slots."""
    matches = list(_SLOT_RE.finditer(lnt_text))
    if not matches or needed_count <= len(matches):
        return lnt_text

    last_match = matches[-1]
    existing = len(matches)
    extra_blocks: list[str] = []
    # Match vanilla row 2 geometry: 17 slots per row starting at x=33, step=60, y=50 (or y-60 per extra row)
    for slot_num in range(existing + 1, needed_count + 1):
        row2_idx = (slot_num - 18) % 17
        row_offset = (slot_num - 18) // 17
        x = 33 + row2_idx * 60
        y = max(0, 50 - row_offset * 60)
        extra_blocks.append(
            f"    <UI piece>CFP_symbol48_{slot_num}\n"
            f"      <identifier>UIP_CAMPAIGN_FACTION_SELECT</identifier>\n"
            f"      <Parameters>\n"
            f"        <x>{x}</x>\n"
            f"        <y>{y}</y>\n"
            f"        <width>59</width>\n"
            f"        <height>59</height>\n"
            f"        <tool_tip_id>UI_FACTIONS_SELECT_FACTION_INFO</tool_tip_id>\n"
            f"        <locked>false</locked>\n"
            f"      </Parameters>\n"
            f"      <object_data></object_data>\n"
            f"      <object_id>empty_art</object_id>\n"
            f"      <edit_group_id>symbols</edit_group_id>\n"
            f"    </UI piece>"
        )

    insert_at = last_match.end()
    return lnt_text[:insert_at] + "\n" + "\n".join(extra_blocks) + lnt_text[insert_at:]
