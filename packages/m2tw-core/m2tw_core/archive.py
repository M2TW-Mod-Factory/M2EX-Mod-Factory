"""Static extraction for .zip/.7z/.rar/.exe mod archives and automatic mod root alignment."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

ARCHIVE_EXTENSIONS: frozenset[str] = frozenset({
    ".zip",
    ".7z",
    ".rar",
    ".exe",
})

_DEFAULT_7Z_CANDIDATES = (
    r"C:\Program Files\7-Zip\7z.exe",
    r"C:\Program Files (x86)\7-Zip\7z.exe",
)


def find_7z(explicit: Path | str | None = None) -> Path | None:
    if explicit and Path(explicit).is_file():
        return Path(explicit).resolve()
    which = shutil.which("7z")
    if which:
        return Path(which).resolve()
    for cand in _DEFAULT_7Z_CANDIDATES:
        p = Path(cand)
        if p.is_file():
            return p
    return None


def find_innoextract() -> Path | None:
    which = shutil.which("innoextract")
    return Path(which).resolve() if which else None


def extract_archive(
    archive_path: Path,
    dest_dir: Path,
    *,
    seven_zip_exe: Path | str | None = None,
) -> Path:
    """Statically extract .zip/.7z/.rar/.exe installer into dest_dir without executing the installer."""
    src = Path(archive_path).resolve()
    dest = Path(dest_dir).resolve()
    dest.mkdir(parents=True, exist_ok=True)

    sz = find_7z(seven_zip_exe)
    if sz:
        res = subprocess.run(
            [str(sz), "x", str(src), f"-o{dest}", "-y"],
            capture_output=True,
            text=True,
        )
        if res.returncode == 0:
            return auto_detect_mod_root(dest)
        # If .exe is Inno Setup and 7z failed, try innoextract
        if src.suffix.lower() == ".exe":
            inno = find_innoextract()
            if inno:
                res2 = subprocess.run(
                    [str(inno), "-d", str(dest), str(src)],
                    capture_output=True,
                    text=True,
                )
                if res2.returncode == 0:
                    return auto_detect_mod_root(dest)
        raise RuntimeError(
            f"Static extraction failed for {src.name} (7z exit={res.returncode}). "
            f"If this is an Inno Setup installer, install `innoextract` or install manually into inbox/.\n{res.stderr[:400]}"
        )

    # Pure Python fallback for standard .zip when 7z is unavailable
    if src.suffix.lower() == ".zip":
        shutil.unpack_archive(str(src), str(dest))
        return auto_detect_mod_root(dest)

    raise RuntimeError(f"7-Zip (7z.exe) is required to extract {src.name} but was not found.")


def auto_detect_mod_root(folder: Path) -> Path:
    """Walk down wrapper folders (e.g. `mods/MyMod/data/...`) to locate the true mod root containing `data/`."""
    cur = Path(folder).resolve()
    # Direct match: already contains `data/` or `packs/` or `configuration.cfg`
    if (cur / "data").is_dir() or (cur / "packs").is_dir() or (cur / "configuration.cfg").is_file():
        return cur

    # Search up to depth 3 for a single clear mod root containing `data/`
    candidates: list[Path] = []
    for root, dirs, files in os.walk(cur):
        rpath = Path(root)
        depth = len(rpath.relative_to(cur).parts)
        if depth > 3:
            dirs[:] = []
            continue
        if "data" in [d.lower() for d in dirs]:
            candidates.append(rpath)
            dirs[:] = []

    if len(candidates) == 1:
        return candidates[0]
    if len(candidates) > 1:
        # Prefer `mods/<ModName>/` wrapper if present (common in M2TW patch installers like DLV_Patch_62.exe)
        mods_hits = [c for c in candidates if len(c.relative_to(cur).parts) >= 2 and c.relative_to(cur).parts[0].lower() == "mods"]
        if len(mods_hits) == 1:
            return mods_hits[0]
    return cur
