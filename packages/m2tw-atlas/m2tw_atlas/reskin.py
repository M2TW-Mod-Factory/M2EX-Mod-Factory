"""M2TW `.texture` <-> `.png` converter, `ug0/ug1/ug2` armour-upgrade reskinner, heraldry UV compositor, and TGA card maker."""

from __future__ import annotations

import io
import json
import re
import struct
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_modeldb.modeldb import parse_modeldb_text
from m2tw_indexer.reconstruct import load_mod_index

# Verified default 48-byte M2TW `.texture` wrapper prefix (int[0]=1, int[1]=48, int[10]=3, int[11]=width)
DEFAULT_M2TW_TEX_HEADER = struct.pack(
    "<12I",
    1,
    48,
    0,
    7562340,
    1237572,
    51536536,
    1235648,
    576,
    0,
    2084197989,
    3,
    1024,
)


def _require_pil():
    from PIL import Image, ImageChops, ImageEnhance, ImageOps

    return Image, ImageChops, ImageEnhance, ImageOps


def parse_hex_color(hex_str: str | None) -> tuple[int, int, int] | None:
    if not hex_str:
        return None
    s = hex_str.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        return None
    try:
        return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))
    except ValueError:
        return None


def decode_texture_bytes(raw: bytes) -> tuple[Any, bytes | None]:
    """Decode M2TW `.texture`, `.dds`, `.tga`, or `.png` bytes into `(PIL.Image RGBA, header_48_or_None)`."""
    Image, _, _, _ = _require_pil()
    dds_idx = raw.find(b"DDS ")
    if dds_idx != -1 and dds_idx <= 128:
        hdr = raw[:dds_idx] if dds_idx > 0 else None
        im = Image.open(io.BytesIO(raw[dds_idx:])).convert("RGBA")
        return im, hdr
    im = Image.open(io.BytesIO(raw)).convert("RGBA")
    return im, None


def encode_image_to_m2tw_texture(img: Any, *, header_48: bytes | None = None) -> bytes:
    """Encode a PIL Image into a valid M2TW `.texture` (48-byte M2TW wrapper + DDS payload)."""
    rgba = img.convert("RGBA")
    buf = io.BytesIO()
    rgba.save(buf, format="DDS")
    dds_bytes = buf.getvalue()

    if header_48 and len(header_48) == 48:
        ints = list(struct.unpack("<12I", header_48))
        ints[11] = int(rgba.width)
        hdr = struct.pack("<12I", *ints)
    else:
        ints = list(struct.unpack("<12I", DEFAULT_M2TW_TEX_HEADER))
        ints[11] = int(rgba.width)
        hdr = struct.pack("<12I", *ints)
    return hdr + dds_bytes


def extract_texture_to_png(src_texture: Path | str, out_png: Path | str) -> dict[str, Any]:
    """Convert a M2TW `.texture` or `.dds` file to an editable `.png` (preserving 48-byte header sidecar)."""
    src = Path(src_texture)
    dst = Path(out_png)
    im, hdr = decode_texture_bytes(src.read_bytes())
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, format="PNG")
    if hdr:
        dst.with_suffix(".m2tex_hdr.bin").write_bytes(hdr)
    return {"source": str(src), "output_png": str(dst), "width": im.width, "height": im.height, "had_m2_header": bool(hdr)}


def pack_png_to_texture(
    src_png: Path | str,
    out_texture: Path | str,
    *,
    template_texture: Path | str | None = None,
) -> dict[str, Any]:
    """Pack an edited `.png` back into a M2TW `.texture` ready for battle_models.modeldb."""
    Image, _, _, _ = _require_pil()
    src = Path(src_png)
    dst = Path(out_texture)
    im = Image.open(src).convert("RGBA")

    hdr: bytes | None = None
    sidecar = src.with_suffix(".m2tex_hdr.bin")
    if template_texture and Path(template_texture).is_file():
        raw = Path(template_texture).read_bytes()
        idx = raw.find(b"DDS ")
        if idx == 48:
            hdr = raw[:48]
    elif sidecar.is_file():
        hdr = sidecar.read_bytes()

    tex_bytes = encode_image_to_m2tw_texture(im, header_48=hdr)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(tex_bytes)
    return {"source_png": str(src), "output_texture": str(dst), "width": im.width, "height": im.height, "bytes": len(tex_bytes)}


