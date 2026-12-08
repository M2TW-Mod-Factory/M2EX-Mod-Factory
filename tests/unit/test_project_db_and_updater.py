"""Unit tests for per-project SQLite DB, SHA256 audit, and runtime/updater detection."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_core.cas import store_object
from m2tw_core.config import FactoryConfig
from orchestrator.project_db import (
    audit_missing_sha256,
    compute_bom_pn,
    diff_fragment_against_db,
    export_full_spec_json,
    export_section_json,
    get_bom_manifest,
    get_project_changelog,
    init_project_db,
    load_tree_state,
    merge_fragment_into_db,
    save_tree_state,
)
from orchestrator.updater import detect_runtime_env


class TestProjectDbAndUpdater(unittest.TestCase):
    def test_project_db_lifecycle_merge_export_and_sha256_audit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = FactoryConfig(
                factory_root=root,
                data_vault=root / "data_vault",
                media_vault=root / "media_vault",
                inbox_dir=root / "inbox",
                projects_dir=root / "projects",
            )
            db_path = cfg.projects_dir / "prussia_test" / "project.db"

            init_rep = init_project_db(cfg, db_path, mod_id="prussia_test", base_mod_id="vanilla@m2tw")
            self.assertTrue(init_rep["ok"])
            self.assertTrue(db_path.is_file())

            import hashlib
            src_file = root / "tex.bin"
            raw_bytes = b"real-texture-bytes"
            src_file.write_bytes(raw_bytes)
            present_sha = hashlib.sha256(raw_bytes).hexdigest()
            store_object(src_file, cfg.data_objects_dir, present_sha)
            missing_sha = "a" * 64

            # Merge a custom_units fragment and an art fragment
            merge_fragment_into_db(
                db_path,
                {
                    "custom_units": [
                        {
                            "type": "Prussian Line Musketeers",
                            "dictionary": "Prussian_Line_Musketeers",
                            "unit_card_sha256": present_sha,
                        }
                    ],
                },
                source_name="units_fragment.json",
            )
            diff_rep = diff_fragment_against_db(
                db_path,
                {
                    "custom_units": [
                        {
                            "type": "Prussian Line Musketeers",
                            "dictionary": "Prussian_Line_Musketeers",
                            "unit_card_sha256": present_sha,
                            "attack": 15,
                        },
                        {
                            "type": "Prussian Grenadiers",
                            "dictionary": "Prussian_Grenadiers",
                        },
                    ],
                },
            )
            self.assertEqual(diff_rep["added_count"], 1)
            self.assertEqual(diff_rep["modified_count"], 1)

            merge_fragment_into_db(
                db_path,
                {
                    "mesh_syntheses": [
                        {
                            "model_name": "prussian_musketeer",
                            "mesh_sha256": missing_sha,
                            "source_mod": "my_art_pack@local",
                        }
                    ]
                },
                source_name="art_fragment.json",
            )
            changelog = get_project_changelog(db_path)
            self.assertEqual(len(changelog), 2)
            self.assertEqual(changelog[0]["source_name"], "art_fragment.json")
            self.assertEqual(changelog[1]["source_name"], "units_fragment.json")

            sec_units = export_section_json(db_path, "custom_units")
            self.assertEqual(len(sec_units["custom_units"]), 1)

            full_spec = export_full_spec_json(db_path)
            self.assertEqual(full_spec["mod_id"], "prussia_test")
            self.assertEqual(full_spec["base_mod_id"], "vanilla@m2tw")
            self.assertEqual(len(full_spec["custom_units"]), 1)
            self.assertEqual(len(full_spec["mesh_syntheses"]), 1)

            audit = audit_missing_sha256(cfg, db_path)
            self.assertFalse(audit["ok"])
            self.assertEqual(audit["total_refs"], 2)
            self.assertEqual(audit["missing_count"], 1)
            self.assertEqual(audit["missing"][0]["sha256"], missing_sha)
            self.assertEqual(audit["recommended_packs"], ["my_art_pack@local"])

            # Verify auto-hydration of mind-map from DB contents before explicit tree_state save
            hydrated = load_tree_state(db_path)
            self.assertTrue(hydrated["hydrated_from_db"])
            self.assertEqual(len(hydrated["tree_state"]["trees"]["units"]), 1)

            # Verify identity-aware BOM merge replaces matching unit instead of duplicating
            pn_before = compute_bom_pn(full_spec["custom_units"][0])
            merge_fragment_into_db(
                db_path,
                {
                    "custom_units": [
                        {
                            "type": "Prussian Line Musketeers",
                            "dictionary": "Prussian_Line_Musketeers",
                            "unit_card_sha256": present_sha,
                            "attack": 18,
                        }
                    ]
                },
                source_name="units_v2.json",
            )
            after_units = export_section_json(db_path, "custom_units")["custom_units"]
            self.assertEqual(len(after_units), 1)
            self.assertEqual(after_units[0]["attack"], 18)
            pn_after = compute_bom_pn(after_units[0])
            self.assertNotEqual(pn_before, pn_after)
            bom = get_bom_manifest(db_path)
            self.assertTrue(any(item["pn"] == pn_after for item in bom))

            # Verify explicit tree_state persistence
            save_rep = save_tree_state(db_path, {"trees": {"units": [{"id": "u_1", "x": 120, "y": 240}]}, "links": []})
            self.assertTrue(save_rep["ok"])
            loaded = load_tree_state(db_path)
            self.assertFalse(loaded["hydrated_from_db"])
            self.assertEqual(loaded["tree_state"]["trees"]["units"][0]["x"], 120)

    def test_detect_runtime_env(self) -> None:
        env = detect_runtime_env(Path(__file__).resolve().parents[2])
        self.assertIn(env["runtime"], ("docker", "raw_repo"))
        self.assertIn("local_commit", env)

    def test_browser_upload_ingest_and_tga_preview_404(self) -> None:
        import base64
        from unittest.mock import patch
        from fastapi.testclient import TestClient
        from shells.web.api import create_app

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = FactoryConfig(
                factory_root=root,
                data_vault=root / "data_vault",
                media_vault=root / "media_vault",
                inbox_dir=root / "inbox",
                projects_dir=root / "projects",
            )
            with patch("shells.web.api.FactoryConfig.load", return_value=cfg):
                client = TestClient(create_app())
                b64_edu = base64.b64encode(b"type Peasants\ndictionary Peasants\n").decode("ascii")
                r1 = client.post(
                    "/api/factory/upload-chunk",
                    json={
                        "session_id": "sess1",
                        "files": [{"rel_path": "M2TW/data/export_descr_unit.txt", "b64": b64_edu}],
                    },
                )
                self.assertEqual(r1.status_code, 200)
                d1 = r1.json()
                self.assertTrue(d1["ok"])
                self.assertEqual(d1["written"], 1)

                r2 = client.post(
                    "/api/factory/upload-commit",
                    json={"session_id": "sess1", "auto_detect_dlc": True},
                )
                self.assertEqual(r2.status_code, 200)
                d2 = r2.json()
                self.assertTrue(d2["ok"])
                self.assertTrue(any(item.get("mod_id") == "vanilla@m2tw" for item in d2.get("ingested", [])))

                r3 = client.get("/api/vault/preview-tga", params={"rel_path": "data/ui/nonexistent.tga"})
                self.assertEqual(r3.status_code, 404)


if __name__ == "__main__":
    unittest.main()
