"""Integration tests verifying the `packages/m2tw-*`, `orchestrator/`, and `shells/` architecture."""

from __future__ import annotations

import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path



class TestV14PackagesArchitecture(unittest.TestCase):
    def test_packages_imports_and_contracts(self) -> None:
        from m2tw_atlas import pack_textures_to_atlas
        from m2tw_core import DiagnosticReport, resolve_case_insensitive
        from m2tw_indexer import scan_static_assets
        from m2tw_mesh import parse_mesh_bytes
        from m2tw_modeldb import parse_modeldb_text, serialize_modeldb_patch
        from m2tw_studio import render_tga_from_rgba_png
        from orchestrator import verify_mod_capsule

        self.assertTrue(callable(resolve_case_insensitive))
        self.assertTrue(callable(parse_mesh_bytes))

        patch = serialize_modeldb_patch(
            "hero_knight",
            {"meshes": ["unit_models/hero_lod0.mesh"], "textures": ["unit_models/hero.texture"], "skeletons": ["MTW2_2HSwordsman"]},
        )
        parsed = parse_modeldb_text(patch.raw_block)
        self.assertIn("hero_knight", parsed)

        with tempfile.TemporaryDirectory() as td:
            mod = Path(td)
            (mod / "Data" / "UI" / "hud").mkdir(parents=True, exist_ok=True)
            (mod / "Data" / "UI" / "hud" / "panel.tga").write_bytes(b"tga-bytes")
            # Derived unit card dir must be excluded by m2tw-indexer
            (mod / "Data" / "UI" / "units" / "england").mkdir(parents=True, exist_ok=True)
            (mod / "Data" / "UI" / "units" / "england" / "#hero.tga").write_bytes(b"card")

            entries = scan_static_assets(mod, mod_id="test_mod")
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0].category, "ui_image")

            rep = verify_mod_capsule(mod)
            self.assertIsInstance(rep, DiagnosticReport)
            self.assertTrue(rep.is_valid)

        from PIL import Image

        buf = io.BytesIO()
        Image.new("RGBA", (32, 32), (10, 20, 30, 255)).save(buf, format="PNG")
        png_raw = buf.getvalue()

        atlas_bytes, atlas_res = pack_textures_to_atlas([{"part_id": "body", "png_bytes": png_raw}], atlas_size=128)
        self.assertEqual(len(atlas_res.atlas_sha256), 64)
        self.assertTrue(len(atlas_bytes) > 0)
        self.assertIn("body", atlas_res.uv_transforms)

        tga = render_tga_from_rgba_png(png_raw, size=(48, 64))
        self.assertTrue(len(tga) > 18)

        from m2tw_studio import classify_card_eligibility

        self.assertTrue(classify_card_eligibility("infantry")["eligible"])
        self.assertTrue(classify_card_eligibility("cavalry")["eligible"])
        self.assertFalse(classify_card_eligibility("siege")["eligible"])
        self.assertFalse(classify_card_eligibility("ship")["eligible"])

    def test_edb_parse_merge_unit_recruits_and_roundtrip(self) -> None:
        from m2tw_indexer.parsers.edb import merge_unit_recruits_into_edb, parse_edb_text, serialize_edb_building

        sample = """building barracks
{
    levels town_watch
    {
        town_watch city requires factions { northern_european, }
        {
            capability
            {
                recruit_pool "Town Militia"  1   0.5   2  0  requires factions { england, }
                happiness_bonus bonus 1
            }
            construction 2
            cost 600
            settlement_min town
        }
    }
}
"""
        parsed = parse_edb_text(sample)
        self.assertIn("barracks", parsed)
        merge_unit_recruits_into_edb(
            parsed,
            [{"building": "barracks", "level": "town_watch", "unit": "Teutonic Halberdier", "factions": ["teutonic_order"], "initial": 1, "rate": 0.25, "max": 2, "exp": 1}],
        )
        rendered = serialize_edb_building(parsed["barracks"])
        reparsed = parse_edb_text(rendered)
        pools = reparsed["barracks"]["levels"]["town_watch"]["recruit_pools"]
        self.assertEqual(len(pools), 2)
        self.assertEqual(pools[1]["unit"], "Teutonic Halberdier")

    def test_standalone_m2tw_linter_cli_json(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            mod = Path(td)
            (mod / "data" / "unit_models").mkdir(parents=True, exist_ok=True)
            (mod / "data" / "unit_models" / "hero_lod0.mesh").write_bytes(b"mesh")
            mesh_rel = "unit_models/hero_lod0.mesh"
            (mod / "data" / "unit_models" / "battle_models.modeldb").write_text(
                f"4 hero\n1 4\n{len(mesh_rel)} {mesh_rel} 121\n0\n0\n0\n0\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, "packages/m2tw-linter/m2tw_linter/cli.py", "check", str(mod), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            out = json.loads(proc.stdout)
            self.assertTrue(out["is_valid"])
