"""Reversible Content-Addressable Mod Ingestion (`factory ingest`).

Supports 4 input types:
  1. Loose mod folder (e.g., mods/ROCSS, inbox/1648/)
  2. Archive / self-extracting .exe (via 7-Zip / innoextract static extraction)
  3. Official M2TW `.pack` directory (`--from-packs`, zero temp unpack needed)
  4. Incremental patches (`--patch-of <parent_mod_id>`) with lineage tracking
"""

from __future__ import annotations

import concurrent.futures
import hashlib
import json
import os
import shutil
import tempfile
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.archive import ARCHIVE_EXTENSIONS, auto_detect_mod_root, extract_archive
from m2tw_core.cas import (
    VaultKind,
    classify_vault,
    object_path,
    sha256_file,
    should_ignore,
    store_object,
    verify_object,
)
from m2tw_core.config import FactoryConfig
from m2tw_indexer.parsers.edu import parse_edu_file
from m2tw_modeldb.modeldb import parse_modeldb_file
from m2tw_indexer.parsers.packfile import iter_pack_files, list_pack_entries
from m2tw_indexer.parsers.quality import evaluate_unit_quality, load_skeleton_names
from m2tw_indexer.reconstruct import load_mod_index


@dataclass
class ScannedFile:
    rel_posix: str
    abs_path: Path
    size: int
    vault: VaultKind
    sha256: str = ""


@dataclass
class IngestReport:
    mod_id: str
    source_dir: str
    mode: str  # "dry-run" | "commit"
    tier: str  # "mod" | "official_base"
    parent_mod_id: str | None
    total_scanned: int
    ignored_files: int
    data_files: int
    media_files: int
    total_bytes: int
    new_objects: int
    dedup_objects: int
    dedup_saved_bytes: int
    units_total: int
    units_grade_a: int
    units_grade_b: int
    units_grade_c: int
    index_path: str | None
    verified_objects: int
    purged_source: bool
    patch_added: int = 0
    patch_overwritten: int = 0
    patch_deleted: int = 0
    unit_card_files: int = 0

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _scan_directory(source_dir: Path) -> tuple[list[ScannedFile], int]:
    scanned: list[ScannedFile] = []
    ignored = 0
    for root, dirs, files in os.walk(source_dir):
        dirs[:] = [d for d in dirs if d.lower() not in {".git", "__pycache__"}]
        for fname in files:
            fpath = Path(root) / fname
            rel = fpath.relative_to(source_dir).as_posix()
            if should_ignore(rel):
                ignored += 1
                continue
            try:
                sz = fpath.stat().st_size
            except OSError:
                continue
            vault = classify_vault(rel, sz)
            scanned.append(ScannedFile(rel_posix=rel, abs_path=fpath, size=sz, vault=vault))
    scanned.sort(key=lambda x: x.rel_posix)
    return scanned, ignored


def _hash_files_parallel(files: list[ScannedFile], workers: int = 8) -> None:
    def _work(sf: ScannedFile) -> None:
        sf.sha256 = sha256_file(sf.abs_path)

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(_work, files))


def _store_bytes_object(raw: bytes, objects_root: Path, digest: str) -> bool:
    dst = object_path(objects_root, digest)
    if dst.exists() and dst.stat().st_size == len(raw):
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(f".{digest}.{os.getpid()}.tmp")
    try:
        tmp.write_bytes(raw)
        os.replace(tmp, dst)
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass
    return True


