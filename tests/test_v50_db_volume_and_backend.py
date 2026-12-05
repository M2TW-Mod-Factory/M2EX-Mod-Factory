import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, db_path, init_schema, resolve_db_backend


class TestDbVolumeAndBackend(unittest.TestCase):
    def test_db_path_env_and_config_override(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig.default(root)
            self.assertEqual(db_path(cfg), (root / "m2ex-data-vault" / "db" / "factory.db").resolve())

            custom_db = root / "independent_db_vol" / "factory.db"
            cfg_file = root / "factory.config.json"
            cfg_file.write_text(
                json.dumps(
                    {
                        "paths": {
                            "data_vault": str(root / "m2ex-data-vault"),
                            "media_vault": str(root / "asset-vault"),
                            "inbox": str(root / "inbox"),
                            "projects": str(root / "projects"),
                            "catalog_db": str(custom_db),
                        },
                        "defaults": {"db_backend": "sqlite"},
                    }
                ),
                encoding="utf-8",
            )
            loaded = FactoryConfig.from_file(cfg_file)
            self.assertEqual(db_path(loaded), custom_db.resolve())
            conn = connect(loaded)
            init_schema(conn)
            conn.close()
            self.assertTrue(custom_db.is_file())

            env_db = root / "env_vol" / "catalog.db"
            with mock.patch.dict(os.environ, {"M2EX_CATALOG_DB": str(env_db)}):
                self.assertEqual(db_path(loaded), env_db.resolve())

    def test_backend_reserves_sql_servers_but_requires_sqlite(self) -> None:
        with mock.patch.dict(os.environ, {"M2EX_DB_BACKEND": "sqlite"}):
            info = resolve_db_backend()
            self.assertEqual(info["backend"], "sqlite")
            self.assertIn("postgres", info["reserved_backends"])

        with mock.patch.dict(os.environ, {"M2EX_DB_BACKEND": "postgres"}):
            with self.assertRaises(NotImplementedError):
                resolve_db_backend()


if __name__ == "__main__":
    unittest.main()
