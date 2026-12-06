"""
Decompile .sd (M2, v6) and .rsd (RTW, v2-v5) binary sprite definition files
into v7 .sd.xml format.

Modes:
    xml-only (default):
        python sd_decompile.py <input.sd|input.rsd> <output_dir>
        python sd_decompile.py --batch-m2 <m2data_root> <output_root>
        python sd_decompile.py --batch-rtw <rtwdata_root> <output_root>

    extract (also rips individual sprite TGAs from atlas pages):
        python sd_decompile.py --extract <input.sd|input.rsd> <tga_search_dir> <output_dir>
"""

import struct
import sys
import os


def read_card32(f):
    data = f.read(4)
    if len(data) < 4:
        raise EOFError("Unexpected end of file")
    return struct.unpack('<I', data)[0]


def read_card16(f):
    data = f.read(2)
    if len(data) < 2:
        raise EOFError("Unexpected end of file")
    return struct.unpack('<H', data)[0]


def read_card8(f):
    data = f.read(1)
    if len(data) < 1:
        raise EOFError("Unexpected end of file")
    return struct.unpack('<B', data)[0]


def read_pascal_string(f):
    length = read_card32(f)
    data = f.read(length)
    if len(data) < length:
        raise EOFError("Unexpected end of file")
    return data.decode('ascii', errors='replace')


def skip_collision_map(f):
    """Skip TEMPLATE_FREE_BIT_ARRAY: card32 size_in_bytes, then that many bytes."""
    size = read_card32(f)
    f.seek(size, 1)


def read_sprite_descriptor_v3plus(f):
    """Read UI_SPRITE_DESCRIPTOR struct (v3+): 16 bytes."""
    data = f.read(16)
    if len(data) < 16:
        raise EOFError("Unexpected end of file")
    tex_handle, left, right, top, bot = struct.unpack_from('<5H', data, 0)
    alpha, is_cursor = struct.unpack_from('<2B', data, 10)
    x_offset, y_offset = struct.unpack_from('<2H', data, 12)
    return {
        'tex_handle': tex_handle,
        'left': left,
        'right': right,
        'top': top,
        'bot': bot,
        'alpha': bool(alpha),
        'is_cursor': bool(is_cursor),
        'x_offset': x_offset,
        'y_offset': y_offset,
    }


def read_sprite_descriptor_v2(f):
    """Read old format sprite (v1-v2): card32 fields, no cursor."""
    tex_handle = read_card32(f)
    left = read_card32(f)
    right = read_card32(f)
    top = read_card32(f)
    bot = read_card32(f)
    alpha = read_card32(f)
    return {
        'tex_handle': tex_handle,
        'left': left,
        'right': right,
        'top': top,
        'bot': bot,
        'alpha': bool(alpha),
        'is_cursor': False,
        'x_offset': 0,
        'y_offset': 0,
    }


def parse_sd_v6(f):
    """Parse M2 .sd file (version 6)."""
    version = read_card32(f)
    if version != 6:
        raise ValueError(f"Expected .sd version 6, got {version}")

    num_tex_pages = read_card32(f)
    num_sprites = read_card32(f)

    tex_pages = []
    for _ in range(num_tex_pages):
        rel_path = read_pascal_string(f)
        force32bit = read_card8(f)
        width = read_card32(f)
        height = read_card32(f)
        skip_collision_map(f)  # collision map — regenerated at runtime
        tex_pages.append({
            'file': rel_path,
            'width': width,
            'height': height,
            'force32bit': bool(force32bit),
        })

    sprites = []
    for _ in range(num_sprites):
        name = read_pascal_string(f)
        desc = read_sprite_descriptor_v3plus(f)
        desc['name'] = name
        sprites.append(desc)

    return version, tex_pages, sprites


def parse_rsd_v5(f):
    """Parse RTW .rsd file (version 2-5)."""
    version = read_card32(f)
    if version < 2 or version > 5:
        raise ValueError(f"Expected .rsd version 2-5, got {version}")

    num_tex_pages = read_card32(f)
    num_sprites = read_card32(f)

    # v2+: enumeration name — skip
    if version >= 2:
        read_pascal_string(f)

    tex_pages = []
    for _ in range(num_tex_pages):
        # absolute path — skip
        read_pascal_string(f)
        # relative path — keep
        rel_path = read_pascal_string(f)
        force32bit = False
        width, height = 0, 0
        if version >= 4:
            force32bit = bool(read_card8(f))
        if version >= 2:
            width = read_card32(f)
            height = read_card32(f)
        if version >= 5:
            skip_collision_map(f)
        tex_pages.append({
            'file': rel_path,
            'width': width,
            'height': height,
            'force32bit': force32bit,
        })

    sprites = []
    for _ in range(num_sprites):
        name = read_pascal_string(f)
        if version >= 3:
            desc = read_sprite_descriptor_v3plus(f)
        else:
            desc = read_sprite_descriptor_v2(f)
        desc['name'] = name
        sprites.append(desc)

    return version, tex_pages, sprites