def apply_reskin_style(
    img: Any,
    *,
    tier: str = "ug1",
    tint_hex: str | None = None,
    tint_strength: float = 0.25,
    heraldry_img: Any | None = None,
    heraldry_box: tuple[float, float, float, float] | None = None,
) -> Any:
    """Create a colour-graded / armour-upgrade (`ug0`/`ug1`/`ug2`) reskin variant while preserving fabric & armor folds.

    - `ug0`: Weathered iron / matte subdued starter mail & tunic
    - `ug1`: Polished steel + faction primary colour wash
    - `ug2`: Royal gilded / gleaming plate trim + deeper contrast + crisp heraldry
    """
    Image, ImageChops, ImageEnhance, _ = _require_pil()
    base = img.convert("RGBA")
    r, g, b, alpha = base.split()
    rgb = Image.merge("RGB", (r, g, b))

    t = tier.lower()
    if t == "ug0":
        rgb = ImageEnhance.Color(rgb).enhance(0.68)
        rgb = ImageEnhance.Brightness(rgb).enhance(0.86)
        rgb = ImageEnhance.Contrast(rgb).enhance(1.08)
    elif t == "ug1":
        rgb = ImageEnhance.Brightness(rgb).enhance(1.04)
        rgb = ImageEnhance.Contrast(rgb).enhance(1.10)
        rgb = ImageEnhance.Sharpness(rgb).enhance(1.15)
    elif t == "ug2":
        # Rich royal plate look: crisp contrast + subtle warm golden sheen in highlights
        rgb = ImageEnhance.Brightness(rgb).enhance(1.10)
        rgb = ImageEnhance.Contrast(rgb).enhance(1.22)
        rgb = ImageEnhance.Sharpness(rgb).enhance(1.25)
        gold_wash = Image.new("RGB", rgb.size, (238, 198, 92))
        rgb = Image.blend(rgb, ImageChops.soft_light(rgb, gold_wash), 0.28)

    # Apply optional faction tint via soft-light blend so shading, rivets, and cloth folds remain intact
    tint_rgb = parse_hex_color(tint_hex)
    if tint_rgb and tint_strength > 0:
        strength = max(0.0, min(0.85, float(tint_strength)))
        if t == "ug0":
            strength *= 0.45
        elif t == "ug2":
            strength = min(0.85, strength * 1.15)
        tint_layer = Image.new("RGB", rgb.size, tint_rgb)
        blended = ImageChops.soft_light(rgb, tint_layer)
        rgb = Image.blend(rgb, blended, strength)

    out = rgb.convert("RGBA")
    out.putalpha(alpha)

    # Optional heraldry / coat-of-arms UV compositing (box in normalized 0..1 coordinates: x, y, w, h)
    if heraldry_img is not None:
        bx, by, bw, bh = heraldry_box or (0.05, 0.05, 0.25, 0.25)
        pw = max(16, int(out.width * bw))
        ph = max(16, int(out.height * bh))
        px = max(0, min(out.width - pw, int(out.width * bx)))
        py = max(0, min(out.height - ph, int(out.height * by)))
        emblem = heraldry_img.convert("RGBA").resize((pw, ph), Image.Resampling.LANCZOS)
        # Multiply emblem lightly with underlying surface texture so shield scratches/folds bleed through
        crop_bg = out.crop((px, py, px + pw, py + ph))
        mult = ImageChops.multiply(crop_bg.convert("RGB"), emblem.convert("RGB")).convert("RGBA")
        # Blend 75% crisp emblem + 25% textured multiply for natural painted-on-shield realism
        painted = Image.blend(emblem, mult, 0.28)
        painted.putalpha(emblem.getchannel("A"))
        out.alpha_composite(painted, (px, py))

    return out


