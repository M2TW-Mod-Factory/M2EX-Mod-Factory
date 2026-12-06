#!/usr/bin/env python3
# Decompile .strings.bin -> text

import struct, sys, re
from pathlib import Path

def parse_enum_names(header_path):
    """Extract enum entry names from a shared_text_enums.h file."""
    text = header_path.read_text(encoding='utf-8', errors='replace')
    # Find the enum body between the opening { and SHARED_TEXT_COUNT (or similar _COUNT)
    # We look for lines that are just an identifier followed by a comma
    names = []
    in_enum = False
    for line in text.splitlines():
        stripped = line.strip()
        # Skip comments and blank lines
        if stripped.startswith('//') or stripped.startswith('/*') or not stripped:
            continue
        if stripped.startswith('enum '):
            in_enum = True
            continue
        if in_enum:
            if stripped == '{':
                continue
            # End of enum — match only the final count sentinel (e.g. SHARED_TEXT_COUNT, STRAT_TEXT_COUNT)
            # Must not match identifiers that happen to contain COUNT (e.g. SMT_DIP_COUNTER_OFFER)
            if stripped.startswith('};') or re.match(r'^[A-Z_]*_TEXT_COUNT\b', stripped):
                in_enum = False
                continue
            # Extract the identifier (strip trailing comma and comments)
            m = re.match(r'^([A-Za-z_]\w*)', stripped)
            if m:
                names.append(m.group(1))
    return names

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file.strings.bin> [output.txt] [enums.h]")
        return 1

    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(str(src).replace('.strings.bin', ''))
    enum_header = Path(sys.argv[3]) if len(sys.argv) > 3 else None

    data = src.read_bytes()
    style1, style2 = struct.unpack_from('<HH', data, 0)
    n = struct.unpack_from('<I', data, 4)[0]

    off = 8
    if style1 == 2 and style2 == 2048:
        # Format 2: key-value pairs, n = number of pairs
        print(f"style 2 (tagged), {n} pairs")
        entries = []
        for _ in range(n):
            klen = struct.unpack_from('<H', data, off)[0]; off += 2
            key = data[off:off+klen*2].decode('utf-16-le'); off += klen*2
            vlen = struct.unpack_from('<H', data, off)[0]; off += 2
            val = data[off:off+vlen*2].decode('utf-16-le'); off += vlen*2
            entries.append((key, val))

    elif style1 == 1 and style2 == 2048:
        # Format 1: values only, n = total string count, need enum header for tags
        print(f"style 1 (untagged), {n} values")
        values = []
        for _ in range(n):
            slen = struct.unpack_from('<H', data, off)[0]; off += 2
            val = data[off:off+slen*2].decode('utf-16-le'); off += slen*2
            values.append(val)

        if enum_header:
            names = parse_enum_names(enum_header)
            if len(names) != len(values):
                print(f"WARNING: enum has {len(names)} entries but bin has {len(values)} values")
            entries = list(zip(names, values))
        else:
            # Fallback: use index as tag
            print("WARNING: no enum header provided, using numeric indices as tags")
            entries = [(str(i), v) for i, v in enumerate(values)]
    else:
        print(f"Unknown format: style1={style1}, style2={style2}")
        return 1

    # write out
    with open(dst, 'w', encoding='utf-16-le') as f:
        f.write('\ufeff\xac M2TW strings\n')
        for k, v in entries:
            f.write(f"{{{k}}}{v.replace(chr(10), chr(92) + 'n')}\n")

    print(f"-> {dst} ({len(entries)} entries)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
