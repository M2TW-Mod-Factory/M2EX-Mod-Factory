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


def _slot_block(slot_num: int, x: int, y: int, size: int) -> str:
    return (
        f"    <UI piece>CFP_symbol48_{slot_num}\n"
        f"      <identifier>UIP_CAMPAIGN_FACTION_SELECT</identifier>\n"
        f"      <Parameters>\n"
        f"        <x>{x}</x>\n"
        f"        <y>{y}</y>\n"
        f"        <width>{size}</width>\n"
        f"        <height>{size}</height>\n"
        f"        <tool_tip_id>UI_FACTIONS_SELECT_FACTION_INFO</tool_tip_id>\n"
        f"        <locked>false</locked>\n"
        f"      </Parameters>\n"
        f"      <object_data></object_data>\n"
        f"      <object_id>empty_art</object_id>\n"
        f"      <edit_group_id>symbols</edit_group_id>\n"
        f"    </UI piece>"
    )


def ensure_campaign_faction_slots(lnt_text: str, needed_count: int) -> str:
    """Ensure `mtw2.lnt` has `needed_count` visible UIP_CAMPAIGN_FACTION_SELECT slots in the y=110..169 bar."""
    matches = list(_SLOT_RE.finditer(lnt_text))
    if not matches or needed_count <= 17:
        return lnt_text

    total = max(len(matches), needed_count)
    # Fit up to 24 shields in 1 row (y=110..169); for >24, use 2 compact rows inside y=106..168
    if needed_count <= 24:
        step = max(36, 1018 // needed_count)
        size = min(58, step - 2)
        y_base = 110 + max(0, (59 - size) // 2)
        coords = [(2 + i * step, y_base, size) for i in range(total)]
    else:
        per_row = (needed_count + 1) // 2
        step = max(28, 1018 // per_row)
        size = min(30, step - 2)
        coords = []
        for i in range(total):
            row = 0 if i < per_row else 1
            col = i if i < per_row else (i - per_row)
            coords.append((2 + col * step, 106 + row * 32, size))

    first_start = matches[0].start()
    last_end = matches[-1].end()
    rebuilt = "\n".join(_slot_block(i + 1, *coords[i]) for i in range(total))
    return lnt_text[:first_start] + rebuilt + lnt_text[last_end:]
