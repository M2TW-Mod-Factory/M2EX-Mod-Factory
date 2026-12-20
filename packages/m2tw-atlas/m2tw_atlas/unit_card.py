"""Atomic TGA unit card & unit info placeholder generator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from m2tw_core.contracts import resolve_case_insensitive


def write_labeled_tga_card(
    out_path: Path,
    label: str,
    faction: str,
    size: tuple[int, int],
) -> None:
    """Write a distinct, legible uncompressed TGA unit card / info placeholder."""
    from PIL import Image, ImageDraw

    w, h = size
    seed = sum(ord(ch) * (idx + 3) for idx, ch in enumerate(label))
    bg = (28 + (seed % 34), 30 + ((seed >> 2) % 30), 38 + ((seed >> 4) % 34))
    border = (188, 152, 86)

    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)
    draw.rectangle([1, 1, w - 2, h - 2], outline=border, width=2 if w >= 120 else 1)
    draw.rectangle([4, 4, w - 5, max(16, int(h * 0.18))], fill=(46, 40, 32))

    max_chars = max(6, w // 7)
    words = label.replace("_", " ").split()
    lines: list[str] = []
    cur = ""
    for word in words:
        cand = f"{cur} {word}".strip()
        if len(cand) <= max_chars or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)

    y = max(20, int(h * 0.28))
    for ln in lines[:6]:
        draw.text((6, y), ln, fill=(242, 232, 200))
        y += 12 if w < 120 else 16

    if h >= 120:
        draw.text((6, h - 20), faction[:max_chars], fill=(180, 168, 138))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="TGA")


def fill_missing_unit_cards(
    mod_dir: Path | str,
    units: list[dict[str, Any]],
    *,
    card_size: tuple[int, int] = (48, 64),
    info_size: tuple[int, int] = (160, 210),
) -> dict[str, list[str]]:
    """Generate only missing `#{dict}.tga` and `{dict}_info.tga` files for `units`."""
    root = Path(mod_dir).resolve()
    generated_cards: list[str] = []
    generated_info: list[str] = []

    for u in units:
        utype = str(u.get("type") or "").strip()
        dkey = str(u.get("dictionary") or "").strip()
        if not dkey:
            continue
        factions = [str(f).strip() for f in (u.get("ownership") or []) if str(f).strip()]
        for fid in factions:
            card_rel = f"data/ui/units/{fid}/#{dkey}.tga"
            if resolve_case_insensitive(root, card_rel) is None:
                write_labeled_tga_card(root / card_rel, utype or dkey, fid, card_size)
                generated_cards.append(card_rel)
            info_rel = f"data/ui/unit_info/{fid}/{dkey}_info.tga"
            if resolve_case_insensitive(root, info_rel) is None:
                write_labeled_tga_card(root / info_rel, utype or dkey, fid, info_size)
                generated_info.append(info_rel)

    return {
        "generated_cards": generated_cards,
        "generated_info": generated_info,
    }
