"""Core shared contracts, CAS primitives, canonical JSON, and path utilities."""

from .canonical import canonical_json, canonical_sha256, normalize
from .cas import (
    DATA_EXTENSIONS,
    IGNORED_EXTENSIONS,
    IGNORED_FILENAMES,
    IGNORED_TOP_DIRS,
    classify_vault,
    is_derived_unit_card,
    object_path,
    sha256_file,
    should_ignore,
    store_object,
    verify_object,
)
from .contracts import (
    AssetIndexEntry,
    AtlasResult,
    CopyrightManifest,
    DiagnosticIssue,
    DiagnosticReport,
    MeshDescriptor,
    ModelDBPatch,
    normalize_rel_path,
    resolve_case_insensitive,
)

__all__ = [
    "AssetIndexEntry",
    "AtlasResult",
    "CopyrightManifest",
    "DATA_EXTENSIONS",
    "DiagnosticIssue",
    "DiagnosticReport",
    "IGNORED_EXTENSIONS",
    "IGNORED_FILENAMES",
    "IGNORED_TOP_DIRS",
    "MeshDescriptor",
    "ModelDBPatch",
    "canonical_json",
    "canonical_sha256",
    "classify_vault",
    "is_derived_unit_card",
    "normalize",
    "normalize_rel_path",
    "object_path",
    "resolve_case_insensitive",
    "sha256_file",
    "should_ignore",
    "store_object",
    "verify_object",
]
