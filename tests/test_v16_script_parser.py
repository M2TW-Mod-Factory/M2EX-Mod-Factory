"""Unit tests for v1.6 M2TW script parsing, balance validation, and lossless parameterization."""

from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_indexer.parsers.script_parser import (
    compile_m2tw_script,
    parse_m2tw_script,
    parse_m2tw_script_file,
    validate_m2tw_script_balance,
)

_SHOW_ME_EXCERPT = (
    "script\r\n"
    "\tdeclare_show_me\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t;This is a show me script\r\n"
    "\tdeclare_counter abandon\t\t\t\t\t\t\t\t\t\t\t\t\t;Track whether the advice scroll is displayed\r\n"
    "\r\n"
    "\tmonitor_event ScrollClosed ScrollClosed own_settlement_info_scroll\t\t;Catch the scroll closing\r\n"
    "\t\tset_counter abandon 1\r\n"
    "\tend_monitor\r\n"
    "\r\n"
    "\tmonitor_conditions I_CompareCounter abandon = 1\r\n"
    "\t\tterminate_script\r\n"
    "\tend_monitor\r\n"
    "\r\n"
    "\tif I_ScrollOpen own_settlement_info_scroll\r\n"
    "\t\twait 3\r\n"
    "\tend_if\r\n"
    "end_script\r\n"
)

_CAMPAIGN_EXCERPT = (
    ";\r\n"
    "; Campaign script excerpt\r\n"
    ";\r\n"
    "script\r\n"
    "\tdeclare_counter mongols_yerevan\r\n"
    "\tfreeze_faction_ai aztecs\r\n"
    "\r\n"
    "\tmonitor_event EventCounter EventCounterType mongols_invasion\r\n"
    "\t\tand EventCounter > 0\r\n"
    "\t\tif I_EventCounter mongols_invasion == 1\r\n"
    "\t\t\tadd_events\r\n"
    "\t\t\t\tevent\temergent_faction\tmongols\r\n"
    "\t\t\t\tdate\t0\r\n"
    "\t\t\t\tregion \tYerevan_Province\r\n"
    "\t\t\t\tmovie\tevent/mongols_invade.bik\r\n"
    "\t\t\tend_add_events\r\n"
    "\t\tend_if\r\n"
    "\t\tif I_CharacterTypeNearTile mongols named_character, 20 278, 101\r\n"
    "\t\t\tset_counter mongols_yerevan 1\r\n"
    "\t\tend_if\r\n"
    "\t\tspawn_army\r\n"
    "\t\t\tfaction mongols\r\n"
    "\t\t\tcharacter\tJebe, named character, age 30, x 292, y 166, family\t;command 8\r\n"
    "\t\t\tunit\t\tMongol Bodyguard\t\texp 6 armour 0 weapon_lvl 0\r\n"
    "\t\tend\r\n"
    "\tend_monitor\r\n"
    "end_script\r\n"
)


