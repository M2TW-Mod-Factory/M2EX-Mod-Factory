"""Atomic M2TW/M2EX `.texture` binary header validator.

Checks that every `.texture` file starts with a valid 48-byte container header
followed by a verbatim DDS image at offset `0x30` (`b"DDS "`, `dwSize == 124`,
positive `dwHeight` / `dwWidth`). Catches corrupt DDS magic headers before export.
"""

from __future__ import annotations

import struct
from pathlib import Path

from m2tw_core.contracts import DiagnosticIssue

TEXTURE_HEADER_LEN = 48
DDS_HEADER_LEN = 128


def validate_texture_bytes(
    raw: bytes,
    *,
    source_file: str = "<memory>",
) -> list[DiagnosticIssue]:
    """Validate a single M2TW `.texture` binary buffer."""
    issues: list[DiagnosticIssue] = []
    if len(raw) < TEXTURE_HEADER_LEN + DDS_HEADER_LEN:
        issues.append(
            DiagnosticIssue(
                severity="error",
                rule_id="texture.truncated",
                message=f"Texture too small ({len(raw)} bytes; expected >= {TEXTURE_HEADER_LEN + DDS_HEADER_LEN}).",
                source_file=source_file,
                line_number=None,
            )
        )
        return issues

    magic = raw[TEXTURE_HEADER_LEN : TEXTURE_HEADER_LEN + 4]
    if magic != b"DDS ":
        issues.append(
            DiagnosticIssue(
                severity="error",
                rule_id="texture.bad_dds_magic",
                message=f"Offset 0x30 is {magic!r}, expected b'DDS '.",
                source_file=source_file,
                line_number=None,
            )
        )
        return issues

    dw_size = struct.unpack_from("<I", raw, TEXTURE_HEADER_LEN + 4)[0]
    if dw_size != 124:
        issues.append(
            DiagnosticIssue(
                severity="error",
                rule_id="texture.bad_dds_header",
                message=f"DDS dwSize at 0x34 is {dw_size}, expected 124.",
                source_file=source_file,
                line_number=None,
            )
        )
        return issues

    dw_height, dw_width = struct.unpack_from("<II", raw, TEXTURE_HEADER_LEN + 12)
    if dw_height == 0 or dw_width == 0:
        issues.append(
            DiagnosticIssue(
                severity="error",
                rule_id="texture.bad_dimensions",
                message=f"Invalid DDS dimensions {dw_width}x{dw_height}.",
                source_file=source_file,
                line_number=None,
            )
        )
    return issues


def lint_texture_dir(mod_dir: Path | str) -> list[DiagnosticIssue]:
    """Scan all `data/**/*.texture` files inside `mod_dir` and return header errors."""
    root = Path(mod_dir)
    data_dir = root / "data"
    if not data_dir.is_dir():
        return []
    issues: list[DiagnosticIssue] = []
    for path in sorted(data_dir.rglob("*.texture")):
        rel = path.relative_to(root).as_posix()
        issues.extend(validate_texture_bytes(path.read_bytes(), source_file=rel))
    return issues
