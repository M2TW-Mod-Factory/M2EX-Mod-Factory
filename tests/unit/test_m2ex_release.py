"""Tests for M2EX release fetcher, safe zip installer, and M2EX-only install_mod.bat."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from orchestrator.m2ex_release import (
    fetch_m2ex_release,
    find_local_m2ex_exe,
    install_m2ex_from_zip,
)
from orchestrator.recipe_builder import _INSTALLER_BAT


def _make_zip_bytes(entries: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for name, data in entries.items():
            zf.writestr(name, data)
    return buf.getvalue()


class _FakeResponse:
    def __init__(self, payload: bytes) -> None:
        self._payload = payload

    def read(self) -> bytes:
        return self._payload

    def __enter__(self) -> _FakeResponse:
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None


class TestM2EXRelease(unittest.TestCase):
    def test_find_local_m2ex_exe(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertIsNone(find_local_m2ex_exe(root))
            self.assertIsNone(find_local_m2ex_exe(root / "missing"))
            exe = root / "M2EX.exe"
            exe.write_bytes(b"MZ")
            self.assertEqual(find_local_m2ex_exe(root), exe)

    def test_install_m2ex_from_zip_bytes_and_path(self) -> None:
        payload = _make_zip_bytes({
            "M2EX.exe": b"MZ-exe",
            "mods/readme.txt": b"hello",
        })
        with tempfile.TemporaryDirectory() as tmp:
            dest_bytes = Path(tmp) / "from_bytes"
            res = install_m2ex_from_zip(payload, dest_bytes)
            self.assertEqual(sorted(res["extracted_files"]), ["M2EX.exe", "mods/readme.txt"])
            self.assertTrue((dest_bytes / "M2EX.exe").is_file())
            self.assertEqual((dest_bytes / "mods" / "readme.txt").read_bytes(), b"hello")
            self.assertEqual(find_local_m2ex_exe(dest_bytes), dest_bytes / "M2EX.exe")

            zip_path = Path(tmp) / "release.zip"
            zip_path.write_bytes(payload)
            dest_file = Path(tmp) / "from_path"
            res2 = install_m2ex_from_zip(zip_path, dest_file)
            self.assertEqual(sorted(res2["extracted_files"]), ["M2EX.exe", "mods/readme.txt"])
            self.assertTrue((dest_file / "M2EX.exe").is_file())

    def test_install_m2ex_from_zip_blocks_zip_slip(self) -> None:
        for bad_name in ("../evil.txt", "..\\evil.txt", "sub/../../evil.txt", "/etc/evil.txt", "C:/evil.txt"):
            payload = _make_zip_bytes({bad_name: b"pwn"})
            with tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp) / "dest"
                with self.assertRaises(ValueError):
                    install_m2ex_from_zip(payload, dest)
                self.assertFalse((Path(tmp) / "evil.txt").exists())

    def test_fetch_m2ex_release_mocked(self) -> None:
        zip_bytes = _make_zip_bytes({
            "M2EX.exe": b"MZ-release",
            "M2EX.dll": b"DLL",
        })
        release_meta = {
            "tag_name": "v0.9.5",
            "assets": [
                {
                    "name": "source-code.tar.gz",
                    "browser_download_url": "https://example.invalid/source.tar.gz",
                },
                {
                    "name": "M2EX-v0.9.5.zip",
                    "browser_download_url": "https://example.invalid/M2EX-v0.9.5.zip",
                },
            ],
        }

        def fake_urlopen(req, timeout=30):
            url = req.full_url if hasattr(req, "full_url") else str(req)
            if url == "https://api.github.com/repos/Pannoniae/rex/releases/latest":
                return _FakeResponse(json.dumps(release_meta).encode("utf-8"))
            if url == "https://example.invalid/M2EX-v0.9.5.zip":
                return _FakeResponse(zip_bytes)
            raise AssertionError(f"Unexpected URL: {url}")

        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "game"
            with patch("orchestrator.m2ex_release.urllib.request.urlopen", side_effect=fake_urlopen):
                result = fetch_m2ex_release(dest)

            self.assertEqual(result["tag"], "v0.9.5")
            self.assertEqual(result["asset_name"], "M2EX-v0.9.5.zip")
            self.assertEqual(sorted(result["extracted_files"]), ["M2EX.dll", "M2EX.exe"])
            self.assertTrue((dest / "M2EX.exe").is_file())
            self.assertTrue((dest / "M2EX.dll").is_file())

    def test_install_mod_bat_requires_m2ex_and_no_dismount_strip(self) -> None:
        self.assertIn("Test-Path $m2exExe -PathType Leaf", _INSTALLER_BAT)
        self.assertIn("https://github.com/Pannoniae/rex/releases", _INSTALLER_BAT)
        self.assertIn("exit 1", _INSTALLER_BAT)
        self.assertIn(r"M2EX.exe @mods\$modName\$modName.cfg", _INSTALLER_BAT)
        self.assertNotIn("can_dismount", _INSTALLER_BAT)
        self.assertNotIn("stripped M2EX dismount tokens", _INSTALLER_BAT)
        self.assertNotIn("$exeName", _INSTALLER_BAT)


if __name__ == "__main__":
    unittest.main()
