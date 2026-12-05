"""M2EX UTF-16LE i18n text builder (`zh-TW` / `en` / `ja`) with Native Endonym titles + localized detail prefixes."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

SUPPORTED_LOCALES = ("zh-TW", "en", "ja")


def decode_m2tw_text(raw: bytes) -> str:
    """Decode M2TW `data/text/*.txt` (UTF-16LE BOM or UTF-8/CP1252 fallback)."""
    for enc in ("utf-16", "utf-16-le", "utf-8-sig", "cp1252"):
        try:
            txt = raw.decode(enc)
            if "{" in txt and "}" in txt:
                return txt
        except Exception:
            continue
    return raw.decode("latin-1", errors="ignore")


def encode_m2tw_utf16le(text: str) -> bytes:
    """Encode text as strict M2TW UTF-16LE with BOM and CRLF line endings."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\r\n")
    if not normalized.endswith("\r\n"):
        normalized += "\r\n"
    return b"\xff\xfe" + normalized.encode("utf-16-le")


def resolve_unit_strings(
    *,
    dict_key: str,
    native_name: str,
    i18n_map: dict[str, dict[str, str]] | None,
    orig_name: str = "",
    orig_desc: str = "",
    orig_desc_short: str = "",
    ui_lang: str = "zh-TW",
    title_mode: str = "native",
    detail_prefix_localized_name: bool = True,
) -> dict[str, str]:
    """Build `{dict_key}`, `{dict_key}_descr`, and `{dict_key}_descr_short` respecting Native Title + i18n Detail."""
    i18n = i18n_map or {}
    loc = i18n.get(ui_lang) or i18n.get("en") or {}

    loc_name = (loc.get("name") or "").strip()
    nat = (native_name or orig_name or loc_name or dict_key).strip()

    if title_mode == "localized" and loc_name:
        title = loc_name
    else:
        # Native endonym short title prevents UI box overflow while preserving immersion
        title = nat

    raw_desc = (loc.get("desc") or orig_desc or "").strip()
    raw_short = (loc.get("short_desc") or loc.get("desc_short") or orig_desc_short or raw_desc[:140]).strip()

    # Prefix localized name at the top of detail card when title is native & differs from localized name
    if detail_prefix_localized_name and loc_name and loc_name.lower() != title.lower():
        header_tag = f"【{loc_name}】" if ui_lang in {"zh-TW", "ja"} else f"[{loc_name}] "
        if raw_desc and not raw_desc.startswith(header_tag):
            desc = f"{header_tag}\\n\\n{raw_desc}"
        elif not raw_desc:
            desc = header_tag
        else:
            desc = raw_desc
        short_desc = f"{header_tag} {raw_short}".strip() if raw_short and not raw_short.startswith(header_tag) else (raw_short or header_tag)
    else:
        desc = raw_desc or title
        short_desc = raw_short or title

    # Sanitize accidental raw newlines into M2TW `\n` escape inside values
    clean_title = title.replace("\r", " ").replace("\n", " ").strip()
    clean_desc = desc.replace("\r\n", "\\n").replace("\n", "\\n").strip()
    clean_short = short_desc.replace("\r\n", "\\n").replace("\n", "\\n").strip()

    return {
        dict_key: clean_title,
        f"{dict_key}_descr": clean_desc,
        f"{dict_key}_descr_short": clean_short,
    }


def patch_m2tw_text_file(path: Path, updates: dict[str, str]) -> int:
    """Update or append `{key}value` entries inside a M2TW UTF-16LE `data/text/*.txt` file.

    Returns the number of keys written/updated.
    """
    if not updates:
        return 0
    existing = decode_m2tw_text(path.read_bytes()) if path.is_file() else ""
    lines = existing.splitlines()
    lower_updates = {k.lower(): (k, v) for k, v in updates.items()}
    seen: set[str] = set()
    new_lines: list[str] = []

    key_re = re.compile(r"^\s*\{([^}]+)\}")
    for ln in lines:
        m = key_re.match(ln)
        if m:
            kl = m.group(1).strip().lower()
            if kl in lower_updates:
                orig_k, new_v = lower_updates[kl]
                new_lines.append(f"{{{orig_k}}}{new_v}")
                seen.add(kl)
                continue
        new_lines.append(ln)

    # Append unseen keys cleanly at the bottom
    missing = [(orig_k, new_v) for kl, (orig_k, new_v) in lower_updates.items() if kl not in seen]
    if missing:
        if new_lines and new_lines[-1].strip() != "":
            new_lines.append("")
        new_lines.append("¬ --- M2EX-Mod-Factory Generated Entries ---")
        for orig_k, new_v in missing:
            new_lines.append(f"{{{orig_k}}}{new_v}")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(encode_m2tw_utf16le("\n".join(new_lines)))
    return len(updates)
