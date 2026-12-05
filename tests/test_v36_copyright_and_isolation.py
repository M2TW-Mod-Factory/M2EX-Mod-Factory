"""Tests for Phase A Track 2: CopyrightManifest, unit_cards/ isolation, FetchJobManager, and resolve_case_insensitive."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
for _pkg in (ROOT / "packages").iterdir():
    if _pkg.is_dir() and str(_pkg) not in sys.path:
        sys.path.insert(0, str(_pkg))

from m2tw_core.cas import classify_vault, is_derived_unit_card, object_path
from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import CopyrightManifest
from m2tw_indexer import fetch_url
from m2tw_indexer.fetch_url import FetchJobManager, get_fetch_job, list_fetch_jobs
from m2tw_indexer.gc import gc_orphaned_objects
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.reconstruct import reconstruct_mod
from m2tw_linter.validate import validate_mod_dir
from orchestrator.convert import apply_m2ex_normalization
from orchestrator.mod_exporter import compile_mod_from_spec_json
from orchestrator.unit_compiler import compile_unit_specs


class TestV36CopyrightAndIsolation(unittest.TestCase):
    def test_copyright_manifest_contract_and_mod_exporter(self) -> None:
        cm = CopyrightManifest(
            mod_name="vanilla@m2tw",
            generated_at="2026-12-03T12:00:00+00:00",
            entries=[
                {
                    "sha256": "a" * 64,
                    "source_tier": "vanilla",
                    "copyright_status": "verified",
                    "observed_in_mods": ["vanilla@m2tw"],
                    "imported_mod_filename": "data/export_descr_unit.txt",
                    "mod_declared_credits": "CA Vanilla",
                    "generated_at": "2026-12-03T12:00:00+00:00",
                    "attribution": "CA Vanilla",
                }
            ],
        )
        d = cm.to_dict()
        self.assertEqual(d["schema"], "m2ex-copyright-manifest/v1")
        self.assertEqual(d["total_entries"], 1)
        md = cm.to_markdown()
        self.assertIn("vanilla@m2tw", md)
        self.assertIn("CA Vanilla", md)

        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            cfg.ensure_dirs()
            out_dir = Path(td) / "compiled_mod"
            spec = {
                "schema_version": "m2ex.mod_spec.v1",
                "mod_id": "vanilla@m2tw",
                "mod_declared_credits": "Vanilla Base Credits",
                "edu": {
                    "units": [
                        {
                            "record_sha256": "b" * 64,
                            "type": "Peasants",
                            "dictionary": "Peasants",
                            "category": "infantry",
                            "class": "light",
                            "soldier_model": "peasant",
                            "ownership": ["england"],
                        }
                    ]
                },
                "modeldb": {
                    "models": {
                        "peasant": {
                            "record_sha256": "c" * 64,
                            "diffuse_sha256": "d" * 64,
                            "meshes": ["unit_models/peasant.mesh"],
                        }
                    }
                },
            }
            res = compile_mod_from_spec_json(cfg, spec, out_dir)
            json_path = out_dir / "copyright_manifest.json"
            md_path = out_dir / "COPYRIGHT_MANIFEST.md"
            self.assertTrue(json_path.is_file())
            self.assertTrue(md_path.is_file())
            self.assertEqual(res["copyright_manifest_path"], str(json_path))
            manifest_data = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest_data["mod_name"], "vanilla@m2tw")
            shas = {e["sha256"] for e in manifest_data["entries"]}
            self.assertEqual(shas, {"b" * 64, "c" * 64, "d" * 64})
            for entry in manifest_data["entries"]:
                self.assertEqual(entry["source_tier"], "vanilla")
                self.assertEqual(entry["copyright_status"], "verified")
                self.assertEqual(entry["mod_declared_credits"], "Vanilla Base Credits")

    def test_copyright_manifest_in_unit_compiler(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            cfg.ensure_dirs()

            # Create and ingest a minimal source mod with 1 mesh + EDU + modeldb
            src_mod = Path(td) / "src_mod"
            (src_mod / "data" / "unit_models").mkdir(parents=True, exist_ok=True)
            mesh_rel = "unit_models/knight_lod0.mesh"
            (src_mod / "data" / mesh_rel).write_bytes(b"MESH_BYTES")
            (src_mod / "data" / "unit_models" / "battle_models.modeldb").write_text(
                f"22 serialization::archive 3 0 0 1\n6 knight\n1 4\n{len(mesh_rel)} {mesh_rel} 121\n0\n0\n0\n0\n",
                encoding="latin-1",
            )
            (src_mod / "data" / "export_descr_unit.txt").write_text(
                "type             Custom Knight\n"
                "dictionary       Custom_Knight\n"
                "category         infantry\n"
                "class            heavy\n"
                "soldier          knight, 40, 0, 1\n"
                "ownership        england\n",
                encoding="latin-1",
            )
            ingest_mod(src_mod, "testmod", "1.0", cfg, commit=True, notes="Author: TestModder")

            out_dir = Path(td) / "out_mod"
            (out_dir / "data" / "unit_models").mkdir(parents=True, exist_ok=True)
            (out_dir / "data" / "export_descr_unit.txt").write_text("", encoding="latin-1")
            (out_dir / "data" / "unit_models" / "battle_models.modeldb").write_text(
                "22 serialization::archive 3 0 0 0\n",
                encoding="latin-1",
            )
            spec_file = Path(td) / "units_spec.json"
            spec_file.write_text(
                json.dumps(
                    {
                        "added_units": [
                            {
                                "id": "my_knight",
                                "source_asset_id": "testmod__custom_knight",
                                "factions": [{"faction_id": "england"}],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )

            rep = compile_unit_specs([spec_file], out_dir, cfg)
            self.assertEqual(rep.added_edu_entries, 1)
            self.assertTrue((out_dir / "copyright_manifest.json").is_file())
            self.assertTrue((out_dir / "COPYRIGHT_MANIFEST.md").is_file())
            manifest = json.loads((out_dir / "copyright_manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["total_entries"], 1)
            self.assertEqual(manifest["entries"][0]["observed_in_mods"], ["testmod@1.0"])
            self.assertEqual(manifest["entries"][0]["source_tier"], "third_party_mod")
            self.assertEqual(manifest["entries"][0]["mod_declared_credits"], "Author: TestModder")

    def test_unit_cards_physical_vault_isolation(self) -> None:
        self.assertTrue(is_derived_unit_card("data/ui/units/england/#peasant.tga"))
        self.assertTrue(is_derived_unit_card("Data/UI/Unit_Info/france/knight_info.tga"))
        self.assertFalse(is_derived_unit_card("data/ui/mesoamerican/#watchtower.tga"))
        self.assertFalse(is_derived_unit_card("data/ui/hud/panel.tga"))
        # Pure SHA-256 CAS keeps all binary media in `media` (`objects/`)
        self.assertEqual(classify_vault("data/ui/units/england/#peasant.tga", 1024), "media")
        self.assertEqual(classify_vault("data/ui/hud/panel.tga", 1024), "media")
        self.assertEqual(classify_vault("data/export_descr_unit.txt", 1024), "data")

        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            src = Path(td) / "mod_cards"
            (src / "data" / "ui" / "units" / "england").mkdir(parents=True, exist_ok=True)
            (src / "data" / "ui" / "unit_info" / "england").mkdir(parents=True, exist_ok=True)
            (src / "data" / "ui" / "hud").mkdir(parents=True, exist_ok=True)

            card_bytes = b"UNIT_CARD_TGA"
            info_bytes = b"INFO_CARD_TGA"
            hud_bytes = b"HUD_PANEL_TGA"
            (src / "data" / "ui" / "units" / "england" / "#peasant.tga").write_bytes(card_bytes)
            (src / "data" / "ui" / "unit_info" / "england" / "peasant_info.tga").write_bytes(info_bytes)
            (src / "data" / "ui" / "hud" / "panel.tga").write_bytes(hud_bytes)

            rep = ingest_mod(src, "cardmod", "1.0", cfg, commit=True)
            self.assertEqual(rep.unit_card_files, 0)
            self.assertEqual(rep.media_files, 3)

            idx = json.loads((cfg.indexes_dir / "cardmod@1.0.json").read_text(encoding="utf-8"))
            card_meta = idx["files"]["data/ui/units/england/#peasant.tga"]
            info_meta = idx["files"]["data/ui/unit_info/england/peasant_info.tga"]
            hud_meta = idx["files"]["data/ui/hud/panel.tga"]

            self.assertEqual(card_meta["vault"], "media")
            self.assertEqual(info_meta["vault"], "media")
            self.assertEqual(hud_meta["vault"], "media")
            self.assertTrue(object_path(cfg.media_objects_dir, card_meta["sha256"]).is_file())
            self.assertTrue(object_path(cfg.media_objects_dir, info_meta["sha256"]).is_file())
            self.assertTrue(object_path(cfg.media_objects_dir, hud_meta["sha256"]).is_file())

            rec_dir = Path(td) / "reconstructed"
            rec_rep = reconstruct_mod("cardmod@1.0", rec_dir, cfg)
            self.assertEqual(rec_rep.missing_objects, [])
            self.assertEqual(rec_rep.written_files, 3)
            self.assertEqual((rec_dir / "data" / "ui" / "units" / "england" / "#peasant.tga").read_bytes(), card_bytes)

            # GC recognizes live unit_cards without treating them as orphans
            gc_rep = gc_orphaned_objects(cfg, dry_run=True)
            self.assertEqual(gc_rep.live_media_objects, 3)
            self.assertEqual(gc_rep.orphan_media_objects, 0)

    def test_fetch_job_manager_no_global_state(self) -> None:
        self.assertFalse(hasattr(fetch_url, "_JOBS"))
        self.assertFalse(hasattr(fetch_url, "_JOBS_LOCK"))

        mgr1 = FetchJobManager()
        mgr2 = FetchJobManager()
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            with patch.object(fetch_url, "download_mod_url", side_effect=PermissionError("Blocked")):
                job = mgr1.start_job(
                    url="https://example.com/mod.zip",
                    mod_name="sample",
                    version="1.0",
                    config=cfg,
                    auto_ingest=False,
                )
            # Isolated per manager instance
            self.assertIsNotNone(get_fetch_job(job.job_id, manager=mgr1))
            self.assertIsNone(get_fetch_job(job.job_id, manager=mgr2))
            self.assertEqual(len(list_fetch_jobs(manager=mgr1)), 1)
            self.assertEqual(len(list_fetch_jobs(manager=mgr2)), 0)
            self.assertEqual(list_fetch_jobs(), [])

    def test_resolve_case_insensitive_in_validate_and_convert(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            mod = Path(td) / "MixedCaseMod"
            (mod / "Data" / "Text").mkdir(parents=True, exist_ok=True)
            (mod / "Data" / "Sounds").mkdir(parents=True, exist_ok=True)
            (mod / "Data" / "Unit_Models").mkdir(parents=True, exist_ok=True)

            (mod / "Configuration.cfg").write_text("[features]\nmod = mods/old\n", encoding="utf-8")
            (mod / "Data" / "Sounds" / "Events.dat").write_bytes(b"SND")
            (mod / "Data" / "Text" / "export_units.txt").write_text("{peasant}Peasant\n", encoding="utf-8")
            (mod / "Data" / "Unit_Models" / "Battle_Models.modeldb").write_text(
                "22 serialization::archive 3 0 0 0\n",
                encoding="latin-1",
            )
            (mod / "Data" / "Export_Descr_Unit.txt").write_text("", encoding="latin-1")

            conv = apply_m2ex_normalization(mod, "MixedCaseMod", cfg)
            self.assertFalse(conv.needs_sound_cache)
            self.assertEqual(conv.text_files_fixed, ["data/text/export_units.txt"])

            val = validate_mod_dir(mod, cfg)
            self.assertTrue(val.ok, val.errors)
            self.assertEqual(val.warnings, [])


if __name__ == "__main__":
    unittest.main()
