"""Round-trip tests for recipe bundle export/build."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from m2tw_core.config import FactoryConfig
from orchestrator.recipe_builder import build_mod_from_recipe, export_recipe_bundle

SPEC = {
    "edu": {
        "units": [
            {
                "type": "Recipe Spearmen",
                "dictionary": "Recipe_Spearmen",
                "category": "infantry",
                "class": "spearmen",
                "soldier_model": "byzantine_spearmen",
                "ownership": ["byzantium"],
                "stats": {"soldier_count": 40},
            }
        ]
    }
}


class RecipeSelfBuilderTest(unittest.TestCase):
    def test_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig.default(dev_root=root / "dev")
            cfg.ensure_dirs()
            art = {
                "data/unit_models/recipe_spear.texture": b"TEX" * 100,
                "data/ui/units/recipe_spear.tga": b"TGA" * 50,
            }
            ws = {
                "regions": [],
                "factions": [{"name": "x"}],
                "delta_patches": [
                    {"patch_id": "p1", "condition": {"type": "turn_gte", "turn": 5}, "scope": {}, "delta": {}}
                ],
            }
            bundle = root / "bundle"
            info = export_recipe_bundle(cfg, SPEC, bundle, campaign_workspace=ws, art_files=art)
            self.assertEqual(info["art_pack_files"], 2)
            self.assertTrue((bundle / "build_mod.py").is_file())
            recipe = json.loads((bundle / "recipe.json").read_text(encoding="utf-8"))
            self.assertEqual(len(recipe["assets"]), 2)
            self.assertIn("campaign_workspace", recipe)
            self.assertTrue((bundle / "art_pack" / "data/ui/units/recipe_spear.tga").is_file())

            out = root / "mod"
            stale = out / "data" / "world" / "maps" / "base" / "map.rwm"
            stale.parent.mkdir(parents=True)
            stale.write_bytes(b"old")
            rep = build_mod_from_recipe(bundle, out, cfg=cfg)
            self.assertTrue(rep["stale_map_rwm_removed"])
            self.assertFalse(stale.exists())
            self.assertEqual(len(rep["assets_from_art_pack"]), 2)
            self.assertEqual(
                (out / "data/unit_models/recipe_spear.texture").read_bytes(), art["data/unit_models/recipe_spear.texture"]
            )
            self.assertTrue((out / "data" / "export_descr_unit.txt").is_file())
            self.assertTrue((out / "script/modules/m2ex_campaign_deltas.nut").is_file())
            self.assertEqual(rep["campaign"]["scoped_deltas_count"], 1)
            self.assertIn("lint", rep)

    def test_missing_vanilla_asset_reported(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg = FactoryConfig.default(dev_root=root / "dev")
            cfg.ensure_dirs()
            bundle = root / "b"
            export_recipe_bundle(cfg, SPEC, bundle, art_files={"data/a.bin": b"abc"})
            (bundle / "art_pack" / "data" / "a.bin").unlink()
            rep = build_mod_from_recipe(bundle, root / "m", cfg=cfg)
            self.assertFalse(rep["ok"])
            self.assertEqual(rep["assets_missing"], ["data/a.bin"])


if __name__ == "__main__":
    unittest.main()
