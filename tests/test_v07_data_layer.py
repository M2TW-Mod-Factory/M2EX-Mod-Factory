"""Unit tests for v0.7 data layer: canonical ids, schema gate, SQLite rebuild, migration, compose cache, E2E experiment."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_indexer import db as fdb
from m2tw_core.canonical import canonical_json, canonical_sha256
from m2tw_studio.compose_cache import composite_cached
from m2tw_core.config import FactoryConfig
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.migrate import migrate_indexes_to_v2, preflight_cas
from m2tw_core.schema_check import validate


def _cfg(root: Path) -> FactoryConfig:
    cfg = FactoryConfig(
        factory_root=root / "factory",
        data_vault=root / "data_vault",
        media_vault=root / "media_vault",
        inbox_dir=root / "inbox",
        projects_dir=root / "projects",
    )
    cfg.ensure_dirs()
    return cfg


class TestV07DataLayer(unittest.TestCase):
    def test_canonical_json_is_order_and_format_independent(self) -> None:
        a = {"b": 1.0, "a": [1, 2], "c": "é"}
        b = {"c": "e\u0301", "a": [1, 2], "b": 1}
        self.assertEqual(canonical_json(a), canonical_json(b))
        self.assertEqual(canonical_sha256(a), canonical_sha256(b))
        self.assertEqual(canonical_sha256({"x": 1, "t": "now"}, exclude_keys=["t"]), canonical_sha256({"x": 1}))
        with self.assertRaises(ValueError):
            canonical_json({"v": float("nan")})

    def test_schema_validator_subset(self) -> None:
        good = {"_v": 1, "engine": "m2ex", "unit_key": "k", "stats": {"soldiers": 40}, "anim_set": ["fs_x"], "atoms": [], "culture_tags": ["a"], "recruitable": True}
        self.assertEqual(validate(good, "core/unit.schema.json"), [])
        bad = dict(good, engine="BAD ENGINE", anim_set=["nope"])
        rules = {i.rule for i in validate(bad, "core/unit.schema.json")}
        self.assertIn("pattern", rules)
        missing = {k: v for k, v in good.items() if k != "stats"}
        self.assertTrue(any(i.rule == "required" for i in validate(missing, "core/unit.schema.json")))

    def test_index_migration_preflight_and_rebuild(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = _cfg(root)
            src = root / "mod" / "data"
            (src / "text").mkdir(parents=True)
            (src / "text" / "a.txt").write_text("hello", encoding="utf-8")
            (src / "m.bin").write_bytes(b"\x00\x01binary")
            ingest_mod(root / "mod", "T", "1", cfg, commit=True)

            # Simulate a legacy v1 index and migrate it
            ip = cfg.indexes_dir / "T@1.json"
            idx = json.loads(ip.read_text(encoding="utf-8"))
            legacy = {k: v for k, v in idx.items() if k not in ("schema_version", "engine")}
            legacy["schema"] = "m2ex-mod-index/v1"
            ip.write_text(json.dumps(legacy), encoding="utf-8")
            dry = migrate_indexes_to_v2(cfg, commit=False)
            self.assertEqual(dry["upgraded"], ["T@1"])
            self.assertNotIn("schema_version", json.loads(ip.read_text(encoding="utf-8")))
            migrate_indexes_to_v2(cfg, commit=True)
            up = json.loads(ip.read_text(encoding="utf-8"))
            self.assertEqual((up["schema_version"], up["engine"], up["schema"]), (2, "m2ex", "m2ex-mod-index/v2"))
            self.assertEqual(up["files"], idx["files"])
            self.assertEqual(validate(up, "core/index.schema.json"), [])
            self.assertEqual(migrate_indexes_to_v2(cfg, commit=True)["upgraded"], [])

            pre = preflight_cas(cfg)
            self.assertTrue(pre["ok"])

            res = fdb.rebuild_db(cfg)
            self.assertEqual((res["mods"], res["files"], res["blobs"]), (1, 2, 2))
            conn = fdb.connect(cfg, readonly=True)
            self.assertEqual(conn.execute("SELECT engine FROM mods").fetchone()[0], "m2ex")
            with self.assertRaises(Exception):
                conn.execute("DELETE FROM mods")  # read-only connection
            conn.close()

            # Break one object: preflight must flag it
            sha = next(iter(up["files"].values()))["sha256"]
            for p in list(cfg.data_objects_dir.rglob(sha)) + list(cfg.media_objects_dir.rglob(sha)):
                p.chmod(0o666)
                p.unlink()
            self.assertFalse(preflight_cas(cfg)["ok"])

    def test_compose_cache_runs_composer_once_per_joint_key(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = _cfg(Path(td))
            calls: list[int] = []

            def compose() -> bytes:
                calls.append(1)
                return b"PNG-BYTES"

            p1, hit1 = composite_cached(cfg, "a" * 64, "b" * 64, compose, {"box": [0, 0, 1, 1]})
            p2, hit2 = composite_cached(cfg, "a" * 64, "b" * 64, compose, {"box": [0, 0, 1, 1]})
            p3, hit3 = composite_cached(cfg, "a" * 64, "c" * 64, compose, {"box": [0, 0, 1, 1]})
            self.assertEqual((hit1, hit2, hit3), (False, True, False))
            self.assertEqual(p1, p2)
            self.assertNotEqual(p1, p3)
            self.assertEqual(len(calls), 2)

    def test_e2e_three_units_experiment(self) -> None:
        from tests.e2e_three_units_helper import run_experiment

        out = run_experiment(verbose=False)
        failed = [c for c in out["checks"] if not c["ok"]]
        self.assertEqual(failed, [], failed)
        self.assertGreaterEqual(out["passed"], 25)


if __name__ == "__main__":
    unittest.main()
