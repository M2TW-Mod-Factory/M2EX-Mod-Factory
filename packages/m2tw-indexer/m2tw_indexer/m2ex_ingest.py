"""M2EX engine & extension data ingestion (`factory ingest-m2ex`).

Consolidates M2EX.exe, M2EX.xdb, `data/*_ex.{txt,xml}`, and `data/ui_hd/**/*.png`
from `game_root` into an independent `m2ex@<version>` layer (`source_tier = "m2ex_ext"`)
without polluting `vanilla@m2tw`. Also writes `m2ex-data-vault/manifests/m2ex_version.json`
and supports diffing against a previous manifest (`diff_m2ex_versions`).
"""

from __future__ import annotations

import ctypes
import json
import os
from ctypes import wintypes
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_core.cas import classify_vault, object_path, sha256_file, store_object
from m2tw_core.config import FactoryConfig

M2EX_SOURCE_TIER = "m2ex_ext"
DEFAULT_OFFICIAL_RELEASE = "REX/M2EX HD Hotfix #1"
DEFAULT_CHANGELOG_REMARK = (
    "REX/M2EX HD + REX/M2EX HD Hotfix #1: "
    "40 units per army (20/20 | 20/40 | 40/40), HD UI, HD strat/battle terrain, "
    "WaveWorks HD water, PBR terrain / SSAO / soft shadows / enhanced lighting / "
    "volumetrics / skybox overhaul, better city viewer, custom MP rules (CWB / 31K), "
    "experimental MP resync, dismounting / unit merging / unit splitting, "
    "improved CAI, fixed precursors / RTW combat, Hotfix #1 fixes + buildings again."
)


def _read_pe_version_windows(exe_path: Path) -> dict[str, str]:
    """Read VS_FIXEDFILEINFO FileVersion and ProductVersion on Windows via ctypes."""
    if os.name != "nt" or not exe_path.is_file():
        return {}
    try:
        ver = ctypes.windll.version
        path_str = str(exe_path)
        size = ver.GetFileVersionInfoSizeW(path_str, None)
        if not size:
            return {}
        buf = ctypes.create_string_buffer(size)
        if not ver.GetFileVersionInfoW(path_str, 0, size, buf):
            return {}

        class _VS_FIXEDFILEINFO(ctypes.Structure):
            _fields_ = [
                ("dwSignature", wintypes.DWORD),
                ("dwStrucVersion", wintypes.DWORD),
                ("dwFileVersionMS", wintypes.DWORD),
                ("dwFileVersionLS", wintypes.DWORD),
                ("dwProductVersionMS", wintypes.DWORD),
                ("dwProductVersionLS", wintypes.DWORD),
                ("dwFileFlagsMask", wintypes.DWORD),
                ("dwFileFlags", wintypes.DWORD),
                ("dwFileOS", wintypes.DWORD),
                ("dwFileType", wintypes.DWORD),
                ("dwFileSubtype", wintypes.DWORD),
                ("dwFileDateMS", wintypes.DWORD),
                ("dwFileDateLS", wintypes.DWORD),
            ]

        ptr = ctypes.c_void_p()
        length = wintypes.UINT()
        if not ver.VerQueryValueW(buf, "\\", ctypes.byref(ptr), ctypes.byref(length)):
            return {}
        ffi = ctypes.cast(ptr, ctypes.POINTER(_VS_FIXEDFILEINFO)).contents
        if ffi.dwSignature != 0xFEEF04BD:
            return {}
        fv = (
            f"{ffi.dwFileVersionMS >> 16}.{ffi.dwFileVersionMS & 0xFFFF}."
            f"{ffi.dwFileVersionLS >> 16}.{ffi.dwFileVersionLS & 0xFFFF}"
        )
        pv = (
            f"{ffi.dwProductVersionMS >> 16}.{ffi.dwProductVersionMS & 0xFFFF}."
            f"{ffi.dwProductVersionLS >> 16}.{ffi.dwProductVersionLS & 0xFFFF}"
        )
        return {"file_version": fv, "product_version": pv}
    except Exception:
        return {}