def _extract_unit_catalog(
    source_dir: Path,
    mod_id: str,
    file_map: dict[str, dict[str, Any]],
) -> tuple[dict[str, Any], dict[str, int]]:
    edu_path = source_dir / "data" / "export_descr_unit.txt"
    mdb_path = source_dir / "data" / "unit_models" / "battle_models.modeldb"
    skel_path = source_dir / "data" / "descr_skeleton.txt"

    counts = {"total": 0, "A": 0, "B": 0, "C": 0}
    catalog_entries: dict[str, Any] = {}
    if not edu_path.is_file():
        return catalog_entries, counts

    edu_units = parse_edu_file(edu_path)
    mdb_models = parse_modeldb_file(mdb_path) if mdb_path.is_file() else {}
    skeletons = load_skeleton_names(skel_path) if skel_path.is_file() else set()
    lower_file_map = {k.lower(): (k, v) for k, v in file_map.items()}

    counts["total"] = len(edu_units)
    for unit in edu_units:
        grade, checks, dep_rel_paths = evaluate_unit_quality(
            unit=unit,
            mdb_models=mdb_models,
            known_skeletons=skeletons,
            source_dir=source_dir,
        )
        counts[grade] += 1
        safe_key = (
            f"{mod_id.split('@')[0].lower()}__{unit['dictionary'].lower()}"
            if unit.get("dictionary")
            else f"{mod_id.split('@')[0].lower()}__{unit['type'].lower().replace(' ', '_')}"
        )
        deps_resolved = []
        for rp in dep_rel_paths:
            hit = lower_file_map.get(rp.lower())
            if hit:
                canon_rel, meta = hit
                deps_resolved.append({
                    "rel_path": canon_rel,
                    "vault": meta["vault"],
                    "sha256": meta["sha256"],
                    "size": meta["size"],
                })
        catalog_entries[safe_key] = {
            "source_mod": mod_id,
            "original_type": unit["type"],
            "dictionary": unit.get("dictionary", ""),
            "category": unit.get("category", ""),
            "unit_class": unit.get("class", ""),
            "soldier_model": unit.get("soldier_model", ""),
            "ownership": unit.get("ownership", []),
            "quality_grade": grade,
            "quality_checks": checks,
            "dependencies": deps_resolved,
        }
    return catalog_entries, counts


