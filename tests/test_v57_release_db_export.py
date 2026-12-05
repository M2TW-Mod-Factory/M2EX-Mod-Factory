import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from scripts.export_release_db import export_clean_release_db


class TestReleaseDbExport(unittest.TestCase):
    def test_strips_third_party_mods_and_personal_projects(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            src = tmp_path / "src.db"
            out = tmp_path / "release.db"
            conn = sqlite3.connect(str(src))
            conn.executescript(
                """
                CREATE TABLE mods (mod_id TEXT PRIMARY KEY, name TEXT, tier TEXT, root_path TEXT);
                CREATE TABLE files (mod_id TEXT, rel_path TEXT, sha256 TEXT);
                CREATE TABLE mod_record_refs (mod_id TEXT, rel_path TEXT, kind TEXT, record_key TEXT, record_sha256 TEXT, source_file_sha256 TEXT);
                CREATE TABLE config_records (record_sha256 TEXT PRIMARY KEY, engine TEXT, kind TEXT, record_key TEXT, doc_json TEXT);
                CREATE TABLE unit_sources (mod_id TEXT, unit_id TEXT);
                CREATE TABLE asset_mod_refs (mod_id TEXT, asset_id TEXT);
                CREATE TABLE projects (project_id TEXT);
                CREATE TABLE layers (layer_id TEXT);
                CREATE TABLE layer_overrides (override_id TEXT);
                CREATE TABLE validations (val_id TEXT);

                INSERT INTO mods VALUES ('vanilla@m2tw', 'vanilla', 'official_base', 'E:\\Steam\\M2TW');
                INSERT INTO mods VALUES ('m2ex@1.5.3.0', 'm2ex', 'm2ex_ext', 'E:\\Steam\\M2EX');
                INSERT INTO mods VALUES ('rocss@community', 'rocss', 'community_mod', 'E:\\Steam\\ROCSS');
                INSERT INTO files VALUES ('vanilla@m2tw', 'data/world/maps/base/descr_regions.txt', 'abc');
                INSERT INTO files VALUES ('rocss@community', 'data/export_descr_unit.txt', 'def');
                INSERT INTO projects VALUES ('my_secret_proj');
                """
            )
            conn.commit()
            conn.close()

            res = export_clean_release_db(src, out, bake_region_coords=False)
            self.assertEqual(sorted(res["kept_mods"]), ["m2ex@1.5.3.0", "vanilla@m2tw"])
            self.assertEqual(res["removed_mods"], ["rocss@community"])

            check = sqlite3.connect(str(out))
            self.assertEqual(check.execute("SELECT root_path FROM mods WHERE mod_id='vanilla@m2tw'").fetchone()[0], "")
            self.assertEqual(check.execute("SELECT count(*) FROM files").fetchone()[0], 1)
            self.assertEqual(check.execute("SELECT count(*) FROM projects").fetchone()[0], 0)
            check.close()


if __name__ == "__main__":
    unittest.main()