def inspect_m2ex_exe(exe_path: Path, *, fallback_version: str = "unknown") -> dict[str, Any]:
    """Inspect M2EX.exe for PE version metadata, sha256, size, and mtime."""
    if not exe_path.is_file():
        raise FileNotFoundError(f"M2EX.exe not found: {exe_path}")
    st = exe_path.stat()
    pe = _read_pe_version_windows(exe_path)
    if pe:
        file_version = pe["file_version"]
        product_version = pe["product_version"]
        version_source = "pe_fixedfileinfo"
    else:
        file_version = fallback_version
        product_version = fallback_version
        version_source = "fallback"

    mtime_iso = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).astimezone().isoformat(timespec="seconds")
    return {
        "path": str(exe_path),
        "file_version": file_version,
        "product_version": product_version,
        "version_source": version_source,
        "sha256": sha256_file(exe_path),
        "size": st.st_size,
        "mtime": st.st_mtime,
        "mtime_iso": mtime_iso,
    }


def _coerce_scalar(raw: str) -> Any:
    low = raw.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    try:
        if "." not in raw and "e" not in low:
            return int(raw)
        return float(raw)
    except ValueError:
        return raw


def parse_kv_ex_file(path: Path) -> dict[str, Any]:
    """Parse key-value M2EX config files (`descr_ex.txt`, `descr_caps_ex.txt`)."""
    if not path.is_file():
        return {"present": False, "key_count": 0, "settings": {}}
    settings: dict[str, Any] = {}
    text = path.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        clean = line.split(";", 1)[0].strip()
        if not clean:
            continue
        parts = clean.split(None, 1)
        key = parts[0]
        val: Any = _coerce_scalar(parts[1].strip()) if len(parts) > 1 else True
        settings[key] = val
    return {
        "present": True,
        "key_count": len(settings),
        "settings": settings,
    }


def parse_descr_toggles_ex(path: Path) -> dict[str, Any]:
    """Parse `descr_toggles_ex.txt` sections and configurations."""
    if not path.is_file():
        return {"present": False, "section_count": 0, "sections": {}}
    sections: dict[str, dict[str, Any]] = {}
    cur_section: str | None = None
    cur_config: str | None = None
    depth = 0

    text = path.read_text(encoding="utf-8", errors="replace")
    for raw_line in text.splitlines():
        clean = raw_line.split(";", 1)[0].strip()
        if not clean:
            continue
        if clean == "{":
            depth += 1
            continue
        if clean == "}":
            if depth >= 2 and cur_config is not None:
                cur_config = None
            elif depth == 1 and cur_section is not None:
                cur_section = None
            depth = max(0, depth - 1)
            continue

        parts = clean.split(None, 1)
        head = parts[0].lower()
        rest = parts[1].strip() if len(parts) > 1 else ""

        if depth == 0 and head == "section" and rest:
            cur_section = rest
            sections[cur_section] = {"enabled": False, "default": None, "configurations": {}}
        elif depth == 1 and cur_section is not None:
            if head == "configuration" and rest:
                cur_config = rest
                sections[cur_section]["configurations"][cur_config] = {}
            elif head == "enabled":
                sections[cur_section]["enabled"] = _coerce_scalar(rest)
            elif head == "default":
                sections[cur_section]["default"] = rest
        elif depth >= 2 and cur_section is not None and cur_config is not None:
            sections[cur_section]["configurations"][cur_config][parts[0]] = _coerce_scalar(rest) if rest else True

    return {
        "present": True,
        "section_count": len(sections),
        "sections": sections,
    }


