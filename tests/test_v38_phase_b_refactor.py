"""Unit tests for v3.8 Phase B Track 1: TargetProfile, linter UTF-16LE/CRLF, and clean boundaries."""

from __future__ import annotations

import ast
import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from m2tw_core.target_profile import TargetProfile, list_target_profiles, load_target_profile
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.reconstruct import reconstruct_mod
from m2tw_linter.limits_audit import audit_mod_limits
from m2tw_linter.linter import lint_mod_dir, lint_utf16le_crlf
from m2tw_studio.composer_service import _resolve_mount_bundle_info, _resolve_sha256_bundle_relations


class TestV38PhaseBRefactor(unittest.TestCase):
    def test_target_profile_vanilla_and_m2ex(self) -> None:
        self.assertEqual(list_target_profiles(), ("vanilla_1.5", "m2ex_1.5.3.0"))

        van = load_target_profile("vanilla_1.5")
        self.assertIsInstance(van, TargetProfile)
        self.assertEqual(van.runtime, "vanilla")
        self.assertEqual(van.engine_version, "1.5")
        self.assertFalse(van.supports_squirrel)
        self.assertFalse(van.supports_ex_configs)
        self.assertEqual(van.max_factions, 31)
        self.assertEqual(van.max_units_per_army, 20)
        self.assertEqual(van.max_edu_unit_types, 500)
        self.assertEqual(van.max_cultures, 7)
        self.assertEqual(van.max_religions, 6)
        self.assertEqual(van.max_battle_teams, 2)
        self.assertEqual(van.max_players_per_team, 4)
        self.assertEqual(van.max_blood_pool_limit, 192)
        self.assertEqual(van.short_hash_len, 12)
        self.assertEqual(van.ex_schemas, ())

        m2ex = load_target_profile("m2ex_1.5.3.0")
        self.assertEqual(m2ex.runtime, "m2ex")
        self.assertTrue(m2ex.supports_squirrel)
        self.assertTrue(m2ex.supports_ex_configs)
        self.assertIsNone(m2ex.max_factions)
        self.assertEqual(m2ex.max_units_per_army, 40)
        self.assertIsNone(m2ex.max_edu_unit_types)
        self.assertEqual(m2ex.max_battle_teams, 8)
        self.assertEqual(m2ex.max_players_per_team, 7)
        self.assertEqual(m2ex.max_blood_pool_limit, 2048)
        self.assertIn("descr_ex.txt", m2ex.ex_schemas)
        self.assertEqual(m2ex.to_dict()["profile_id"], "m2ex_1.5.3.0")

        with self.assertRaises(ValueError):
            load_target_profile("unknown_engine")

        with tempfile.TemporaryDirectory() as td:
            pdir = Path(td)
            (pdir / "m2ex_1.5.3.0.json").write_text(json.dumps({"short_hash_len": 16}), encoding="utf-8")
            custom = load_target_profile("m2ex_1.5.3.0", profiles_dir=pdir)
            self.assertEqual(custom.short_hash_len, 16)

    def test_linter_utf16le_bom_and_crlf_export_units(self) -> None:
        self.assertEqual(lint_utf16le_crlf(b"\xff\xfe" + "{u}Unit\r\n".encode("utf-16-le")), [])

        no_bom = lint_utf16le_crlf(b"{u}Unit\r\n")
        self.assertEqual([i.rule_id for i in no_bom], ["text.missing_utf16le_bom"])

        lf_only = lint_utf16le_crlf(b"\xff\xfe" + "{u}Unit\n".encode("utf-16-le"))
        self.assertEqual([i.rule_id for i in lf_only], ["text.non_crlf_line_endings"])

        with tempfile.TemporaryDirectory() as td:
            mod = Path(td) / "mod"
            (mod / "data" / "text").mkdir(parents=True)
            (mod / "data" / "text" / "export_units.txt").write_bytes(b"\xff\xfe" + "{u}Unit\n".encode("utf-16-le"))
            rep = lint_mod_dir(mod)
            self.assertFalse(rep.is_valid)
            self.assertIn("text.non_crlf_line_endings", [i.rule_id for i in rep.issues])

            (mod / "data" / "text" / "export_units.txt").write_bytes(b"\xff\xfe" + "{u}Unit\r\n".encode("utf-16-le"))
            rep_ok = lint_mod_dir(mod)
            self.assertTrue(rep_ok.is_valid)

    def test_reconstruct_has_no_orchestrator_import_and_accepts_callback(self) -> None:
        rec_path = Path(__file__).resolve().parents[1] / "packages" / "m2tw-indexer" / "m2tw_indexer" / "reconstruct.py"
        tree = ast.parse(rec_path.read_text(encoding="utf-8"))
        imported: list[str] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.append(node.module)
        self.assertFalse(any(m.startswith(("orchestrator", "shells")) for m in imported), f"Cross-layer import found: {imported}")

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig(
                factory_root=root / "factory",
                data_vault=root / "data_vault",
                media_vault=root / "media_vault",
                inbox_dir=root / "inbox",
                projects_dir=root / "projects",
            )
            cfg.ensure_dirs()
            src = root / "src_mod"
            (src / "data").mkdir(parents=True)
            (src / "data" / "descr_cultures.txt").write_text("culture western_european\n", encoding="utf-8")
            ingest_mod(src, "CbMod", "1.0", cfg, commit=True)

            called: list[str] = []

            def _fake_normalizer(out_dir: Path, name: str, _cfg: FactoryConfig, *, source_label: str, **_kw: object) -> dict[str, object]:
                called.append(f"{name}:{source_label}")
                return {"ok": True, "mod_dir": str(out_dir)}

            rep = reconstruct_mod("CbMod@1.0", root / "out_mod", cfg, mode="m2ex", post_normalize_fn=_fake_normalizer)
            self.assertEqual(rep.mode, "m2ex")
            self.assertEqual(rep.m2ex_report, {"ok": True, "mod_dir": str((root / "out_mod").resolve())})
            self.assertEqual(called, ["out_mod:CbMod@1.0"])

    def test_limits_audit_refactored_behavior(self) -> None:
        rep_van = audit_mod_limits({"factions": 35, "ex_files": ["data/descr_ex.txt"]}, target_runtime="vanilla")
        self.assertFalse(rep_van.is_valid)
        rule_ids = {i.rule_id for i in rep_van.issues}
        self.assertIn("limits.vanilla_faction_cap", rule_ids)
        self.assertIn("limits.vanilla_m2ex_feature_unsupported", rule_ids)

        rep_ex = audit_mod_limits({"factions": 35, "descr_ex": {"max_factions": 35}, "units_per_army": 40}, target_runtime="m2ex")
        self.assertTrue(rep_ex.is_valid)

    def test_composer_service_extracted_helpers(self) -> None:
        conn = sqlite3.connect(":memory:")
        conn.execute("CREATE TABLE asset_relations (parent_sha256 TEXT, relation_type TEXT, faction TEXT, child_sha256 TEXT)")
        conn.execute("CREATE TABLE files (sha256 TEXT, rel_path TEXT)")
        conn.execute("CREATE TABLE config_records (kind TEXT, record_sha256 TEXT, doc_json TEXT)")

        mesh_sha = hashlib.sha256(b"mesh").hexdigest()
        diff_sha = hashlib.sha256(b"diff").hexdigest()
        norm_sha = hashlib.sha256(b"norm").hexdigest()
        conn.execute("INSERT INTO asset_relations VALUES ('p1', 'uses_soldier_mesh', '', ?)", (mesh_sha,))
        conn.execute("INSERT INTO asset_relations VALUES ('p1', 'uses_diffuse', 'england', ?)", (diff_sha,))
        conn.execute("INSERT INTO asset_relations VALUES ('p1', 'uses_normal', 'england', ?)", (norm_sha,))
        conn.execute("INSERT INTO files VALUES (?, 'data/unit_models/textures/knight.tga.dds')", (diff_sha,))

        rel = _resolve_sha256_bundle_relations(conn, mesh_sha, "data/unit_models/knight_lod0.mesh", is_mount_mesh=False)
        self.assertEqual(rel["tex_sha"], diff_sha)
        self.assertEqual(rel["norm_tex_sha"], norm_sha)
        self.assertEqual(len(rel["available_textures"]), 1)

        conn.execute(
            "INSERT INTO config_records VALUES ('mount', 'msha1', ?)",
            (json.dumps({"type": "armoured horse", "model": "armoured_horse", "class": "horse", "rider_offset": [0.0, 0.4, 0.7]}),),
        )
        minfo = _resolve_mount_bundle_info(conn, "data/unit_models/mounts/mount_armored_horse_lod0.mesh", "mount_armored_horse", "armored_horse")
        self.assertEqual(minfo["source"], "db:config_records")
        self.assertEqual(minfo["mount_type"], "armoured horse")
        self.assertEqual(minfo["rider_offset"], [0.0, 0.4, 0.7])
        conn.close()