def ingest_packs_dir(
    packs_dir: Path | str,
    mod_name: str,
    version: str,
    config: FactoryConfig,
    *,
    commit: bool = False,
    official_base: bool = True,
    index_only: bool = False,
    notes: str = "",
) -> IngestReport:
    """Ingest official M2TW `.pack` files directly (streamed, zero temp unpack).

    If `index_only=True`, reads only `.pack` headers (<0.1s) to register fallback paths
    for validation without storing binary bytes in CAS.
    """
    pdir = Path(packs_dir).resolve()
    pack_files = sorted(pdir.glob("*.pack")) if pdir.is_dir() else ([pdir] if pdir.is_file() else [])
    if not pack_files:
        raise FileNotFoundError(f"No .pack files found at: {pdir}")

    mod_id = f"{mod_name}@{version}"
    tier = "official_base" if official_base else "mod"
    config.ensure_dirs()

    file_entries: dict[str, dict[str, Any]] = {}
    data_files = 0
    media_files = 0
    unit_card_files = 0
    total_bytes = 0
    new_objects = 0
    dedup_objects = 0
    dedup_saved = 0
    seen: set[tuple[VaultKind, str]] = set()

    for pf in pack_files:
        if index_only:
            for e in list_pack_entries(pf):
                vault = classify_vault(e.rel_path, e.uncompressed_size)
                if vault == "data":
                    data_files += 1
                elif vault == "unit_cards":
                    unit_card_files += 1
                else:
                    media_files += 1
                total_bytes += e.uncompressed_size
                file_entries[e.rel_path] = {
                    "vault": vault,
                    "sha256": "",
                    "size": e.uncompressed_size,
                    "pack_file": pf.name,
                }
        else:
            for rel, raw in iter_pack_files(pf):
                sz = len(raw)
                vault = classify_vault(rel, sz)
                digest = hashlib.sha256(raw).hexdigest()
                if vault == "data":
                    data_files += 1
                elif vault == "unit_cards":
                    unit_card_files += 1
                else:
                    media_files += 1
                obj_root = config.objects_dir_for_vault(vault)
                total_bytes += sz
                file_entries[rel] = {"vault": vault, "sha256": digest, "size": sz, "pack_file": pf.name}
                key = (vault, digest)
                existed = key in seen or object_path(obj_root, digest).exists()
                seen.add(key)
                if commit:
                    if _store_bytes_object(raw, obj_root, digest):
                        new_objects += 1
                    else:
                        dedup_objects += 1
                        dedup_saved += sz
                else:
                    if existed:
                        dedup_objects += 1
                        dedup_saved += sz
                    else:
                        new_objects += 1

    index_path_str: str | None = None
    if commit:
        index_obj = {
            "schema": "m2ex-mod-index/v2", "schema_version": 2, "engine": "m2ex",
            "mod_name": mod_name,
            "version": version,
            "mod_id": mod_id,
            "tier": tier,
            "index_only": index_only,
            "parent_mod_id": None,
            "ingested_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
            "source_notes": notes,
            "stats": {
                "total_files": len(file_entries),
                "data_files": data_files,
                "media_files": media_files,
                "unit_card_files": unit_card_files,
                "total_bytes": total_bytes,
                "new_objects": new_objects,
                "dedup_objects": dedup_objects,
                "dedup_saved_bytes": dedup_saved,
            },
            "files": file_entries,
        }
        idx_file = config.indexes_dir / f"{mod_id}.json"
        idx_file.write_text(json.dumps(index_obj, ensure_ascii=False, indent=2), encoding="utf-8")
        index_path_str = str(idx_file)

    return IngestReport(
        mod_id=mod_id,
        source_dir=str(pdir),
        mode="commit" if commit else "dry-run",
        tier=tier,
        parent_mod_id=None,
        total_scanned=len(file_entries),
        ignored_files=0,
        data_files=data_files,
        media_files=media_files,
        total_bytes=total_bytes,
        new_objects=new_objects,
        dedup_objects=dedup_objects,
        dedup_saved_bytes=dedup_saved,
        units_total=0,
        units_grade_a=0,
        units_grade_b=0,
        units_grade_c=0,
        index_path=index_path_str,
        verified_objects=new_objects if (commit and not index_only) else 0,
        purged_source=False,
        unit_card_files=unit_card_files,
    )