def find_tga(tga_search_dirs, rel_path):
    """Find a TGA file across multiple search directories."""
    for search_dir in tga_search_dirs:
        candidate = os.path.join(search_dir, rel_path)
        if os.path.isfile(candidate):
            return candidate
    return None


def extract_sprite(atlas_img, sprite):
    """Extract a sprite region from an atlas image."""
    left = sprite['left']
    top = sprite['top']
    right = sprite['right'] + 1  # inclusive -> exclusive
    bot = sprite['bot'] + 1
    return atlas_img.crop((left, top, right, bot))


def xml_escape(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def write_v7_xml_loose(output_path, sprites_dir_name, tex_pages, sprites, extracted):
    """Write a v7 .sd.xml file with loose file entries (for --extract mode)."""
    lines = ['<sprite_definitions version="7">']

    for sprite in sprites:
        name = sprite['name']
        w = sprite['right'] - sprite['left'] + 1
        h = sprite['bot'] - sprite['top'] + 1

        filename = f"{sprites_dir_name}/{name}.tga"

        attrs = f'name="{xml_escape(name)}" file="{xml_escape(filename)}" w="{w}" h="{h}"'
        attrs += f' alpha="{1 if sprite["alpha"] else 0}"'
        if sprite['is_cursor']:
            attrs += f' cursor="1" hotspot_x="{sprite["x_offset"]}" hotspot_y="{sprite["y_offset"]}"'

        lines.append(f'  <sprite {attrs}/>')

    lines.append('</sprite_definitions>')
    lines.append('')

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def write_v7_xml_spritesheet(output_path, tex_pages, sprites):
    """Write a v7 .sd.xml file with spritesheet entries (references existing atlas TGAs)."""
    # Group sprites by page
    pages = {}
    for sprite in sprites:
        page_idx = sprite['tex_handle']
        if page_idx not in pages:
            pages[page_idx] = []
        pages[page_idx].append(sprite)

    lines = ['<sprite_definitions version="7">']

    for page_idx in sorted(pages.keys()):
        page = tex_pages[page_idx]
        lines.append(f'  <page file="{xml_escape(page["file"])}" w="{page["width"]}" h="{page["height"]}">')

        for sprite in pages[page_idx]:
            name = sprite['name']
            x = sprite['left']
            y = sprite['top']
            w = sprite['right'] - sprite['left'] + 1
            h = sprite['bot'] - sprite['top'] + 1

            attrs = f'name="{xml_escape(name)}" x="{x}" y="{y}" w="{w}" h="{h}"'
            attrs += f' alpha="{1 if sprite["alpha"] else 0}"'
            if sprite['is_cursor']:
                attrs += f' cursor="1" hotspot_x="{sprite["x_offset"]}" hotspot_y="{sprite["y_offset"]}"'

            lines.append(f'    <sprite {attrs}/>')

        lines.append('  </page>')

    lines.append('</sprite_definitions>')
    lines.append('')

    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def parse_file(input_file):
    """Parse a .sd or .rsd file, return (version, tex_pages, sprites)."""
    ext = os.path.splitext(input_file)[1].lower()
    with open(input_file, 'rb') as f:
        if ext == '.sd':
            return parse_sd_v6(f)
        elif ext == '.rsd':
            return parse_rsd_v5(f)
        else:
            raise ValueError(f"Unknown extension: {ext}")


def decompile_file(input_file, output_dir):
    """Decompile a single .sd/.rsd to v7 spritesheet XML."""
    basename = os.path.splitext(os.path.basename(input_file))[0]

    print(f"Parsing {input_file}...")
    version, tex_pages, sprites = parse_file(input_file)

    print(f"  Version: {version}, {len(tex_pages)} pages, {len(sprites)} sprites")
    for i, page in enumerate(tex_pages):
        print(f"  Page {i}: {page['file']} ({page['width']}x{page['height']})")

    xml_path = os.path.join(output_dir, f"{basename}.sd.xml")
    write_v7_xml_spritesheet(xml_path, tex_pages, sprites)
    print(f"  Wrote {xml_path}")


def decompile_extract(input_file, tga_search_dir, output_dir):
    """Decompile + extract individual sprite TGAs from atlas pages."""
    try:
        from PIL import Image
    except ImportError:
        print("Pillow is required for --extract: pip install Pillow")
        sys.exit(1)

    tga_search_dirs = [d.strip() for d in tga_search_dir.split(';') if d.strip()]
    basename = os.path.splitext(os.path.basename(input_file))[0]

    print(f"Parsing {input_file}...")
    version, tex_pages, sprites = parse_file(input_file)

    print(f"  Version: {version}, {len(tex_pages)} pages, {len(sprites)} sprites")
    for i, page in enumerate(tex_pages):
        print(f"  Page {i}: {page['file']} ({page['width']}x{page['height']})")

    # Load atlas TGAs
    atlas_images = {}
    for i, page in enumerate(tex_pages):
        tga_path = find_tga(tga_search_dirs, page['file'])
        if tga_path:
            print(f"  Loading atlas TGA: {tga_path}")
            atlas_images[i] = Image.open(tga_path)
        else:
            print(f"  WARNING: Could not find TGA for page {i}: {page['file']}")
            print(f"    Searched in: {tga_search_dirs}")

    # Create output directories
    sprites_dir_name = f"{basename}_sprites"
    sprites_dir = os.path.join(output_dir, sprites_dir_name)
    os.makedirs(sprites_dir, exist_ok=True)

    # Extract individual sprite TGAs
    extracted = {}
    for sprite in sprites:
        name = sprite['name']
        page_idx = sprite['tex_handle']
        if page_idx not in atlas_images:
            print(f"  WARNING: Sprite '{name}' references missing page {page_idx}, skipping")
            continue
        sprite_img = extract_sprite(atlas_images[page_idx], sprite)
        out_path = os.path.join(sprites_dir, f"{name}.tga")
        sprite_img.save(out_path)
        extracted[name] = out_path

    print(f"  Extracted {len(extracted)} sprites to {sprites_dir}")

    xml_path = os.path.join(output_dir, f"{basename}.sd.xml")
    write_v7_xml_loose(xml_path, sprites_dir_name, tex_pages, sprites, extracted)
    print(f"  Wrote {xml_path}")


def batch_m2(m2data_root, output_root):
    """Batch decompile all M2 .sd files (vanilla + Kingdoms)."""
    jobs = [("data/ui", "data/ui")]
    for mod in ["americas", "british_isles", "crusades", "teutonic"]:
        jobs.append((f"mods/{mod}/data/ui", f"mods/{mod}/data/ui"))

    for src_rel, dst_rel in jobs:
        src_dir = os.path.join(m2data_root, src_rel)
        dst_dir = os.path.join(output_root, dst_rel)
        if not os.path.isdir(src_dir):
            print(f"Skipping {src_dir} (not found)")
            continue
        for name in sorted(os.listdir(src_dir)):
            if name.endswith('.sd'):
                decompile_file(os.path.join(src_dir, name), dst_dir)


def batch_rtw(rtwdata_root, output_root):
    """Batch decompile all RTW .rsd files (vanilla + BI)."""
    jobs = [
        ("data/ui", "data/ui"),
        ("bi/data/ui", "bi/data/ui"),
    ]
    for src_rel, dst_rel in jobs:
        src_dir = os.path.join(rtwdata_root, src_rel)
        dst_dir = os.path.join(output_root, dst_rel)
        if not os.path.isdir(src_dir):
            print(f"Skipping {src_dir} (not found)")
            continue
        for name in sorted(os.listdir(src_dir)):
            if name.endswith('.rsd'):
                decompile_file(os.path.join(src_dir, name), dst_dir)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    if sys.argv[1] == '--batch-m2':
        if len(sys.argv) < 4:
            print("Usage: sd_decompile.py --batch-m2 <m2data_root> <output_root>")
            sys.exit(1)
        batch_m2(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == '--batch-rtw':
        if len(sys.argv) < 4:
            print("Usage: sd_decompile.py --batch-rtw <rtwdata_root> <output_root>")
            sys.exit(1)
        batch_rtw(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == '--extract':
        if len(sys.argv) < 5:
            print("Usage: sd_decompile.py --extract <input.sd|input.rsd> <tga_search_dir> <output_dir>")
            sys.exit(1)
        decompile_extract(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        if len(sys.argv) < 3:
            print("Usage: sd_decompile.py <input.sd|input.rsd> <output_dir>")
            sys.exit(1)
        decompile_file(sys.argv[1], sys.argv[2])

    print("\nDone.")


if __name__ == '__main__':
    main()