"""Unit tests for v3.5 table-driven db.py config dispatch and m2ex_configs/sounds/voice_semantics wiring."""

from __future__ import annotations

import ast
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.config import FactoryConfig
from m2tw_indexer import db as fdb
from m2tw_indexer.ingest import ingest_mod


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


def _max_ast_depth(node: ast.AST, depth: int = 0) -> int:
    block_types = (ast.If, ast.For, ast.While, ast.With, ast.Try, ast.AsyncFor, ast.AsyncWith)
    cur = depth + 1 if isinstance(node, block_types) else depth
    best = cur
    for child in ast.iter_child_nodes(node):
        best = max(best, _max_ast_depth(child, cur))
    return best


class TestV35DbTableDispatch(unittest.TestCase):
    def test_table_driven_dispatch_structure_and_shallow_nesting(self) -> None:
        self.assertGreaterEqual(len(fdb.CONFIG_DISPATCH_TABLE), 28)
        kinds = {spec.kind for spec in fdb.CONFIG_DISPATCH_TABLE}
        for expected in (
            "mount",
            "skeleton",
            "modeldb",
            "edu",
            "edb",
            "culture",
            "faction",
            "belief",
            "building_battle",
            "worldpkgdesc",
            "world",
            "descr_strat",
            "region",
            "resource",
            "climate",
            "trait",
            "ancillary",
            "unit_text",
            "name_text",
            "vnv_text",
            "projectile",
            "engine",
            "mounted_engine",
            "campaign_ai_ex",
            "water_ex",
            "water_effects_ex",
            "strategy_lighting_ex",
            "sounds",
        ):
            self.assertIn(expected, kinds)

        # Verify _match_config_spec routing & exclusions
        self.assertEqual(fdb._match_config_spec("data/descr_campaign_ai_db_ex.xml").kind, "campaign_ai_ex")
        self.assertEqual(fdb._match_config_spec("data/descr_water_ex.txt").kind, "water_ex")
        self.assertEqual(fdb._match_config_spec("data/descr_water_effects_ex.txt").kind, "water_effects_ex")
        self.assertEqual(fdb._match_config_spec("data/descr_strategy_lighting_ex.txt").kind, "strategy_lighting_ex")
        self.assertEqual(fdb._match_config_spec("data/descr_sounds_units.txt").kind, "sounds")
        self.assertEqual(fdb._match_config_spec("data/export_descr_sounds_units_voice.txt").kind, "sounds")
        self.assertIsNone(fdb._match_config_spec("data/descr_sounds_db.xml"))
        self.assertIsNone(fdb._match_config_spec("data/descr_names.txt"))

        # Verify _ingest_config_records AST nesting depth is shallow (<= 5)
        db_src = Path(fdb.__file__).read_text(encoding="utf-8")
        tree = ast.parse(db_src)
        fn_node = next(
            n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "_ingest_config_records"
        )
        self.assertLessEqual(_max_ast_depth(fn_node), 5)

    def test_synthetic_m2ex_sounds_and_voice_semantics_wiring(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = _cfg(root)
            d = root / "mod_src" / "data"
            (d / "textures" / "water").mkdir(parents=True)
            (d / "sounds" / "voice" / "human").mkdir(parents=True)

            for rel in (
                "textures/water/ocean_diffuse.tga",
                "textures/water/splash_fx.tga",
                "textures/water/strat_env.dds",
                "sounds/voice/human/attack_01.mp3",
            ):
                (d / rel).write_bytes(f"DUMMY:{rel}".encode("utf-8"))

            (d / "descr_sm_factions.txt").write_text(
                "faction england\nculture northern_european\nreligion catholic\n",
                encoding="utf-8",
            )
            (d / "export_descr_unit.txt").write_text(
                "\n".join([
                    "type            Test Spearmen",
                    "dictionary      test_spearmen",
                    "category        infantry",
                    "class           spearmen",
                    "voice_type      Light",
                    "soldier         test_spearmen, 40, 0, 1",
                ]) + "\n",
                encoding="utf-8",
            )
            (d / "descr_campaign_ai_db_ex.xml").write_text(
                """<root>
  <ltgd_enable value="true" />
  <faction_ai_label name="england">
    <defend_decisions>
      <decision_entry>
        <min_entry turn="1" />
      </decision_entry>
    </defend_decisions>
  </faction_ai_label>
</root>
""",
                encoding="utf-8",
            )
            (d / "descr_water_ex.txt").write_text(
                """default
{
    diffuse_texture data/textures/water/ocean_diffuse.tga
    wave_height 0.5
}
""",
                encoding="utf-8",
            )
            (d / "descr_water_effects_ex.txt").write_text(
                """effect splash
{
    type particle
    {
        particle_texture data/textures/water/splash_fx.tga
    }
}
""",
                encoding="utf-8",
            )
            (d / "descr_strategy_lighting_ex.txt").write_text(
                "sun_intensity 1.25\nenv_texture data/textures/water/strat_env.dds\n",
                encoding="utf-8",
            )
            (d / "descr_sounds_accents.txt").write_text(
                "accent English\nfactions england\n",
                encoding="utf-8",
            )
            (d / "descr_sounds.txt").write_text(
                "include descr_sounds_accents.txt\n",
                encoding="utf-8",
            )
            (d / "export_descr_sounds_units_voice.txt").write_text(
                """BANK: unit_voice
accent English
class light
vocal Unit_Attack confirm
unit Test Spearmen
event
    folder data/sounds/voice/human
    attack_01.mp3
end
""",
                encoding="utf-8",
            )

            ingest_mod(root / "mod_src", "v35_test_mod", "m2tw", cfg, official_base=False, commit=True)
            fdb.rebuild_db(cfg, include_catalog_units=False)

            conn = fdb.connect(cfg, readonly=True)
            try:
                counts = {
                    r["kind"]: r["cnt"]
                    for r in conn.execute("SELECT kind, COUNT(*) AS cnt FROM config_records GROUP BY kind").fetchall()
                }
                for kind in (
                    "campaign_ai_ex",
                    "water_ex",
                    "water_effects_ex",
                    "strategy_lighting_ex",
                    "sounds",
                    "voice_semantics",
                ):
                    self.assertGreater(counts.get(kind, 0), 0, f"Missing config_records kind={kind}")

                vs_row = conn.execute(
                    "SELECT doc_json FROM config_records WHERE kind='voice_semantics' AND record_key='unit_attack'"
                ).fetchone()
                self.assertIsNotNone(vs_row)
                vs_doc = json.loads(vs_row["doc_json"])
                self.assertEqual(vs_doc["vocal_key"], "Unit_Attack")
                self.assertTrue(vs_doc["semantic_intent"])
                self.assertEqual(vs_doc["sample_count"], 1)

                non_sha256 = conn.execute(
                    "SELECT COUNT(*) FROM asset_relations WHERE LENGTH(parent_sha256) != 64 OR LENGTH(child_sha256) != 64"
                ).fetchone()[0]
                self.assertEqual(non_sha256, 0)

                rel_types = {
                    r["relation_type"]
                    for r in conn.execute("SELECT DISTINCT relation_type FROM asset_relations").fetchall()
                }
                for expected_rel in (
                    "configures_faction_ai",
                    "uses_water_texture",
                    "uses_water_effect_texture",
                    "uses_lighting_asset",
                    "includes_sound_config",
                    "uses_audio_sample",
                    "maps_voice_accent",
                    "defines_vocal_event",
                    "uses_sound_event",
                ):
                    self.assertIn(expected_rel, rel_types, f"Missing relation_type {expected_rel}")
            finally:
                conn.close()

    def test_factory_db_has_m2ex_sounds_and_voice_semantics(self) -> None:
        db_file = Path(r"D:\M2TW_Dev\m2ex-data-vault\db\factory.db")
        if not db_file.is_file():
            self.skipTest("D:\\M2TW_Dev\\m2ex-data-vault\\db\\factory.db not present")

        conn = sqlite3.connect(f"file:{db_file}?mode=ro", uri=True)
        try:
            counts = {
                r[0]: r[1]
                for r in conn.execute("SELECT kind, COUNT(*) FROM config_records GROUP BY kind").fetchall()
            }
            for kind in (
                "campaign_ai_ex",
                "water_ex",
                "water_effects_ex",
                "strategy_lighting_ex",
                "sounds",
                "voice_semantics",
            ):
                self.assertGreater(counts.get(kind, 0), 0, f"factory.db missing kind={kind}")

            non_sha256 = conn.execute(
                "SELECT COUNT(*) FROM asset_relations WHERE LENGTH(parent_sha256) != 64 OR LENGTH(child_sha256) != 64"
            ).fetchone()[0]
            self.assertEqual(non_sha256, 0)
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