def _collect_m2ex_files(game_root: Path) -> tuple[list[Path], list[Path]]:
    """Return (ex_files, ui_hd_files) under game_root/data."""
    data_dir = game_root / "data"
    ex_files: list[Path] = []
    if data_dir.is_dir():
        for p in sorted(data_dir.iterdir(), key=lambda x: x.name.lower()):
            if p.is_file() and (p.name.lower().endswith("_ex.txt") or p.name.lower().endswith("_ex.xml")):
                ex_files.append(p)

    ui_hd_dir = data_dir / "ui_hd"
    ui_hd_files: list[Path] = []
    if ui_hd_dir.is_dir():
        ui_hd_files = sorted(
            (p for p in ui_hd_dir.rglob("*.png") if p.is_file()),
            key=lambda x: x.relative_to(game_root).as_posix().lower(),
        )
    return ex_files, ui_hd_files


def inspect_m2ex_installation(
    game_root: Path | str,
    *,
    official_release: str = DEFAULT_OFFICIAL_RELEASE,
    remark: str = DEFAULT_CHANGELOG_REMARK,
    fallback_version: str = "unknown",
) -> tuple[dict[str, Any], dict[str, Path]]:
    """Inspect M2EX installation and return (manifest_dict, rel_posix -> abs_path)."""
    root = Path(game_root).resolve()
    exe_path = root / "M2EX.exe"
    xdb_path = root / "M2EX.xdb"

    exe_info = inspect_m2ex_exe(exe_path, fallback_version=fallback_version)
    file_version = exe_info["file_version"]
    mod_id = f"m2ex@{file_version}"

    tracked_paths: dict[str, Path] = {"M2EX.exe": exe_path}
    xdb_sha256: str | None = None
    xdb_size: int | None = None
    if xdb_path.is_file():
        xdb_sha256 = sha256_file(xdb_path)
        xdb_size = xdb_path.stat().st_size
        tracked_paths["M2EX.xdb"] = xdb_path

    ex_paths, ui_hd_paths = _collect_m2ex_files(root)
    ex_entries: list[dict[str, Any]] = []
    for p in ex_paths:
        rel = p.relative_to(root).as_posix()
        tracked_paths[rel] = p
        ex_entries.append({"rel_path": rel, "sha256": sha256_file(p), "size": p.stat().st_size})

    ui_hd_entries: list[dict[str, Any]] = []
    for p in ui_hd_paths:
        rel = p.relative_to(root).as_posix()
        tracked_paths[rel] = p
        ui_hd_entries.append({"rel_path": rel, "sha256": sha256_file(p), "size": p.stat().st_size})

    data_dir = root / "data"
    parsed_summary = {
        "descr_ex": parse_kv_ex_file(data_dir / "descr_ex.txt"),
        "descr_caps_ex": parse_kv_ex_file(data_dir / "descr_caps_ex.txt"),
        "descr_toggles_ex": parse_descr_toggles_ex(data_dir / "descr_toggles_ex.txt"),
    }

    manifest: dict[str, Any] = {
        "schema": "m2ex-version-manifest/v1",
        "file_version": file_version,
        "product_version": exe_info["product_version"],
        "version_source": exe_info["version_source"],
        "official_release": official_release,
        "remark": remark,
        "mod_id": mod_id,
        "source_tier": M2EX_SOURCE_TIER,
        "recorded_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "game_root": str(root),
        "exe_sha256": exe_info["sha256"],
        "exe_size": exe_info["size"],
        "exe_mtime": exe_info["mtime"],
        "exe_mtime_iso": exe_info["mtime_iso"],
        "xdb_sha256": xdb_sha256,
        "xdb_size": xdb_size,
        "ex_files": ex_entries,
        "ui_hd_count": len(ui_hd_entries),
        "ui_hd_files": ui_hd_entries,
        "parsed_summary": parsed_summary,
    }
    return manifest, tracked_paths


def _load_manifest(manifest_or_path: dict[str, Any] | Path | str) -> dict[str, Any]:
    if isinstance(manifest_or_path, dict):
        return manifest_or_path
    p = Path(manifest_or_path)
    return json.loads(p.read_text(encoding="utf-8"))