def clone_modeldb_block_for_reskin(
    template_block: str,
    old_model_name: str,
    new_model_name: str,
    old_tex_rel: str,
    new_tex_rel: str,
) -> str:
    """Clone a `battle_models.modeldb` block with updated length-prefixed model name & diffuse texture path."""
    lines = template_block.splitlines()
    if not lines:
        return template_block
    # Replace header `<len> <old_model_name>` with `<new_len> <new_model_name>`
    lines[0] = f"{len(new_model_name)} {new_model_name}"
    out_lines = [lines[0]]
    old_norm = old_tex_rel.lower().removeprefix("data/")
    new_norm = new_tex_rel.removeprefix("data/")
    for ln in lines[1:]:
        if old_norm in ln.lower():
            # Replace `<old_len> <old_path>` token preserving trailing numbers
            m = re.match(r"^(\s*)(\d+)(\s+)(\S+)(.*)$", ln)
            if m and m.group(4).lower().removeprefix("data/") == old_norm:
                out_lines.append(f"{m.group(1)}{len(new_norm)}{m.group(3)}{new_norm}{m.group(5)}")
                continue
        out_lines.append(ln)
    return "\n".join(out_lines)


def generate_ug_reskin_bundle(
    src_texture_bytes: bytes,
    out_dir: Path | str,
    base_name: str,
    *,
    tint_hex: str | None = "#1d3557",
    tint_strength: float = 0.30,
    heraldry_path: Path | str | None = None,
    heraldry_box: tuple[float, float, float, float] | None = None,
    write_png_previews: bool = True,
) -> dict[str, Any]:
    """Generate `ug0`, `ug1`, and `ug2` M2TW `.texture` variants (plus optional PNG previews) from one base texture."""
    Image, _, _, _ = _require_pil()
    base_img, hdr = decode_texture_bytes(src_texture_bytes)
    heraldry_im = Image.open(heraldry_path).convert("RGBA") if heraldry_path and Path(heraldry_path).is_file() else None

    out_root = Path(out_dir)
    out_root.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-zA-Z0-9_]+", "_", base_name).strip("_").lower() or "reskin"

    variants: list[dict[str, Any]] = []
    for tier in ("ug0", "ug1", "ug2"):
        styled = apply_reskin_style(
            base_img,
            tier=tier,
            tint_hex=tint_hex,
            tint_strength=tint_strength,
            heraldry_img=heraldry_im if tier in {"ug1", "ug2"} else None,
            heraldry_box=heraldry_box,
        )
        tex_path = out_root / f"{slug}_{tier}.texture"
        tex_bytes = encode_image_to_m2tw_texture(styled, header_48=hdr)
        tex_path.write_bytes(tex_bytes)
        rec: dict[str, Any] = {
            "tier": tier,
            "texture_path": str(tex_path),
            "width": styled.width,
            "height": styled.height,
            "bytes": len(tex_bytes),
        }
        if write_png_previews:
            png_path = out_root / f"{slug}_{tier}_preview.png"
            prev = styled.copy()
            prev.thumbnail((512, 512), Image.Resampling.LANCZOS)
            prev.save(png_path, format="PNG")
            rec["preview_png"] = str(png_path)
        variants.append(rec)

    return {
        "base_name": slug,
        "tint_hex": tint_hex,
        "armour_ug_models_hint": [f"{slug}_ug0", f"{slug}_ug1", f"{slug}_ug2"],
        "variants": variants,
    }


