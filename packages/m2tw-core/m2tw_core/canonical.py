"""Canonical JSON normalisation and deterministic SHA-256 identifiers for non-file entities.

Units and assemblies have no single backing file, so their identifier is the SHA-256 of their
canonical JSON definition (see docs/13 section 5.0, rule R3). Identical definitions always yield
identical ids regardless of key order, number formatting, or Unicode composition form.
"""

from __future__ import annotations

import hashlib
import json
import math
import unicodedata
from typing import Any, Iterable


def normalize(obj: Any) -> Any:
    """Return a JSON-compatible structure with deterministic scalar formatting.

    - strings are NFC-normalised
    - floats with an integral value become ints; others are rounded to 10 significant digits
    - NaN / Infinity are rejected
    - list order is preserved (callers sort set-like lists before hashing)
    """
    if obj is None or isinstance(obj, bool):
        return obj
    if isinstance(obj, str):
        return unicodedata.normalize("NFC", obj)
    if isinstance(obj, int):
        return obj
    if isinstance(obj, float):
        if math.isnan(obj) or math.isinf(obj):
            raise ValueError("NaN/Infinity are not allowed in canonical JSON")
        if obj.is_integer():
            return int(obj)
        return float(f"{obj:.10g}")
    if isinstance(obj, dict):
        return {unicodedata.normalize("NFC", str(k)): normalize(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [normalize(v) for v in obj]
    raise TypeError(f"Unsupported type for canonical JSON: {type(obj).__name__}")


def canonical_json(obj: Any, exclude_keys: Iterable[str] = ()) -> str:
    """Serialise to canonical JSON (sorted keys, no whitespace, UTF-8 characters kept)."""
    data = obj
    excl = set(exclude_keys)
    if excl and isinstance(obj, dict):
        data = {k: v for k, v in obj.items() if k not in excl}
    return json.dumps(normalize(data), sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def canonical_sha256(obj: Any, exclude_keys: Iterable[str] = ()) -> str:
    """Return the lowercase hex SHA-256 of the canonical JSON UTF-8 bytes."""
    return hashlib.sha256(canonical_json(obj, exclude_keys).encode("utf-8")).hexdigest()
