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
    """Ensure `mtw2.lnt` has `needed_count` full-size (59x59) UIP_CAMPAIGN_FACTION_SELECT slots in 2+ rows."""
    matches = list(_SLOT_RE.finditer(lnt_text))
    if not matches or needed_count <= 17:
        return lnt_text

    total = max(len(matches), needed_count)
    # Keep full 59x59 shields, 17 per row: Row 1 at y=66 (66..125), Row 2 at y=127 (127..186, above y=190 panel)
    coords = []
    for i in range(total):
        row = i // 17
        col = i % 17
        coords.append((2 + col * 60, 66 + row * 61, 59))

    first_start = matches[0].start()
    last_end = matches[-1].end()
    rebuilt = "\n".join(_slot_block(i + 1, *coords[i]) for i in range(total))
    out = lnt_text[:first_start] + rebuilt + lnt_text[last_end:]
    # Lift "Select Faction" title slightly (y=24 -> y=4) so Row 1 at y=66 doesn't overlap it
    out = re.sub(
        r"(<UI piece>ImpCam_choose_faction\s*\r?\n\s*<identifier>UIP_EMPTY_ART</identifier>\s*\r?\n\s*<Parameters>\s*\r?\n\s*<x>\d+</x>\s*\r?\n\s*<y>)\d+(</y>)",
        r"\g<1>4\g<2>",
        out,
        count=1,
    )
    return out