def _diff_file_list(old_list: list[dict[str, Any]], new_list: list[dict[str, Any]]) -> dict[str, Any]:
    old_map = {item["rel_path"]: item["sha256"] for item in old_list}
    new_map = {item["rel_path"]: item["sha256"] for item in new_list}
    old_keys = set(old_map)
    new_keys = set(new_map)
    added = sorted(new_keys - old_keys)
    removed = sorted(old_keys - new_keys)
    modified = sorted(k for k in (old_keys & new_keys) if old_map[k] != new_map[k])
    unchanged = len(old_keys & new_keys) - len(modified)
    return {
        "old_count": len(old_list),
        "new_count": len(new_list),
        "added": added,
        "removed": removed,
        "modified": modified,
        "unchanged_count": unchanged,
    }


def _diff_dicts(old_d: dict[str, Any], new_d: dict[str, Any]) -> dict[str, Any]:
    old_keys = set(old_d)
    new_keys = set(new_d)
    added = {k: new_d[k] for k in sorted(new_keys - old_keys)}
    removed = {k: old_d[k] for k in sorted(old_keys - new_keys)}
    changed = {
        k: {"old": old_d[k], "new": new_d[k]}
        for k in sorted(old_keys & new_keys)
        if old_d[k] != new_d[k]
    }
    return {"added": added, "removed": removed, "changed": changed}


def diff_m2ex_versions(
    old_manifest: dict[str, Any] | Path | str,
    new_manifest: dict[str, Any] | Path | str,
) -> dict[str, Any]:
    """Compare two `m2ex_version.json` manifests for future M2EX updates."""
    old = _load_manifest(old_manifest)
    new = _load_manifest(new_manifest)

    exe_changed = old.get("exe_sha256") != new.get("exe_sha256")
    xdb_changed = old.get("xdb_sha256") != new.get("xdb_sha256")
    ex_diff = _diff_file_list(old.get("ex_files", []), new.get("ex_files", []))
    ui_hd_diff = _diff_file_list(old.get("ui_hd_files", []), new.get("ui_hd_files", []))

    old_sum = old.get("parsed_summary", {})
    new_sum = new.get("parsed_summary", {})
    settings_diff = {
        "descr_ex": _diff_dicts(
            old_sum.get("descr_ex", {}).get("settings", {}),
            new_sum.get("descr_ex", {}).get("settings", {}),
        ),
        "descr_caps_ex": _diff_dicts(
            old_sum.get("descr_caps_ex", {}).get("settings", {}),
            new_sum.get("descr_caps_ex", {}).get("settings", {}),
        ),
        "descr_toggles_ex": _diff_dicts(
            old_sum.get("descr_toggles_ex", {}).get("sections", {}),
            new_sum.get("descr_toggles_ex", {}).get("sections", {}),
        ),
    }

    has_changes = (
        old.get("file_version") != new.get("file_version")
        or exe_changed
        or xdb_changed
        or bool(ex_diff["added"] or ex_diff["removed"] or ex_diff["modified"])
        or bool(ui_hd_diff["added"] or ui_hd_diff["removed"] or ui_hd_diff["modified"])
        or any(
            bool(d["added"] or d["removed"] or d["changed"])
            for d in settings_diff.values()
        )
    )

    return {
        "from_version": old.get("file_version"),
        "to_version": new.get("file_version"),
        "from_release": old.get("official_release"),
        "to_release": new.get("official_release"),
        "has_changes": has_changes,
        "exe_changed": exe_changed,
        "xdb_changed": xdb_changed,
        "ex_files_diff": ex_diff,
        "ui_hd_diff": ui_hd_diff,
        "settings_diff": settings_diff,
    }


