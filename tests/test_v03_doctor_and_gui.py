"""Unit tests for v0.3: factory doctor, catalog enrichment, and FastAPI GUI endpoints."""

from __future__ import annotations

import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.cas import object_path
from m2tw_indexer.catalog import enrich_units_catalog_from_cas, list_base_factions_and_mounts
from m2tw_core.config import FactoryConfig
from m2tw_core.doctor import run_doctor


def _put_bytes(raw: bytes, objects_root: Path) -> str:
    digest = hashlib.sha256(raw).hexdigest()
    dst = object_path(objects_root, digest)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(raw)
    return digest


class TestDoctorCatalogAndGui(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.cfg = FactoryConfig(
            factory_root=self.root / "M2EX-Mod-Factory",
            data_vault=self.root / "m2ex-data-vault",
            media_vault=self.root / "asset-vault",
            inbox_dir=self.root / "inbox",
            projects_dir=self.root / "projects",
            game_root=None,
            m2ex_exe=None,
        )
        self.cfg.factory_root.mkdir(parents=True, exist_ok=True)
        (self.cfg.factory_root / "factory.config.example.json").write_text(
            json.dumps(self.cfg.to_dict(), indent=2), encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_doctor_fix_creates_dirs_and_local_config(self) -> None:
        rep_before = run_doctor(self.cfg, fix=False)
        self.assertTrue(rep_before.core_ready)
        statuses_before = {c.id: c.status for c in rep_before.checks}
        self.assertEqual(statuses_before["local_config"], "warn")
        self.assertEqual(statuses_before["vault_dirs"], "warn")

        rep_after = run_doctor(self.cfg, fix=True)
        statuses_after = {c.id: c.status for c in rep_after.checks}
        self.assertEqual(statuses_after["local_config"], "pass")
        self.assertEqual(statuses_after["vault_dirs"], "pass")
        self.assertTrue((self.cfg.factory_root / "factory.config.local.json").is_file())
        self.assertTrue((self.cfg.media_vault / "fonts").is_dir())

    def test_catalog_enrichment_and_gui_api_routes(self) -> None:
        self.cfg.ensure_dirs()

        # Build minimal CAS objects: EDU, descr_sm_factions, descr_mount, export_units.txt (UTF-16), TGA card
        edu_text = (
            "type Prussian Musketeers\n"
            "dictionary prussian_musketeers\n"
            "category infantry\n"
            "class missile\n"
            "soldier prussian_musketeer_m, 120, 0, 1\n"
            "attributes sea_faring, gunpowder_unit\n"
            "stat_pri 16, 4, musket_shot, 130, 35, missile, missile_gunpowder, piercing, none, 25, 1\n"
            "stat_sec 8, 2, no, 0, 0, melee, melee_blade, piercing, sword, 25, 1\n"
            "stat_pri_armour 4, 5, 0, leather\n"
            "stat_mental 9, disciplined, trained\n"
            "stat_cost 1, 650, 210, 80, 100, 650\n"
            "ownership teutonic_order\n"
        ).encode("utf-8")
        edu_sha = _put_bytes(edu_text, self.cfg.data_objects_dir)

        fac_text = "faction teutonic_order\nculture northern_european\n\nfaction france\nculture northern_european\n".encode("utf-8")
        fac_sha = _put_bytes(fac_text, self.cfg.data_objects_dir)

        mount_text = "type barded horse\nclass horse\ntype heavy horse\nclass horse\n".encode("utf-8")
        mount_sha = _put_bytes(mount_text, self.cfg.data_objects_dir)

        txt_str = (
            "{prussian_musketeers}Preussische Musketiere\r\n"
            "{prussian_musketeers_descr}Elite disciplined Prussian line musketeers.\r\n"
            "{prussian_musketeers_descr_short}Disciplined line infantry.\r\n"
        )
        txt_bytes = txt_str.encode("utf-16")
        txt_sha = _put_bytes(txt_bytes, self.cfg.data_objects_dir)

        # Generate a tiny valid 8x8 TGA card via Pillow if available
        tga_sha = None
        tga_size = 0
        try:
            from PIL import Image

            buf = io.BytesIO()
            Image.new("RGBA", (8, 8), (30, 60, 140, 255)).save(buf, format="TGA")
            tga_bytes = buf.getvalue()
            tga_size = len(tga_bytes)
            tga_sha = _put_bytes(tga_bytes, self.cfg.media_objects_dir)
        except ImportError:
            pass

        files_map = {
            "data/export_descr_unit.txt": {"sha256": edu_sha, "size": len(edu_text), "vault": "data"},
            "data/descr_sm_factions.txt": {"sha256": fac_sha, "size": len(fac_text), "vault": "data"},
            "data/descr_mount.txt": {"sha256": mount_sha, "size": len(mount_text), "vault": "data"},
            "data/text/export_units.txt": {"sha256": txt_sha, "size": len(txt_bytes), "vault": "data"},
        }
        if tga_sha:
            files_map["data/ui/units/teutonic_order/#prussian_musketeers.tga"] = {
                "sha256": tga_sha,
                "size": tga_size,
                "vault": "media",
            }

        idx = {
            "schema": "m2ex-mod-index/v1",
            "mod_id": "TestBase@1.0",
            "mod_name": "TestBase",
            "version": "1.0",
            "tier": "mod",
            "files": files_map,
        }
        (self.cfg.indexes_dir / "TestBase@1.0.json").write_text(json.dumps(idx, indent=2), encoding="utf-8")

        # Seed initial minimal catalog
        cat = {
            "schema": "m2ex-units-catalog/v1",
            "units": {
                "TestBase__prussian_musketeers": {
                    "source_mod": "TestBase@1.0",
                    "original_type": "Prussian Musketeers",
                    "dictionary": "prussian_musketeers",
                    "category": "infantry",
                    "class": "missile",
                    "ownership": ["teutonic_order"],
                    "quality_grade": "A",
                }
            },
        }
        (self.cfg.catalog_dir / "units_catalog.json").write_text(json.dumps(cat, indent=2), encoding="utf-8")

        res = enrich_units_catalog_from_cas(self.cfg)
        self.assertEqual(res["enriched"], 1)
        if tga_sha:
            self.assertEqual(res["cards_found"], 1)

        enriched = json.loads((self.cfg.catalog_dir / "units_catalog.json").read_text(encoding="utf-8"))
        u = enriched["units"]["TestBase__prussian_musketeers"]
        self.assertEqual(u["orig_name"], "Preussische Musketiere")
        self.assertEqual(u["stats"]["pri_attack"], 16)
        self.assertEqual(u["stats"]["pri_ammo"], 35)
        self.assertEqual(u["stats"]["sec_attack"], 8)
        self.assertEqual(u["stats"]["soldier_count"], 120)

        meta = list_base_factions_and_mounts("TestBase@1.0", self.cfg)
        fac_ids = [f["id"] for f in meta["factions"]]
        self.assertEqual(fac_ids, ["teutonic_order", "france"])
        self.assertIn("barded horse", meta["mounts"])

        # Smoke test FastAPI route callables directly if FastAPI is installed
        try:
            from shells.web.api import create_app

            cfg_file = self.cfg.save_local()
            app = create_app(str(cfg_file))
            routes = {r.path: r.endpoint for r in app.routes if hasattr(r, "endpoint")}
            self.assertIn("/api/status", routes)
            self.assertIn("/api/doctor", routes)
            self.assertIn("/api/catalog/units", routes)
            self.assertIn("/api/card/{sha256}.png", routes)

            status_payload = routes["/api/status"]()
            self.assertEqual(status_payload["catalog_stats"]["total_units"], 1)
            doctor_payload = routes["/api/doctor"](fix=False)
            self.assertTrue(doctor_payload["core_ready"])
            if tga_sha:
                png_resp = routes["/api/card/{sha256}.png"](tga_sha)
                self.assertEqual(png_resp.media_type, "image/png")
                self.assertTrue(png_resp.body.startswith(b"\x89PNG"))
        except ImportError:
            self.skipTest("FastAPI/Pillow not installed in this Python interpreter")


if __name__ == "__main__":
    unittest.main()