class TestV16ScriptParser(unittest.TestCase):
    def test_roundtrip_fidelity_on_vanilla_excerpts(self) -> None:
        for text in (_SHOW_ME_EXCERPT, _CAMPAIGN_EXCERPT):
            parsed = parse_m2tw_script(text)
            self.assertTrue(parsed["balance"]["valid"], parsed["balance"]["errors"])
            rebuilt = compile_m2tw_script(parsed["template"], parsed["params"])
            self.assertEqual(rebuilt, text)

        camp = parse_m2tw_script(_CAMPAIGN_EXCERPT)
        self.assertEqual(camp["counters"], ["mongols_yerevan"])
        self.assertEqual(len(camp["monitors"]), 1)
        self.assertEqual(camp["monitors"][0]["if_count"], 2)
        self.assertIn("aztecs", camp["literals"]["factions"])
        self.assertIn("mongols", camp["literals"]["factions"])
        self.assertIn("Yerevan_Province", camp["literals"]["settlements"])
        self.assertIn("Mongol Bodyguard", camp["literals"]["units"])
        self.assertGreaterEqual(len(camp["comments"]), 4)

    def test_parameter_override_synthesis_and_missing_key(self) -> None:
        parsed = parse_m2tw_script(_CAMPAIGN_EXCERPT)
        overrides = dict(parsed["params"])

        # Override faction, settlement, unit, and numeric literals
        for k, meta in parsed["param_meta"].items():
            if meta["kind"] == "faction" and overrides[k] == "mongols":
                overrides[k] = "timurids"
            elif meta["kind"] == "settlement" and overrides[k] == "Yerevan_Province":
                overrides[k] = "Baghdad_Province"
            elif meta["kind"] == "unit" and overrides[k] == "Mongol Bodyguard":
                overrides[k] = "Mamluk Heavy Cavalry"
            elif k == "unit_exp_1":
                overrides[k] = "9"

        synthesized = compile_m2tw_script(parsed["template"], overrides)
        self.assertIn("faction timurids", synthesized)
        self.assertIn("region \tBaghdad_Province", synthesized)
        self.assertIn("unit\t\tMamluk Heavy Cavalry\t\texp 9 armour 0 weapon_lvl 0", synthesized)
        # Comments and structure remain intact
        self.assertIn(";command 8", synthesized)
        self.assertTrue(validate_m2tw_script_balance(synthesized)["valid"])

        # Missing parameter must raise KeyError
        incomplete = dict(parsed["params"])
        first_key = next(iter(incomplete))
        del incomplete[first_key]
        with self.assertRaises(KeyError):
            compile_m2tw_script(parsed["template"], incomplete)

    def test_monitor_event_and_block_balance_validation(self) -> None:
        unclosed = (
            "script\n"
            "\tmonitor_event ScrollClosed ScrollClosed own_settlement_info_scroll\n"
            "\t\tset_counter abandon 1\n"
            "end_script\n"
        )
        res_unclosed = validate_m2tw_script_balance(unclosed)
        self.assertFalse(res_unclosed["valid"])
        self.assertTrue(any("unclosed 'monitor_event'" in e for e in res_unclosed["errors"]))

        extra_end = "script\n\tend_monitor\nend_script\n"
        res_extra = validate_m2tw_script_balance(extra_end)
        self.assertFalse(res_extra["valid"])
        self.assertTrue(any("unexpected 'end_monitor'" in e for e in res_extra["errors"]))

        mismatched = (
            "script\n"
            "\tmonitor_event TurnStart TrueCondition\n"
            "\t\tif I_TurnNumber > 1\n"
            "\tend_monitor\n"
            "end_script\n"
        )
        res_mismatch = validate_m2tw_script_balance(mismatched)
        self.assertFalse(res_mismatch["valid"])
        self.assertTrue(any("closes 'if'" in e for e in res_mismatch["errors"]))

    def test_parse_m2tw_script_file_and_vault_corpus(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample_script.txt"
            p.write_bytes(_SHOW_ME_EXCERPT.encode("utf-8"))
            parsed = parse_m2tw_script_file(p)
            self.assertEqual(compile_m2tw_script(parsed["template"], parsed["params"]), _SHOW_ME_EXCERPT)

        # If the local vanilla vault is present, verify 100% roundtrip across all 29 script_templates + campaign_script
        vault_db = Path(__file__).resolve().parents[2] / "m2ex-data-vault" / "db" / "factory.db"
        objects_dir = vault_db.parent.parent / "objects"
        if vault_db.is_file() and objects_dir.is_dir():
            conn = sqlite3.connect(vault_db)
            try:
                rows = conn.execute(
                    """
                    SELECT DISTINCT a.sha256, r.rel_path
                    FROM assets a
                    JOIN asset_mod_refs r ON a.sha256 = r.sha256
                    WHERE (a.role_tag = 'script_template'
                       OR r.rel_path LIKE '%campaign_script.txt')
                      AND lower(r.rel_path) NOT LIKE '%.nut'
                    ORDER BY r.rel_path
                    """
                ).fetchall()
            finally:
                conn.close()
            self.assertGreaterEqual(len(rows), 29)
            for sha, rel_path in rows:
                obj = objects_dir / sha[:2] / sha
                if not obj.is_file():
                    continue
                raw_txt = obj.read_bytes().decode("utf-8", errors="replace")
                res = parse_m2tw_script(raw_txt)
                self.assertTrue(res["balance"]["valid"], f"{rel_path}: {res['balance']['errors']}")
                self.assertEqual(
                    compile_m2tw_script(res["template"], res["params"]),
                    raw_txt,
                    f"Roundtrip failed for {rel_path}",
                )


if __name__ == "__main__":
    unittest.main()
