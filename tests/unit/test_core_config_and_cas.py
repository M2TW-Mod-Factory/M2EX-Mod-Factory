"""Tests for m2tw-core: FactoryConfig, CAS, path resolution, i18n, and RuntimeDB."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from m2tw_core.cas import is_derived_unit_card, object_path
from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import normalize_rel_path, resolve_case_insensitive
from m2tw_core.i18n import encode_m2tw_utf16le
from m2tw_core.runtime_db import RuntimeDB


class TestCoreConfigAndCAS(unittest.TestCase):
    def test_factory_config_relative_paths_resolve_against_config_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg_file = root / "factory" / "factory.config.local.json"
            cfg_file.parent.mkdir(parents=True, exist_ok=True)
            cfg_file.write_text(
                json.dumps(
                    {
                        "schema": "m2ex-factory-config/v1",
                        "paths": {
                            "data_vault": "../m2ex-data-vault",
                            "media_vault": "../asset-vault",
                            "inbox": "../inbox",
                            "projects": "../projects",
                        },
                    }
                ),
                encoding="utf-8",
            )
            cfg = FactoryConfig.from_file(cfg_file)
            self.assertEqual(cfg.data_vault, (root / "m2ex-data-vault").resolve())
            self.assertEqual(cfg.media_vault, (root / "asset-vault").resolve())
            self.assertEqual(cfg.inbox_dir, (root / "inbox").resolve())
            self.assertEqual(cfg.projects_dir, (root / "projects").resolve())

    def test_case_insensitive_path_and_unit_card_isolation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "Data" / "Text" / "export_units.txt"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("ok", encoding="utf-8")

            resolved = resolve_case_insensitive(root, r"data\text\EXPORT_UNITS.TXT")
            self.assertEqual(resolved, target)
            self.assertEqual(normalize_rel_path(r"Data\UI\Units\#knight.tga"), "Data/UI/Units/#knight.tga")

            self.assertTrue(is_derived_unit_card("data/ui/units/england/#knight.tga"))
            self.assertTrue(is_derived_unit_card("data/ui/unit_info/england/knight_info.tga"))
            self.assertFalse(is_derived_unit_card("data/ui/icons/building.tga"))

            cfg = FactoryConfig.default(dev_root=root)
            self.assertEqual(
                cfg.objects_dir_for_vault("unit_cards"),
                cfg.media_vault / "unit_cards",
            )
            sha = "a" * 64
            self.assertEqual(
                object_path(cfg.media_objects_dir, sha),
                cfg.media_objects_dir / "aa" / sha,
            )

    def test_utf16le_crlf_and_runtime_db_mesh_tags(self) -> None:
        raw = encode_m2tw_utf16le("line1\nline2\n")
        self.assertTrue(raw.startswith(b"\xff\xfe"))
        self.assertIn("line1\r\nline2\r\n", raw.decode("utf-16-le"))

        with tempfile.TemporaryDirectory() as tmp:
            rdb = RuntimeDB(Path(tmp) / "runtime.db")
            saved = rdb.upsert_mesh_tag(
                "AABBCC112233",
                culture="northern_european",
                armour_tier="ug1_mail",
                tags=["knight", "english"],
                note="Mail hauberk",
            )
            self.assertEqual(saved["mesh_sha256"], "aabbcc112233")
            self.assertEqual(saved["tags"], ["english", "knight"])
            all_tags = rdb.list_mesh_tags()
            self.assertIn("aabbcc112233", all_tags)


if __name__ == "__main__":
    unittest.main()
