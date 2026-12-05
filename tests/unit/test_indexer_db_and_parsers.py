"""Tests for m2tw-indexer: SQLite schema, CAS ingest/reconstruct, and text/script parsers."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import _classify_asset, connect, init_schema
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.parsers.script_parser import compile_m2tw_script, parse_m2tw_script
from m2tw_indexer.reconstruct import reconstruct_mod


class TestIndexerDBAndParsers(unittest.TestCase):
    def test_db_schema_and_asset_classification(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = FactoryConfig.default(dev_root=Path(tmp))
            conn = connect(config=cfg)
            try:
                init_schema(conn)
                tables = {
                    r[0]
                    for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
                }
                for required in ("mods", "blobs", "files", "atoms", "assets", "asset_relations", "config_records"):
                    self.assertIn(required, tables)
            finally:
                conn.close()

        self.assertEqual(_classify_asset("data/ui/units/hre/#gothic.tga"), ("derived_unit_card", "derived_unit_card"))
        self.assertEqual(_classify_asset("data/scripts/show_me/foo.txt"), ("script_template", "script_template"))
        self.assertEqual(_classify_asset("data/script/main.nut"), ("script_template", "script_template"))
        self.assertEqual(_classify_asset("data/unit_models/knight.mesh"), ("geometry", "core_asset"))

    def test_ingest_and_bit_for_bit_reconstruct(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = FactoryConfig.default(dev_root=root)
            src = root / "sample_mod"
            (src / "data" / "text").mkdir(parents=True, exist_ok=True)
            (src / "data" / "text" / "sample.txt").write_text("hello m2ex\n", encoding="utf-8")

            report = ingest_mod(
                src,
                mod_name="sample",
                version="1.0",
                config=cfg,
                commit=True,
                official_base=True,
            )
            self.assertEqual(report.mod_id, "sample@1.0")
            self.assertEqual(report.total_scanned, 1)

            out = root / "restored"
            rec = reconstruct_mod("sample@1.0", out, config=cfg, mode="raw", verify=True)
            self.assertEqual(rec.mode, "raw")
            self.assertEqual((out / "data" / "text" / "sample.txt").read_text(encoding="utf-8"), "hello m2ex\n")

    def test_m2tw_script_parser_roundtrip(self) -> None:
        script_txt = (
            "script\n"
            "monitor_event PreFactionTurnStart FactionIsLocal\n"
            "    if I_TurnNumber = 5\n"
            "        add_money england, 1000\n"
            "    end_if\n"
            "end_monitor\n"
            "end_script\n"
        )
        parsed = parse_m2tw_script(script_txt)
        self.assertTrue(parsed["balance"]["valid"])
        rebuilt = compile_m2tw_script(parsed["template"], parsed["params"])
        self.assertEqual(rebuilt, script_txt)


if __name__ == "__main__":
    unittest.main()
