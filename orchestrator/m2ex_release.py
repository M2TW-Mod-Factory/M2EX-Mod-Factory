"""M2EX release fetcher and safe zip installer."""

from __future__ import annotations

import io
import json
import shutil
import urllib.request
import zipfile
from pathlib import Path
from typing import Any


def find_local_m2ex_exe(game_dir: str | Path) -> Path | None:
    """Return the path to M2EX.exe inside *game_dir*, or None if missing."""
    root = Path(game_dir)
    if not root.is_dir():
        return None
    direct = root / "M2EX.exe"
    if direct.is_file():
        return direct
    for entry in root.iterdir():
        if entry.is_file() and entry.name.lower() == "m2ex.exe":
            return entry
    return None


def install_m2ex_from_zip(
    zip_bytes_or_path: bytes | str | Path,
    dest_dir: str | Path,
) -> dict[str, Any]:
    """Safely extract an M2EX release archive into *dest_dir*, preventing zip-slip."""
    dest = Path(dest_dir).resolve()
    dest.mkdir(parents=True, exist_ok=True)

    if isinstance(zip_bytes_or_path, (bytes, bytearray)):
        zf_ctx = zipfile.ZipFile(io.BytesIO(zip_bytes_or_path), "r")
    else:
        zf_ctx = zipfile.ZipFile(Path(zip_bytes_or_path), "r")

    extracted_files: list[str] = []
    with zf_ctx as zf:
        for info in zf.infolist():
            raw_name = info.filename.replace("\\", "/")
            if not raw_name or raw_name.startswith("/") or (len(raw_name) >= 2 and raw_name[1] == ":"):
                raise ValueError(f"Unsafe zip entry path (absolute): {info.filename!r}")
            target = (dest / raw_name).resolve()
            if not target.is_relative_to(dest):
                raise ValueError(f"Unsafe zip entry path (traversal): {info.filename!r}")
            if info.is_dir():
                if target != dest:
                    target.mkdir(parents=True, exist_ok=True)
                continue
            if target == dest:
                raise ValueError(f"Unsafe zip entry path (root overwrite): {info.filename!r}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info, "r") as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)
            extracted_files.append(target.relative_to(dest).as_posix())

    exe_path = find_local_m2ex_exe(dest)
    return {
        "dest_dir": str(dest),
        "extracted_files": extracted_files,
        "m2ex_exe": str(exe_path) if exe_path is not None else None,
    }


def fetch_m2ex_release(
    dest_dir: str | Path,
    *,
    repo: str = "Pannoniae/rex",
    asset_hint: str = "M2EX",
    timeout: int = 30,
) -> dict[str, Any]:
    """Fetch the latest M2EX release from GitHub and extract its zip into *dest_dir*."""
    api_url = f"https://api.github.com/repos/{repo}/releases/latest"
    req = urllib.request.Request(
        api_url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "M2EX-Mod-Factory",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        release_data = json.loads(resp.read().decode("utf-8"))

    assets = release_data.get("assets") or []
    zip_assets = [
        a for a in assets
        if isinstance(a, dict)
        and str(a.get("name", "")).lower().endswith(".zip")
        and a.get("browser_download_url")
    ]
    if not zip_assets:
        raise RuntimeError(f"No .zip release asset found for {repo} ({release_data.get('tag_name', 'unknown')})")

    hint_lower = asset_hint.lower()
    matching = [a for a in zip_assets if hint_lower in str(a.get("name", "")).lower()] if hint_lower else []
    chosen = matching[0] if matching else zip_assets[0]

    asset_name = str(chosen["name"])
    download_url = str(chosen["browser_download_url"])
    dl_req = urllib.request.Request(
        download_url,
        headers={"User-Agent": "M2EX-Mod-Factory"},
    )
    with urllib.request.urlopen(dl_req, timeout=timeout) as resp:
        zip_bytes = resp.read()

    installed = install_m2ex_from_zip(zip_bytes, dest_dir)
    return {
        "tag": str(release_data.get("tag_name") or release_data.get("name") or ""),
        "asset_name": asset_name,
        "extracted_files": installed["extracted_files"],
    }
