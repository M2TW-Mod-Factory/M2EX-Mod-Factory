"""Shared data contracts and cross-platform path utilities for M2EX-Mod-Factory."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


def normalize_rel_path(rel_path: str) -> str:
    """Normalize a mod-relative path using forward slashes without leading slash."""
    cleaned = rel_path.replace("\\", "/").strip().lstrip("/")
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    return cleaned


def resolve_case_insensitive(base_dir: Path, rel_path: str) -> Path | None:
    """Resolve ``rel_path`` under ``base_dir`` safely on both Windows and case-sensitive Linux."""
    norm = normalize_rel_path(rel_path)
    if not norm:
        return base_dir if base_dir.exists() else None

    parts = [p for p in norm.split("/") if p and p != "."]
    if any(p == ".." for p in parts):
        return None

    direct = base_dir.joinpath(*parts)
    if direct.exists():
        return direct

    cur = base_dir
    if not cur.is_dir():
        return None
    for seg in parts:
        if not cur.is_dir():
            return None
        seg_low = seg.lower()
        match = next((child for child in cur.iterdir() if child.name.lower() == seg_low), None)
        if match is None:
            return None
        cur = match
    return cur


@dataclass(frozen=True)
class DiagnosticIssue:
    """Single lint or validation diagnostic."""

    rule_id: str
    severity: str  # "error" | "warning" | "info"
    source_file: str
    line_number: int | None
    message: str
    suggested_fix: str = ""


@dataclass
class DiagnosticReport:
    """Structured diagnostic output produced by ``factory.linter``."""

    target_path: str
    is_valid: bool
    issues: list[DiagnosticIssue] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "target_path": self.target_path,
            "is_valid": self.is_valid,
            "issues": [asdict(i) for i in self.issues],
        }


@dataclass(frozen=True)
class AssetIndexEntry:
    """Normalized catalog entry for static/opaque or indexed assets."""

    asset_id: str
    category: str  # "map" | "ui_image" | "audio" | "unit_part"
    sub_type: str
    sha256: str
    provenance: dict[str, Any] = field(default_factory=dict)
    bindings: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class MeshDescriptor:
    """Parsed `.mesh` geometry/rig summary contract."""

    lod_level: int
    skeleton_family: str
    submeshes: dict[str, dict[str, Any]]
    cas_storage_key: str


@dataclass(frozen=True)
class AtlasResult:
    """Output contract for texture bin-packing and UV remapping."""

    atlas_sha256: str
    atlas_format: str
    dimensions: tuple[int, int]
    uv_transforms: dict[str, dict[str, Any]]


@dataclass(frozen=True)
class ModelDBPatch:
    """Serialized `battle_models.modeldb` entry with exact length prefixes."""

    unit_name: str
    raw_block: str


@dataclass
class CopyrightManifest:
    """Copyright attribution and provenance manifest for compiled mods."""

    mod_name: str
    generated_at: str
    entries: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": "m2ex-copyright-manifest/v1",
            "mod_name": self.mod_name,
            "generated_at": self.generated_at,
            "total_entries": len(self.entries),
            "entries": self.entries,
        }

    def to_markdown(self) -> str:
        lines = [
            f"# Copyright Manifest — `{self.mod_name}`",
            "",
            f"- **Generated At**: {self.generated_at}",
            f"- **Total Tracked Assets**: {len(self.entries)}",
            "",
            "| SHA-256 | Source Tier | Copyright Status | Observed In Mods | Imported File | Credits / Attribution |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for entry in self.entries:
            sha_short = str(entry.get("sha256", ""))[:16]
            tier = entry.get("source_tier", "unknown")
            status = entry.get("copyright_status", "unknown")
            mods = ", ".join(entry.get("observed_in_mods") or []) or "-"
            fname = entry.get("imported_mod_filename") or "-"
            credits = entry.get("mod_declared_credits") or entry.get("attribution") or "-"
            lines.append(f"| `{sha_short}...` | `{tier}` | `{status}` | {mods} | `{fname}` | {credits} |")
        if not self.entries:
            lines.append("| - | - | - | - | - | No SHA-256 asset references recorded. |")
        lines.append("")
        return "\n".join(lines)