def ingest_mod(
    source_dir: Path | str,
    mod_name: str,
    version: str,
    config: FactoryConfig,
    *,
    commit: bool = False,
    purge: bool = False,
    patch_of: str | None = None,
    delete_paths: list[str] | None = None,
    official_base: bool = False,
    notes: str = "",
    workers: int = 8,
    verify_after_commit: bool = True,
) -> IngestReport:
    """Dissect a loose mod folder or .zip/.7z/.rar/.exe archive into dual CAS vaults.

    Supports `--patch-of <parent_mod_id>` to overlay a patch onto an existing indexed version,
    preserving full independent reconstructability AND exact lineage metadata.
    """
    orig_src = Path(source_dir).resolve()
    if not orig_src.exists():
        raise FileNotFoundError(f"Source path does not exist: {orig_src}")
    if purge and not commit:
        raise ValueError("--purge requires --commit; refusing to delete source during dry-run.")

    temp_extract_dir: Path | None = None
    try:
        if orig_src.is_file():
            if orig_src.suffix.lower() not in ARCHIVE_EXTENSIONS:
                raise ValueError(f"Unsupported file type for ingest: {orig_src.name}")
            temp_extract_dir = Path(tempfile.mkdtemp(prefix="m2ex_ingest_"))
            src = extract_archive(orig_src, temp_extract_dir)
        else:
            src = auto_detect_mod_root(orig_src)

        mod_id = f"{mod_name}@{version}"
        tier = "official_base" if official_base else "mod"
        config.ensure_dirs()

        # Load parent index if ingesting a patch
        parent_files: dict[str, dict[str, Any]] = {}
        if patch_of:
            parent_idx = load_mod_index(patch_of, config)
            parent_files = dict(parent_idx["files"])

        scanned, ignored_count = _scan_directory(src)
        _hash_files_parallel(scanned, workers=workers)

        data_files = 0
        media_files = 0
        unit_card_files = 0
        total_bytes = 0
        new_objects = 0
        dedup_objects = 0
        dedup_saved_bytes = 0
        seen_in_run: set[tuple[VaultKind, str]] = set()
        scanned_entries: dict[str, dict[str, Any]] = {}
        unique_to_store: list[tuple[ScannedFile, Path]] = []

        for sf in scanned:
            total_bytes += sf.size
            if sf.vault == "data":
                data_files += 1
            elif sf.vault == "unit_cards":
                unit_card_files += 1
            else:
                media_files += 1
            obj_root = config.objects_dir_for_vault(sf.vault)

            scanned_entries[sf.rel_posix] = {
                "vault": sf.vault,
                "sha256": sf.sha256,
                "size": sf.size,
            }

            key = (sf.vault, sf.sha256)
            already_exists = key in seen_in_run or (
                object_path(obj_root, sf.sha256).exists()
                and object_path(obj_root, sf.sha256).stat().st_size == sf.size
            )
            seen_in_run.add(key)

            if already_exists:
                dedup_objects += 1
                dedup_saved_bytes += sf.size
            else:
                new_objects += 1
                if commit:
                    unique_to_store.append((sf, obj_root))

        if commit and unique_to_store:
            def _copy_one(item: tuple[ScannedFile, Path]) -> None:
                sf_i, root_i = item
                store_object(sf_i.abs_path, root_i, sf_i.sha256)

            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
                list(ex.map(_copy_one, unique_to_store))

        # Merge with parent index if --patch-of was specified
        patch_added = 0
        patch_overwritten = 0
        patch_deleted_list: list[str] = []
        if patch_of:
            merged_files = dict(parent_files)
            parent_lower_map = {k.lower(): k for k in merged_files.keys()}
            for rel, meta in scanned_entries.items():
                existing_key = parent_lower_map.get(rel.lower())
                if existing_key:
                    if existing_key != rel:
                        del merged_files[existing_key]
                    merged_files[rel] = meta
                    patch_overwritten += 1
                else:
                    merged_files[rel] = meta
                    patch_added += 1
            for del_rel in (delete_paths or []):
                norm_del = del_rel.replace("\\", "/").lstrip("/")
                hit = parent_lower_map.get(norm_del.lower())
                if hit and hit in merged_files:
                    del merged_files[hit]
                    patch_deleted_list.append(hit)
            final_file_entries = dict(sorted(merged_files.items()))
        else:
            final_file_entries = scanned_entries

        unit_entries, unit_counts = _extract_unit_catalog(src, mod_id, final_file_entries)

        index_path_str: str | None = None
        verified_count = 0
        purged = False

        if commit:
            if verify_after_commit or purge:
                unique_verify: list[tuple[ScannedFile, Path]] = []
                checked_keys: set[tuple[VaultKind, str]] = set()
                for sf in scanned:
                    k = (sf.vault, sf.sha256)
                    if k in checked_keys:
                        continue
                    checked_keys.add(k)
                    obj_root = config.objects_dir_for_vault(sf.vault)
                    unique_verify.append((sf, obj_root))

                def _verify_one(item: tuple[ScannedFile, Path]) -> str | None:
                    sf_i, root_i = item
                    if not verify_object(root_i, sf_i.sha256, sf_i.size):
                        return f"{sf_i.rel_posix} ({sf_i.vault}:{sf_i.sha256})"
                    return None

                with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
                    for err in ex.map(_verify_one, unique_verify):
                        if err:
                            raise RuntimeError(f"CAS verification failed for {err}; aborting commit.")
                        verified_count += 1

            index_obj: dict[str, Any] = {
                "schema": "m2ex-mod-index/v2", "schema_version": 2, "engine": "m2ex",
                "mod_name": mod_name,
                "version": version,
                "mod_id": mod_id,
                "tier": tier,
                "parent_mod_id": patch_of,
                "ingested_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
                "source_notes": notes,
                "stats": {
                    "total_files": len(final_file_entries),
                    "scanned_files": len(scanned),
                    "ignored_files": ignored_count,
                    "data_files": sum(1 for v in final_file_entries.values() if v["vault"] == "data"),
                    "media_files": sum(1 for v in final_file_entries.values() if v["vault"] == "media"),
                    "unit_card_files": sum(1 for v in final_file_entries.values() if v["vault"] == "unit_cards"),
                    "total_bytes": sum(int(v["size"]) for v in final_file_entries.values()),
                    "new_objects": new_objects,
                    "dedup_objects": dedup_objects,
                    "dedup_saved_bytes": dedup_saved_bytes,
                },
                "files": final_file_entries,
            }
            if patch_of:
                index_obj["patch_info"] = {
                    "source_name": orig_src.name,
                    "added_files": patch_added,
                    "overwritten_files": patch_overwritten,
                    "deleted_files": patch_deleted_list,
                }

            idx_file = config.indexes_dir / f"{mod_id}.json"
            idx_file.write_text(json.dumps(index_obj, ensure_ascii=False, indent=2), encoding="utf-8")
            index_path_str = str(idx_file)

            if unit_entries:
                units_cat_file = config.catalog_dir / "units_catalog.json"
                if units_cat_file.is_file():
                    existing_cat = json.loads(units_cat_file.read_text(encoding="utf-8"))
                else:
                    existing_cat = {"schema": "m2ex-units-catalog/v1", "units": {}}
                existing_cat["units"].update(unit_entries)
                units_cat_file.write_text(json.dumps(existing_cat, ensure_ascii=False, indent=2), encoding="utf-8")

            hist_file = config.catalog_dir / "sources_history.json"
            if hist_file.is_file():
                hist = json.loads(hist_file.read_text(encoding="utf-8"))
            else:
                hist = {"schema": "m2ex-sources-history/v1", "history": []}
            hist["history"].append({
                "mod_id": mod_id,
                "parent_mod_id": patch_of,
                "tier": tier,
                "ingested_at": index_obj["ingested_at"],
                "stats": index_obj["stats"],
                "unit_counts": unit_counts,
                "purged": purge,
            })
            hist_file.write_text(json.dumps(hist, ensure_ascii=False, indent=2), encoding="utf-8")

            if purge:
                if orig_src.is_file():
                    orig_src.unlink()
                else:
                    shutil.rmtree(orig_src)
                purged = True

        return IngestReport(
            mod_id=mod_id,
            source_dir=str(orig_src),
            mode="commit" if commit else "dry-run",
            tier=tier,
            parent_mod_id=patch_of,
            total_scanned=len(scanned),
            ignored_files=ignored_count,
            data_files=data_files,
            media_files=media_files,
            total_bytes=total_bytes,
            new_objects=new_objects,
            dedup_objects=dedup_objects,
            dedup_saved_bytes=dedup_saved_bytes,
            units_total=unit_counts["total"],
            units_grade_a=unit_counts["A"],
            units_grade_b=unit_counts["B"],
            units_grade_c=unit_counts["C"],
            index_path=index_path_str,
            verified_objects=verified_count,
            purged_source=purged,
            patch_added=patch_added,
            patch_overwritten=patch_overwritten,
            patch_deleted=len(patch_deleted_list),
            unit_card_files=unit_card_files,
        )
    finally:
        if temp_extract_dir and temp_extract_dir.exists():
            shutil.rmtree(temp_extract_dir, ignore_errors=True)