def ingest_m2ex(
    game_root: Path | str,
    config: FactoryConfig,
    *,
    commit: bool = True,
    official_release: str = DEFAULT_OFFICIAL_RELEASE,
    remark: str = DEFAULT_CHANGELOG_REMARK,
    fallback_version: str = "unknown",
) -> dict[str, Any]:
    """Ingest M2EX extension layer into `m2ex@<version>` and `manifests/m2ex_version.json`."""
    manifest, tracked_paths = inspect_m2ex_installation(
        game_root,
        official_release=official_release,
        remark=remark,
        fallback_version=fallback_version,
    )

    file_version = manifest["file_version"]
    mod_id = manifest["mod_id"]

    # Build sha256 lookup from manifest where already hashed
    known_sha: dict[str, tuple[str, int]] = {
        "M2EX.exe": (manifest["exe_sha256"], manifest["exe_size"]),
    }
    if manifest["xdb_sha256"] is not None and manifest["xdb_size"] is not None:
        known_sha["M2EX.xdb"] = (manifest["xdb_sha256"], manifest["xdb_size"])
    for item in manifest["ex_files"]:
        known_sha[item["rel_path"]] = (item["sha256"], item["size"])
    for item in manifest["ui_hd_files"]:
        known_sha[item["rel_path"]] = (item["sha256"], item["size"])

    file_entries: dict[str, dict[str, Any]] = {}
    data_files = 0
    media_files = 0
    total_bytes = 0
    new_objects = 0
    dedup_objects = 0
    dedup_saved = 0
    seen: set[tuple[str, str]] = set()

    if commit:
        config.ensure_dirs()
        (config.data_vault / "manifests").mkdir(parents=True, exist_ok=True)

    for rel in sorted(tracked_paths):
        src = tracked_paths[rel]
        digest, sz = known_sha[rel]
        vault = classify_vault(rel, sz)
        if vault == "data":
            data_files += 1
            obj_root = config.data_objects_dir
        else:
            media_files += 1
            obj_root = config.media_objects_dir
        total_bytes += sz
        file_entries[rel] = {
            "vault": vault,
            "sha256": digest,
            "size": sz,
            "source": M2EX_SOURCE_TIER,
        }
        key = (vault, digest)
        existed = key in seen or object_path(obj_root, digest).exists()
        seen.add(key)
        if commit:
            if store_object(src, obj_root, digest):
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

    manifest_path = config.data_vault / "manifests" / "m2ex_version.json"
    diff_from_previous: dict[str, Any] | None = None
    if manifest_path.is_file():
        try:
            diff_from_previous = diff_m2ex_versions(manifest_path, manifest)
        except Exception:
            diff_from_previous = None

    index_path_str: str | None = None
    manifest_path_str: str | None = None
    if commit:
        index_obj = {
            "schema": "m2ex-mod-index/v2",
            "schema_version": 2,
            "engine": "m2ex",
            "mod_name": "m2ex",
            "version": file_version,
            "mod_id": mod_id,
            "tier": M2EX_SOURCE_TIER,
            "source_tier": M2EX_SOURCE_TIER,
            "index_only": False,
            "parent_mod_id": None,
            "ingested_at": manifest["recorded_at"],
            "source_notes": official_release,
            "stats": {
                "total_files": len(file_entries),
                "data_files": data_files,
                "media_files": media_files,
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

        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        manifest_path_str = str(manifest_path)

    return {
        "mode": "commit" if commit else "dry-run",
        "mod_id": mod_id,
        "source_tier": M2EX_SOURCE_TIER,
        "file_version": file_version,
        "official_release": official_release,
        "game_root": manifest["game_root"],
        "total_files": len(file_entries),
        "data_files": data_files,
        "media_files": media_files,
        "total_bytes": total_bytes,
        "new_objects": new_objects,
        "dedup_objects": dedup_objects,
        "dedup_saved_bytes": dedup_saved,
        "ex_files_count": len(manifest["ex_files"]),
        "ui_hd_count": manifest["ui_hd_count"],
        "index_path": index_path_str,
        "manifest_path": manifest_path_str,
        "diff_from_previous": diff_from_previous,
    }
