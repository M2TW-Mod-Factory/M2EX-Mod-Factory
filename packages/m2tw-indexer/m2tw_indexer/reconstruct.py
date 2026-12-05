"""Bit-for-bit Mod Reconstruction from a Reversible Mod Index (`factory reconstruct`)."""

from __future__ import annotations

import concurrent.futures
import json
import os
import shutil
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable

from m2tw_core.cas import object_path, sha256_file
from m2tw_core.config import FactoryConfig

_M2EX_NORMALIZER: Callable[..., Any] | None = None


def register_m2ex_normalizer(fn: Callable[..., Any]) -> None:
    """Register an external L2 M2EX normalizer callback for `reconstruct_mod(..., mode='m2ex')`."""
    global _M2EX_NORMALIZER
    _M2EX_NORMALIZER = fn


@dataclass
class ReconstructReport:
    mod_id: str
    output_dir: str
    total_files: int
    written_files: int
    skipped_unchanged: int
    removed_stray_files: int
    missing_objects: list[str]
    verified_files: int
    mode: str = "raw"  # "raw" (bit-for-bit) | "m2ex" (M2EX normalized)
    m2ex_report: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def load_mod_index(mod_id: str, config: FactoryConfig) -> dict[str, Any]:
    """Load `<mod_name>@<version>.json` from m2ex-data-vault/indexes/."""
    idx_path = config.indexes_dir / f"{mod_id}.json"
    if not idx_path.is_file():
        raise FileNotFoundError(f"Mod index not found: {idx_path}")
    return json.loads(idx_path.read_text(encoding="utf-8"))


def reconstruct_mod(
    mod_id: str,
    output_dir: Path | str,
    config: FactoryConfig,
    *,
    clean_stray: bool = False,
    verify: bool = False,
    workers: int = 8,
    mode: str = "raw",
    ui_lang: str | None = None,
    post_normalize_fn: Callable[..., Any] | None = None,
) -> ReconstructReport:
    """Reconstruct a dissected mod from dual CAS vaults into output_dir.

    Modes:
      - `mode="raw"` (default): 100% bit-for-bit faithful restoration.
      - `mode="m2ex"`: Reconstructs and then applies deterministic M2EX x64 normalization
        (quarantine 32-bit EOP conflicts, patch `configuration.cfg`, fix UTF-16LE texts,
        generate `Launch_M2EX.bat` / `Build_Sound_Cache.bat`, run static validation).
    """
    idx = load_mod_index(mod_id, config)
    files_spec: dict[str, dict[str, Any]] = idx["files"]
    out = Path(output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)

    # Pre-check all CAS objects exist
    missing: list[str] = []
    work_items: list[tuple[str, Path, Path, str, int]] = []
    for rel_posix, meta in files_spec.items():
        vault = meta["vault"]
        digest = meta["sha256"]
        size = int(meta["size"])
        obj_root = config.objects_dir_for_vault(vault)
        src_obj = object_path(obj_root, digest)
        if not src_obj.is_file():
            missing.append(f"{rel_posix} ({vault}:{digest})")
            continue
        dst_file = out / Path(*rel_posix.split("/"))
        work_items.append((rel_posix, src_obj, dst_file, digest, size))

    if missing:
        return ReconstructReport(
            mod_id=mod_id,
            output_dir=str(out),
            total_files=len(files_spec),
            written_files=0,
            skipped_unchanged=0,
            removed_stray_files=0,
            missing_objects=missing[:50],
            verified_files=0,
        )

    def _restore_one(item: tuple[str, Path, Path, str, int]) -> tuple[str, bool]:
        rel_posix, src_obj, dst_file, digest, size = item
        if dst_file.is_file() and dst_file.stat().st_size == size:
            if sha256_file(dst_file) == digest:
                return ("skipped", True)
        dst_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_obj, dst_file)
        ok = True
        if verify:
            ok = sha256_file(dst_file) == digest
        return ("written", ok)

    written = 0
    skipped = 0
    verified = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for status, ok in ex.map(_restore_one, work_items):
            if status == "written":
                written += 1
            else:
                skipped += 1
            if not ok:
                raise RuntimeError(f"Post-reconstruct verification failed during restore of {mod_id}")
            if verify or status == "skipped":
                verified += 1

    # Optionally remove stray files not belonging to this index
    removed = 0
    if clean_stray:
        expected_lower = {k.lower() for k in files_spec.keys()}
        for root, _, fnames in os.walk(out):
            for fn in fnames:
                fp = Path(root) / fn
                rel = fp.relative_to(out).as_posix()
                if rel.lower() not in expected_lower:
                    fp.unlink()
                    removed += 1

    m2ex_rep_dict: dict[str, Any] | None = None
    if mode == "m2ex":
        normalizer = post_normalize_fn or _M2EX_NORMALIZER
        if normalizer is None:
            raise RuntimeError(
                "mode='m2ex' requires an injected `post_normalize_fn` callback or a registered M2EX normalizer."
            )
        m2ex_rep = normalizer(
            out,
            out.name,
            config,
            source_label=mod_id,
            ui_lang=ui_lang,
            fix_text_encoding=True,
        )
        m2ex_rep_dict = m2ex_rep.to_dict() if hasattr(m2ex_rep, "to_dict") else dict(m2ex_rep)

    return ReconstructReport(
        mod_id=mod_id,
        output_dir=str(out),
        total_files=len(files_spec),
        written_files=written,
        skipped_unchanged=skipped,
        removed_stray_files=removed,
        missing_objects=[],
        verified_files=verified if verify else len(work_items),
        mode=mode,
        m2ex_report=m2ex_rep_dict,
    )
