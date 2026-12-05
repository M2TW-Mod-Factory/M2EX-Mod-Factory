"""Tests for Paperdoll 3-way Studio Render Mode (Unlit/Vanilla/Enhanced) and rig_family auto-filter."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for pkg in ("m2tw-core", "m2tw-indexer", "m2tw-atlas", "m2tw-studio", "m2tw-linter"):
    p = str(ROOT / "packages" / pkg)
    if p not in sys.path:
        sys.path.insert(0, p)
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema
from m2tw_studio.composer_service import list_composer_parts
from shells.web.api import create_app


class TestV37UnlitAndRigFilter(unittest.TestCase):
    def _build_temp_env(self, tmpdir: str) -> tuple[FactoryConfig, Path]:
        tpath = Path(tmpdir)
        cfg = FactoryConfig.default(dev_root=tpath)
        cfg_path = tpath / "factory.config.json"
        cfg_path.write_text(
            json.dumps(
                {
                    "paths": {
                        "factory_root": str(cfg.factory_root),
                        "data_vault": str(cfg.data_vault),
                        "media_vault": str(cfg.media_vault),
                        "projects_dir": str(cfg.projects_dir),
                        "inbox_dir": str(cfg.inbox_dir),
                    }
                }
            ),
            encoding="utf-8",
        )
        conn = connect(config=cfg)
        init_schema(conn)
        conn.execute(
            "INSERT INTO mods (mod_id, name, version, engine, tier) VALUES (?, ?, ?, ?, ?)",
            ("vanilla@m2tw", "vanilla", "1.0", "m2tw", "official_base"),
        )

        def _reg(name: str, rel_path: str, rf: str, wgroups: list[str], can_decomp: bool = True) -> None:
            sha = hashlib.sha256(name.encode("utf-8")).hexdigest()
            conn.execute("INSERT OR IGNORE INTO blobs (sha256, vault, size) VALUES (?, ?, ?)", (sha, "media", 128))
            conn.execute("INSERT INTO files (mod_id, rel_path, sha256) VALUES (?, ?, ?)", ("vanilla@m2tw", rel_path, sha))
            meta = {
                "sample_rel_path": rel_path,
                "rig_family": rf,
                "can_decompose": can_decomp,
                "soldier_triangles": 120,
                "body_groups": ["head"] if rf != "non_humanoid_mount" else ["horse_body"],
                "weapon_kit_groups": wgroups,
            }
            conn.execute(
                "INSERT OR REPLACE INTO atoms (sha256, engine, kind, format_id, meta_json) VALUES (?, ?, ?, ?, ?)",
                (sha, "m2tw", "geometry", "m2tw_mesh", json.dumps(meta)),
            )

        _reg("body_std", "data/unit_models/gothic_knight_lod0.mesh", "humanoid_std", ["primaryactive0"])
        _reg("body_ext", "data/unit_models/heavy_knight_lod0.mesh", "humanoid_ext", ["primaryactive0"])
        _reg("body_shifted", "data/unit_models/shifted_peasant_lod0.mesh", "humanoid_head_shifted", ["primaryactive0"])
        _reg("body_anom", "data/unit_models/anomalous_siege_lod0.mesh", "anomalous_rig", ["primaryactive0"])
        _reg("prop_banner", "data/unit_models/banner_prop_lod0.mesh", "non_humanoid_or_prop", ["primaryactive0"])
        _reg("mount_horse", "data/unit_models/mounts/warhorse_lod0.mesh", "non_humanoid_mount", [], can_decomp=False)
        _reg("sword_std", "data/unit_models/sword_kit_lod0.mesh", "humanoid_std", ["primaryactive0"])
        _reg("sword_anom", "data/unit_models/sword_anom_lod0.mesh", "anomalous_rig", ["primaryactive0"])

        conn.commit()
        conn.close()
        return cfg, cfg_path

    def test_composer_html_has_3way_studio_mode(self) -> None:
        html = (ROOT / "shells" / "web" / "static" / "composer.html").read_text(encoding="utf-8")
        self.assertIn("btnStudioUnlit", html)
        self.assertIn("btnStudioVanilla", html)
        self.assertIn("btnStudioEnhanced", html)
        self.assertIn("純貼圖 (Unlit)", html)
        self.assertIn("原版材質 (Vanilla)", html)
        self.assertIn("法線強化 (Enhanced)", html)
        self.assertIn("setStudioRenderMode('unlit')", html)
        self.assertIn("setStudioRenderMode('vanilla')", html)
        self.assertIn("setStudioRenderMode('enhanced')", html)
        self.assertIn("uStudioMode > 1.5", html)
        self.assertIn('M3D.studioMode === "unlit" ? 2.0', html)

    def test_composer_html_has_rig_family_auto_filter(self) -> None:
        html = (ROOT / "shells" / "web" / "static" / "composer.html").read_text(encoding="utf-8")
        self.assertIn("chkRigAutoFilter", html)
        self.assertIn("rigFilterBadge", html)
        self.assertIn("getActiveRigFamilyFilter", html)
        self.assertIn("toggleRigAutoFilter", html)
        self.assertIn("rig_family=${rf}", html)
        self.assertIn("STATE.rigFamily", html)

    def test_list_composer_parts_rig_family_filter(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
            cfg, cfg_path = self._build_temp_env(tmpdir)

            # Single rig_family filter
            std_bodies = list_composer_parts(cfg, category="body", rig_family="humanoid_std")
            self.assertEqual(
                {it["name"] for it in std_bodies["items"]},
                {"gothic_knight", "sword_kit"},
            )
            self.assertEqual(std_bodies["rig_family"], "humanoid_std")

            # Comma-separated rig_family filter (as sent by composer.html when humanoid track is active)
            humanoid_bodies = list_composer_parts(cfg, category="body", rig_family="humanoid_std,humanoid_ext")
            self.assertEqual(
                {it["name"] for it in humanoid_bodies["items"]},
                {"gothic_knight", "heavy_knight", "sword_kit"},
            )
            for it in humanoid_bodies["items"]:
                self.assertIn(it["rig_family"], {"humanoid_std", "humanoid_ext"})

            # Weapon kit filtering with rig_family excludes anomalous_rig
            weapons = list_composer_parts(
                cfg,
                category="weapon_kit",
                skeleton="mtw2_swordsman",
                rig_family="humanoid_std,humanoid_ext",
            )
            self.assertEqual([it["name"] for it in weapons["items"]], ["sword_kit"])

            # API route pass-through check
            app = create_app(str(cfg_path))
            route_map = {r.path: r.endpoint for r in app.routes if hasattr(r, "endpoint")}
            res = route_map["/api/composer/parts"](
                category="body",
                q="",
                mod_id="",
                culture="",
                rig_family="humanoid_std,humanoid_ext",
                weapon_type="",
                skeleton="",
                track="",
                limit=24,
                offset=0,
            )
            self.assertEqual(res["total"], 3)
            self.assertEqual(res["rig_family"], "humanoid_std,humanoid_ext")


if __name__ == "__main__":
    unittest.main()
