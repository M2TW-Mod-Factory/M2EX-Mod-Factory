"""Shared procedural/vanilla unit-card helpers for mod compilation and showcase export."""
from __future__ import annotations

import io
import logging
from pathlib import Path
from typing import Any



logger = logging.getLogger(__name__)

def _generate_procedural_unit_cards(
    units: list[dict[str, Any]],
    default_faction: str = "england",
) -> dict[str, bytes]:
    """Generate deterministic RGBA TGA unit + unit_info cards for custom EDU units."""
    art_files: dict[str, bytes] = {}
    if not units:
        return art_files
    try:
        import hashlib
        import io
        from PIL import Image, ImageDraw

        for udoc in units:
            udict = str(udoc.get("dictionary") or "").strip()
            if not udict:
                continue
            owners = [
                str(f).strip() for f in (udoc.get("ownership") or []) if str(f).strip()
            ] or [str(udoc.get("faction") or default_faction).strip() or default_faction]
            for fac in owners:
                seed = hashlib.sha256(
                    f"{fac}:{udict}:{udoc.get('soldier_model')}:{udoc.get('mount')}".encode("utf-8")
                ).digest()
                bg = (40 + seed[0] % 120, 30 + seed[1] % 90, 35 + seed[2] % 110, 255)
                accent = (180 + seed[3] % 70, 120 + seed[4] % 110, 40 + seed[5] % 100, 255)
                for rel, sz in (
                    (f"data/ui/units/{fac}/#{udict}.tga", (48, 64)),
                    (f"data/ui/unit_info/{fac}/{udict}_info.tga", (160, 210)),
                ):
                    im = Image.new("RGBA", sz, bg)
                    dr = ImageDraw.Draw(im)
                    w_px, h_px = sz
                    dr.rectangle([2, 2, w_px - 3, h_px - 3], outline=accent, width=max(2, w_px // 24))
                    dr.polygon(
                        [
                            (w_px // 2, h_px // 5),
                            (w_px * 3 // 4, h_px // 2),
                            (w_px // 2, h_px * 4 // 5),
                            (w_px // 4, h_px // 2),
                        ],
                        fill=accent,
                    )
                    if udoc.get("mount"):
                        dr.rectangle([4, h_px - max(8, h_px // 8), w_px - 5, h_px - 4], fill=(220, 180, 70, 255))
                    tga_buf = io.BytesIO()
                    im.save(tga_buf, format="TGA")
                    art_files[rel] = tga_buf.getvalue()
    except Exception:
        pass
    return art_files

def _prefer_vanilla_unit_cards(
    units: list[dict[str, Any]],
    mod_root: Path,
    art_files: dict[str, bytes],
    default_faction: str = "england",
) -> None:
    """Replace synthetic diamond placeholder cards with matching real vanilla TGAs when available."""
    for udoc in units:
        udict = str(udoc.get("dictionary") or "").strip()
        if not udict:
            continue
        owners = [
            str(f).strip() for f in (udoc.get("ownership") or []) if str(f).strip()
        ] or [str(udoc.get("faction") or default_faction).strip() or default_faction]
        soldier = str(udoc.get("soldier_model") or "").strip().lower()
        uclass = str(udoc.get("class") or "").strip().lower()
        ucat = str(udoc.get("category") or "").strip().lower()
        name_l = f"{udict} {udoc.get('type') or ''} {soldier}".lower()

        candidates: list[str] = []
        if udoc.get("card_source"):
            candidates.append(str(udoc["card_source"]).strip())
        if soldier:
            candidates.append(soldier)
        if "arquebus" in name_l or "musket" in name_l:
            candidates.extend(["arquebusiers", "hand_gunners"])
        if "grenadier" in name_l:
            candidates.extend(["hand_gunners", "arquebusiers"])
        if "cuirassier" in name_l or "reiter" in name_l or "pistol" in name_l:
            candidates.extend(["reiters", "feudal_knights"])
        if "teutonic" in name_l and "sergeant" in name_l:
            candidates.extend(["armored_sergeants", "teutonic_knights"])
        elif "sergeant" in name_l:
            candidates.extend(["armored_sergeants", "sergeant_spearmen"])
        if "spear" in name_l or uclass == "spearmen":
            candidates.extend(["sergeant_spearmen", "spear_militia", "peasant_spearmen"])
        if ucat == "cavalry" or udoc.get("mount"):
            candidates.extend(["reiters", "feudal_knights", "mounted_sergeants"])
        elif uclass == "missile":
            candidates.extend(["arquebusiers", "crossbow_militia", "peasant_archers"])
        else:
            candidates.extend(["armored_sergeants", "sergeant_spearmen", "dismounted_feudal_knights"])

        for fac in owners:
            units_dir = mod_root / "data" / "ui" / "units" / fac
            info_dir = mod_root / "data" / "ui" / "unit_info" / fac
            chosen_base: str | None = None
            for cand in candidates:
                if (units_dir / f"#{cand}.tga").is_file() and (info_dir / f"{cand}_info.tga").is_file():
                    chosen_base = cand
                    break
            if chosen_base is None and units_dir.is_dir():
                for cand in candidates:
                    if (units_dir / f"#{cand}.tga").is_file():
                        chosen_base = cand
                        break
            if chosen_base:
                u_src = units_dir / f"#{chosen_base}.tga"
                if u_src.is_file():
                    art_files[f"data/ui/units/{fac}/#{udict}.tga"] = u_src.read_bytes()
                i_src = info_dir / f"{chosen_base}_info.tga"
                if i_src.is_file():
                    art_files[f"data/ui/unit_info/{fac}/{udict}_info.tga"] = i_src.read_bytes()

