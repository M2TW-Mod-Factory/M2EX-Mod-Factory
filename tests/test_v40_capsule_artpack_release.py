"""End-to-end tests for Phase B Track 3: Unit Capsule, Art Pack, and Mod Release Packager."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
for _pkg in (ROOT / "packages").iterdir():
    if _pkg.is_dir() and str(_pkg) not in sys.path:
        sys.path.insert(0, str(_pkg))

from PIL import Image

from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import ModelDBPatch
from orchestrator.release_packager import (
    export_art_pack,
    export_unit_capsule,
    package_mod_release,
)


def _make_sample_modeldb_block(model_name: str, mesh_rel: str, tex_rel: str, faction: str = "england") -> str:
    return "\n".join(
        [
            f"{len(model_name)} {model_name}",
            "1",
            "1",
            f"{len(mesh_rel)} {mesh_rel} 121",
            "1",
            f"{len(faction)} {faction}",
            f"{len(tex_rel)} {tex_rel}",
            "0",
            "0",
            "0",
            "1",
            "4 None",
            f"{len('fs_swordsman')} fs_swordsman",
            "0",
            "1",
            f"{len('fs_swordsman')} fs_swordsman",
            "0",
            "16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002",
        ]
    )


class TestV40CapsuleArtPackRelease(unittest.TestCase):
    def test_export_unit_capsule_end_to_end_and_linter_gate(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            cfg.ensure_dirs()

            # Create a source PNG image for the 32-bit TGA unit card
            src_png = Path(td) / "card_src.png"
            Image.new("RGBA", (128, 128), (180, 40, 40, 220)).save(src_png, format="PNG")

            out_root = Path(td) / "project_out"
            spec = {
                "unit_type": "Royal Guard Halberdiers",
                "dictionary": "royal_guard_halberdiers",
                "model_name": "royal_halberdier",
                "ownership": ["england"],
                "mesh_bytes": b"M2TW_MESH_DATA_V1",
                "texture_bytes": b"M2TW_TEXTURE_DATA_V1",
                "unit_card_image": str(src_png),
                "source_mod": "generated",
                "mod_declared_credits": "M2EX Studio",
            }
            res = export_unit_capsule(cfg, spec, out_root)

            capsule_dir = out_root / "layers" / "02_custom_units"
            self.assertEqual(Path(res["capsule_dir"]), capsule_dir)
            self.assertTrue((capsule_dir / "data" / "unit_models" / "royal_halberdier.mesh").is_file())
            self.assertTrue((capsule_dir / "data" / "unit_models" / "textures" / "royal_halberdier.texture").is_file())
            self.assertTrue((capsule_dir / "data" / "export_descr_unit.txt").is_file())
            self.assertTrue((capsule_dir / "data" / "unit_models" / "battle_models.modeldb").is_file())
            self.assertTrue((capsule_dir / "copyright_manifest.json").is_file())

            # Verify 32-bit RGBA TGA unit card
            tga_path = capsule_dir / "data" / "ui" / "units" / "england" / "#royal_guard_halberdiers.tga"
            self.assertTrue(tga_path.is_file())
            with Image.open(tga_path) as im:
                self.assertEqual(im.mode, "RGBA")
                self.assertEqual(im.size, (160, 210))

            self.assertTrue(res["lint_report"]["is_valid"])
            self.assertEqual(res["modeldb_patch"]["unit_name"], "royal_halberdier")

            # Verify m2tw-linter gate rejects broken ModelDBPatch (missing mesh / char mismatch)
            bad_spec = dict(spec)
            bad_spec["modeldb_patch"] = ModelDBPatch(
                unit_name="royal_halberdier",
                raw_block="999 royal_halberdier\n1\n1\n28 unit_models/missing_one.mesh 121\n0\n0\n0\n0",
            )
            with self.assertRaises(ValueError):
                export_unit_capsule(cfg, bad_spec, Path(td) / "bad_out")

    def test_export_art_pack_zip_and_dir_decoupled(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            cfg.ensure_dirs()

            mesh_rel = "unit_models/gothic_knight.mesh"
            tex_rel = "unit_models/textures/gothic_knight.texture"
            snippet = ModelDBPatch(
                unit_name="gothic_knight",
                raw_block=_make_sample_modeldb_block("gothic_knight", mesh_rel, tex_rel, "hre"),
            )
            pack_spec = {
                "pack_name": "Gothic Knights Art Pack",
                "version": "1.2.0",
                "author": "M2EX Art Team",
                "description": "Standalone visual & audio assets",
                "source_mod": "generated",
                "credits": "Original CC-BY-4.0",
                "preview": {"thumbnail": "assets/unit_models/textures/gothic_knight.texture", "tags": ["hre", "knight"]},
                "assets": [
                    {"rel_path": mesh_rel, "bytes": b"MESH_BYTES"},
                    {"rel_path": tex_rel, "bytes": b"TEX_BYTES"},
                    {"rel_path": "models_strat/gothic_castle.cas", "bytes": b"CAS_BYTES"},
                    {"rel_path": "sounds/voice/charge_shout.wav", "bytes": b"RIFF_WAV_BYTES"},
                ],
                "modeldb_snippets": [snippet],
            }

            zip_target = Path(td) / "gothic_art_pack.zip"
            res = export_art_pack(cfg, pack_spec, zip_target)
            self.assertTrue(zip_target.is_file())
            self.assertEqual(res["metadata"]["decoupled_from_campaign"], True)

            with zipfile.ZipFile(zip_target, "r") as zf:
                names = set(zf.namelist())
                self.assertIn("assets/unit_models/gothic_knight.mesh", names)
                self.assertIn("assets/unit_models/textures/gothic_knight.texture", names)
                self.assertIn("assets/models_strat/gothic_castle.cas", names)
                self.assertIn("assets/sounds/voice/charge_shout.wav", names)
                self.assertIn("modeldb_snippets/battle_models_snippets.modeldb", names)
                self.assertIn("copyright_manifest.json", names)
                self.assertIn("art_pack_metadata.json", names)
                # Ensure decoupled from campaign stats / EDU
                self.assertFalse(any("export_descr_unit" in n or "descr_strat" in n for n in names))

                meta = json.loads(zf.read("art_pack_metadata.json").decode("utf-8"))
                self.assertEqual(meta["preview"]["tags"], ["hre", "knight"])
                self.assertEqual(meta["asset_counts"][".wav"], 1)
                self.assertEqual(meta["asset_counts"][".cas"], 1)

    def test_package_mod_release_excludes_debug_and_gates_errors(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(td)
            cfg.ensure_dirs()

            mod_dir = Path(td) / "my_clean_mod"
            (mod_dir / "data" / "unit_models" / "textures").mkdir(parents=True, exist_ok=True)
            mesh_rel = "unit_models/swordsman.mesh"
            tex_rel = "unit_models/textures/swordsman.texture"
            (mod_dir / "data" / mesh_rel).write_bytes(b"MESH_OK")
            (mod_dir / "data" / tex_rel).write_bytes(b"TEX_OK")

            mdb_blk = _make_sample_modeldb_block("swordsman", mesh_rel, tex_rel, "england")
            (mod_dir / "data" / "unit_models" / "battle_models.modeldb").write_text(
                f"22 serialization::archive 3 0 0 1\n{mdb_blk}\n",
                encoding="latin-1",
            )
            (mod_dir / "data" / "export_descr_unit.txt").write_text(
                "type             Test Swordsmen\n"
                "dictionary       Test_Swordsmen\n"
                "category         infantry\n"
                "class            heavy\n"
                "soldier          swordsman, 40, 0, 1\n"
                "armour_ug_models swordsman\n"
                "ownership        england\n",
                encoding="latin-1",
            )
            # Internal debug files that MUST be excluded from release archive
            (mod_dir / "build_sourcemap.json").write_text('{"debug": true}\n', encoding="utf-8")
            (mod_dir / ".factory_build_state.json").write_text('{"state": 1}\n', encoding="utf-8")

            out_zip = Path(td) / "releases" / "my_clean_mod_v1.zip"
            rel_res = package_mod_release(cfg, mod_dir, out_zip, target_runtime="m2ex", release_version="1.0.0")
            self.assertTrue(out_zip.is_file())
            self.assertEqual(rel_res["archive_format"], "zip")
            self.assertIn("build_sourcemap.json", rel_res["excluded_files"])
            self.assertIn(".factory_build_state.json", rel_res["excluded_files"])

            with zipfile.ZipFile(out_zip, "r") as zf:
                names = set(zf.namelist())
                self.assertIn("RELEASE_NOTES.md", names)
                self.assertIn("copyright_manifest.json", names)
                self.assertIn("data/export_descr_unit.txt", names)
                self.assertNotIn("build_sourcemap.json", names)
                self.assertNotIn(".factory_build_state.json", names)

                notes = zf.read("RELEASE_NOTES.md").decode("utf-8")
                self.assertIn("Target Runtime", notes)
                self.assertIn("m2ex", notes)
                self.assertIn("0 errors", notes)

            # Verify .7z request either produces .7z or cleanly falls back to .zip
            out_7z = Path(td) / "releases" / "my_clean_mod_v1.7z"
            rel_7z = package_mod_release(cfg, mod_dir, out_7z, target_runtime="m2ex")
            self.assertTrue(Path(rel_7z["archive_path"]).is_file())

            # Verify broken mod fails linter gate and emits no archive
            (mod_dir / "data" / mesh_rel).unlink()
            blocked_zip = Path(td) / "releases" / "blocked.zip"
            with self.assertRaises(ValueError):
                package_mod_release(cfg, mod_dir, blocked_zip, target_runtime="m2ex")
            self.assertFalse(blocked_zip.exists())

    def test_export_art_pack_scope_filters_by_copyright_and_mod(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(dev_root=Path(td) / "dev")
            cfg.ensure_dirs()
            out_dir = Path(td) / "scoped_art_pack"
            res = export_art_pack(
                cfg,
                {
                    "pack_name": "oci_clean_showcase",
                    "scope": {
                        "allowed_source_tiers": ["vanilla", "official_dlc", "original_author"],
                        "exclude_mods": ["third_party_mod"],
                    },
                    "assets": [
                        {
                            "rel_path": "unit_models/vanilla_knight.mesh",
                            "bytes": b"vanilla-mesh",
                            "source_mod": "vanilla@m2tw",
                        },
                        {
                            "rel_path": "unit_models/teutonic_knight.mesh",
                            "bytes": b"dlc-mesh",
                            "source_mod": "kingdoms_teutonic@m2tw",
                        },
                        {
                            "rel_path": "unit_models/my_original.mesh",
                            "bytes": b"orig-mesh",
                            "source_mod": "my_studio_mod",
                            "source_tier": "original_author",
                        },
                        {
                            "rel_path": "unit_models/community_borrowed.mesh",
                            "bytes": b"comm-mesh",
                            "source_mod": "some_overhaul",
                            "source_tier": "third_party_mod",
                        },
                    ],
                },
                out_dir,
            )
            meta = res["metadata"]
            exported = [a["rel_path"] for a in meta["assets"]]
            self.assertEqual(
                exported,
                [
                    "assets/unit_models/vanilla_knight.mesh",
                    "assets/unit_models/teutonic_knight.mesh",
                    "assets/unit_models/my_original.mesh",
                ],
            )
            self.assertEqual(len(meta["excluded_by_scope"]), 1)
            self.assertEqual(meta["excluded_by_scope"][0]["reason"], "disallowed_tier:third_party_mod")


if __name__ == "__main__":
    unittest.main()