def make_tga_unit_card(src_image: Path | str, out_tga: Path | str, *, size: tuple[int, int] = (160, 210)) -> dict[str, Any]:
    """Convert any PNG/JPG/artwork into an M2EX-ready 32-bit RGBA `.tga` unit card (`#<dict>.tga`)."""
    Image, _, _, ImageOps = _require_pil()
    src = Path(src_image)
    dst = Path(out_tga)
    im = Image.open(src).convert("RGBA")
    fitted = ImageOps.contain(im, size, Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", size, (0, 0, 0, 0))
    canvas.alpha_composite(fitted, ((size[0] - fitted.width) // 2, (size[1] - fitted.height) // 2))
    dst.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dst, format="TGA")
    return {"output_tga": str(dst), "width": size[0], "height": size[1]}


def list_unit_textures_from_cas(unit_id: str, config: FactoryConfig) -> dict[str, Any]:
    """Return CAS SHA-256s of all diffuse & normal `.texture` files belonging to a catalog unit."""
    cat_path = config.catalog_dir / "units_catalog.json"
    if not cat_path.is_file():
        raise FileNotFoundError("units_catalog.json not found")
    units = json.loads(cat_path.read_text(encoding="utf-8")).get("units", {})
    u = units.get(unit_id)
    if not u:
        raise KeyError(f"Unit '{unit_id}' not found in catalog")

    idx = load_mod_index(u["source_mod"], config)
    files = idx.get("files", {})
    files_lower = {k.lower(): (k, v) for k, v in files.items()}

    mdb_hit = files_lower.get("data/unit_models/battle_models.modeldb")
    if not mdb_hit:
        return {"unit_id": unit_id, "textures": []}
    _, mdb_meta = mdb_hit
    mdb_p = object_path(config.data_objects_dir, mdb_meta["sha256"])
    mdb_models = parse_modeldb_text(mdb_p.read_text(encoding="latin-1", errors="ignore")) if mdb_p.is_file() else {}

    model_keys = u.get("armour_models") or ([u["soldier_model"]] if u.get("soldier_model") else [])
    seen: set[str] = set()
    tex_list: list[dict[str, Any]] = []
    for mk in model_keys:
        entry = mdb_models.get(mk.lower())
        if not entry:
            continue
        for kind, rels in (("diffuse", entry.get("textures", [])), ("normal", entry.get("normals", []))):
            for rel_no_data in rels:
                rel_low = rel_no_data.lower() if rel_no_data.lower().startswith("data/") else f"data/{rel_no_data.lower()}"
                hit = files_lower.get(rel_low)
                if not hit:
                    continue
                orig_rel, meta = hit
                sha = meta["sha256"]
                if sha in seen:
                    continue
                seen.add(sha)
                tex_list.append({
                    "model_key": mk,
                    "kind": kind,
                    "rel_path": orig_rel,
                    "sha256": sha,
                    "size_kb": round(meta["size"] / 1024, 1),
                })

    tex_list.sort(key=lambda x: (0 if x["kind"] == "diffuse" else 1, 1 if ("_att" in x["rel_path"].lower() or "attach" in x["rel_path"].lower()) else 0, x["rel_path"].lower()))
    return {"unit_id": unit_id, "source_mod": u["source_mod"], "textures": tex_list}


def flood_recolor_texture_bytes(
    raw_bytes: bytes,
    *,
    seed_x: int,
    seed_y: int,
    target_color: str | tuple[int, int, int],
    tolerance: int = 28,
    contiguous: bool = True,
    preserve_shading: bool = True,
) -> dict[str, Any]:
    """MS-Paint-style flood-fill (or global) color replacement on a `.texture`/image with shading & alpha preserved."""
    from collections import deque
    import io

    Image = _require_pil()[0]
    rgb = parse_hex_color(target_color) if isinstance(target_color, str) else tuple(int(c) for c in target_color[:3])
    if rgb is None:
        raise ValueError(f"Invalid target_color: {target_color!r}")
    tr, tg, tb = rgb

    im, hdr48 = decode_texture_bytes(raw_bytes)
    rgba = im.convert("RGBA")
    w, h = rgba.size
    sx = max(0, min(w - 1, int(seed_x)))
    sy = max(0, min(h - 1, int(seed_y)))

    px = list(rgba.get_flattened_data() if hasattr(rgba, "get_flattened_data") else rgba.getdata())
    sr, sg, sb, _ = px[sy * w + sx]
    tol = max(0, min(255, int(tolerance)))
    # Scale tolerance across 3 channels (Euclidean RGB distance)
    tol_sq = (tol * tol) * 3

    def _matches(idx: int) -> bool:
        r, g, b, a = px[idx]
        if a == 0:
            return False
        dr, dg, db = r - sr, g - sg, b - sb
        return (dr * dr + dg * dg + db * db) <= tol_sq

    matched_indices: list[int] = []
    if contiguous:
        visited = bytearray(w * h)
        q: deque[tuple[int, int]] = deque([(sx, sy)])
        visited[sy * w + sx] = 1
        while q:
            cx, cy = q.popleft()
            idx = cy * w + cx
            if not _matches(idx):
                continue
            matched_indices.append(idx)
            for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                if 0 <= nx < w and 0 <= ny < h:
                    nidx = ny * w + nx
                    if not visited[nidx]:
                        visited[nidx] = 1
                        q.append((nx, ny))
    else:
        for idx in range(w * h):
            if _matches(idx):
                matched_indices.append(idx)

    if matched_indices:
        if preserve_shading:
            lums = [0.299 * px[i][0] + 0.587 * px[i][1] + 0.114 * px[i][2] for i in matched_indices]
            mean_lum = max(12.0, sum(lums) / len(lums))
            for idx, lum in zip(matched_indices, lums):
                scale = max(0.25, min(1.85, lum / mean_lum))
                _, _, _, a = px[idx]
                px[idx] = (
                    max(0, min(255, int(tr * scale))),
                    max(0, min(255, int(tg * scale))),
                    max(0, min(255, int(tb * scale))),
                    a,
                )
        else:
            for idx in matched_indices:
                _, _, _, a = px[idx]
                px[idx] = (tr, tg, tb, a)

    out_im = Image.new("RGBA", (w, h))
    out_im.putdata(px)
    png_buf = io.BytesIO()
    out_im.save(png_buf, format="PNG")
    tex_bytes = encode_image_to_m2tw_texture(out_im, header_48=hdr48)
    return {
        "width": w,
        "height": h,
        "pixels_changed": len(matched_indices),
        "png_bytes": png_buf.getvalue(),
        "texture_bytes": tex_bytes,
    }


def stamp_emblem_on_texture_bytes(
    raw_bytes: bytes,
    emblem_bytes: bytes,
    *,
    x: int = 0,
    y: int = 0,
    width: int = 0,
    height: int = 0,
    opacity: float = 0.95,
    blend_shading: bool = True,
    rotate_deg: float = 0.0,
    flip_x: bool = False,
    flip_y: bool = False,
) -> dict[str, Any]:
    """Composite a faction emblem/crest onto a `.texture`/image with optional flip, rotation & shading blend."""
    import io

    Image = _require_pil()[0]
    base_im, hdr48 = decode_texture_bytes(raw_bytes)
    base_rgba = base_im.convert("RGBA")
    bw, bh = base_rgba.size

    emb = Image.open(io.BytesIO(emblem_bytes)).convert("RGBA")
    if flip_x:
        emb = emb.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if flip_y:
        emb = emb.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    rot = float(rotate_deg or 0.0)
    if rot % 360.0 != 0.0:
        # Negate angle so positive rotate_deg matches clockwise CSS/Canvas rotation.
        emb = emb.rotate(-rot, resample=Image.Resampling.BICUBIC, expand=True)

    tw = int(width) if int(width) > 0 else max(16, bw // 4)
    th = int(height) if int(height) > 0 else max(16, int(round(emb.height * (tw / max(1, emb.width)))))
    emb = emb.resize((tw, th), Image.Resampling.LANCZOS)

    op = max(0.0, min(1.0, float(opacity)))
    px_x = max(0, min(bw - 1, int(x)))
    px_y = max(0, min(bh - 1, int(y)))

    out_im = base_rgba.copy()
    base_px = out_im.load()
    emb_px = emb.load()
    for ey in range(th):
        dy = px_y + ey
        if dy >= bh:
            break
        for ex in range(tw):
            dx = px_x + ex
            if dx >= bw:
                break
            er, eg, eb, ea = emb_px[ex, ey]
            if ea == 0:
                continue
            br, bg, bb, ba = base_px[dx, dy]
            if ba == 0:
                continue
            alpha = (ea / 255.0) * op
            if blend_shading:
                luma = (0.299 * br + 0.587 * bg + 0.114 * bb) / 255.0
                shade = max(0.35, min(1.25, luma * 1.35))
                er_s = min(255, int(er * shade))
                eg_s = min(255, int(eg * shade))
                eb_s = min(255, int(eb * shade))
            else:
                er_s, eg_s, eb_s = er, eg, eb
            nr = max(0, min(255, int(br * (1.0 - alpha) + er_s * alpha)))
            ng = max(0, min(255, int(bg * (1.0 - alpha) + eg_s * alpha)))
            nb = max(0, min(255, int(bb * (1.0 - alpha) + eb_s * alpha)))
            base_px[dx, dy] = (nr, ng, nb, ba)

    png_buf = io.BytesIO()
    out_im.save(png_buf, format="PNG")
    tex_bytes = encode_image_to_m2tw_texture(out_im, header_48=hdr48)
    return {
        "width": bw,
        "height": bh,
        "emblem_box": [px_x, px_y, tw, th],
        "png_bytes": png_buf.getvalue(),
        "texture_bytes": tex_bytes,
    }
