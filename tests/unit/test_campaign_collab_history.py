"""Tests for campaign block merge history, approval, and rollback in runtime.db & campaign_api."""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from m2tw_core.runtime_db import RuntimeDB
from shells.web.api import create_app

REPO_ROOT = Path(__file__).resolve().parents[2]


def _sample_workspace() -> dict:
    return {
        "schema_version": "m2ex.campaign_workspace.v1",
        "base_mod_id": "vanilla@m2tw",
        "factions": [{"faction_key": "england", "culture": "northern_european"}],
        "regions": [{"region_key": "london_province", "owner": "england"}],
        "recruitment_links": [],
        "delta_patches": [],
    }


def _sample_incoming_block() -> dict:
    return {
        "schema_version": "m2ex.campaign_block.v1",
        "block_id": "normandy_expansion",
        "factions": [{"faction_key": "normans", "culture": "northern_european"}],
        "regions": [{"region_key": "london_province", "owner": "normans"}],
        "recruitment_links": [],
        "delta_patches": [{"patch_id": "p1", "trigger_turn": 5}],
    }


class TestCampaignCollabHistory(unittest.TestCase):
    def test_runtime_db_campaign_block_history_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db = RuntimeDB(Path(tmp) / "runtime.db")
            prev_ws = _sample_workspace()
            blk = _sample_incoming_block()

            entry = db.record_campaign_block_history(
                project_id="proj_alpha",
                snapshot_id="snapshot_0",
                block_payload=blk,
                resolutions={"regions:london_province": "incoming"},
                prev_snapshot=prev_ws,
                merged_snapshot={"factions": prev_ws["factions"] + blk["factions"]},
                author="alice",
                status="pending",
                note="Add Normans",
            )
            self.assertEqual(entry["status"], "pending")
            self.assertEqual(entry["block_id"], "normandy_expansion")
            self.assertEqual(len(entry["block_sha256"]), 64)
            self.assertEqual(entry["author"], "alice")
            self.assertEqual(entry["actor"], "")
            self.assertIsNone(entry["approved_at"])
            self.assertEqual(entry["prev_snapshot"]["factions"][0]["faction_key"], "england")

            listed = db.list_campaign_block_history(project_id="proj_alpha", status="pending")
            self.assertEqual(len(listed), 1)
            self.assertEqual(listed[0]["id"], entry["id"])

            approved = db.approve_campaign_block_history(entry["id"], actor="bob", note="LGTM")
            self.assertIsNotNone(approved)
            assert approved is not None
            self.assertEqual(approved["status"], "approved")
            self.assertEqual(approved["actor"], "bob")
            self.assertIsNotNone(approved["approved_at"])

            with self.assertRaises(ValueError):
                db.approve_campaign_block_history(entry["id"], actor="bob")

            rolled = db.rollback_campaign_block_history(entry["id"], actor="carol", note="Revert")
            self.assertIsNotNone(rolled)
            assert rolled is not None
            self.assertEqual(rolled["status"], "rolled_back")
            self.assertEqual(rolled["actor"], "carol")
            self.assertIsNotNone(rolled["rolled_back_at"])
            self.assertEqual(rolled["prev_snapshot"], prev_ws)

            with self.assertRaises(ValueError):
                db.rollback_campaign_block_history(entry["id"], actor="carol")
            with self.assertRaises(ValueError):
                db.approve_campaign_block_history(entry["id"], actor="bob")

    def test_campaign_history_api_single_user_and_demo_guard(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "runtime.db"
            with patch.dict(os.environ, {"M2EX_RUNTIME_DB": str(db_path), "M2EX_APP_MODE": "single_user"}):
                app = create_app()
                with TestClient(app) as client:
                    r_submit = client.post(
                        "/api/campaign/workspace/history",
                        json={
                            "project_id": "vanilla@m2tw",
                            "snapshot_id": "snapshot_0",
                            "current": _sample_workspace(),
                            "incoming": _sample_incoming_block(),
                            "resolutions": {"regions:london_province": "incoming"},
                            "author": "solo_dev",
                        },
                    )
                    self.assertEqual(r_submit.status_code, 200)
                    entry = r_submit.json()["entry"]
                    hid = entry["id"]
                    self.assertEqual(entry["status"], "pending")
                    merged_factions = [f["faction_key"] for f in entry["merged_snapshot"]["factions"]]
                    self.assertIn("normans", merged_factions)

                    r_list = client.get("/api/campaign/workspace/history?project_id=vanilla@m2tw")
                    self.assertEqual(r_list.status_code, 200)
                    self.assertEqual(r_list.json()["count"], 1)

                    r_app = client.post(f"/api/campaign/workspace/history/{hid}/approve", json={})
                    self.assertEqual(r_app.status_code, 200)
                    self.assertEqual(r_app.json()["entry"]["status"], "approved")

                    r_app_again = client.post(f"/api/campaign/workspace/history/{hid}/approve", json={})
                    self.assertEqual(r_app_again.status_code, 409)

                    r_rb = client.post(f"/api/campaign/workspace/history/{hid}/rollback", json={})
                    self.assertEqual(r_rb.status_code, 200)
                    self.assertEqual(r_rb.json()["entry"]["status"], "rolled_back")
                    self.assertEqual(
                        r_rb.json()["restored_snapshot"]["regions"][0]["owner"],
                        "england",
                    )

                    r_missing = client.post("/api/campaign/workspace/history/99999/approve", json={})
                    self.assertEqual(r_missing.status_code, 404)

            with patch.dict(os.environ, {"M2EX_RUNTIME_DB": str(db_path), "M2EX_APP_MODE": "demo"}):
                app_demo = create_app()
                with TestClient(app_demo) as client:
                    r_get = client.get("/api/campaign/workspace/history")
                    self.assertEqual(r_get.status_code, 200)
                    self.assertEqual(r_get.json()["app_mode"], "demo")

                    r_post = client.post("/api/campaign/workspace/history", json={})
                    self.assertEqual(r_post.status_code, 403)
                    r_app_demo = client.post("/api/campaign/workspace/history/1/approve", json={})
                    self.assertEqual(r_app_demo.status_code, 403)
                    r_rb_demo = client.post("/api/campaign/workspace/history/1/rollback", json={})
                    self.assertEqual(r_rb_demo.status_code, 403)

    def test_campaign_history_api_multi_user_rbac(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "runtime.db"
            db = RuntimeDB(db_path)
            viewer = db.create_user("viewer1", "secret123", role="viewer")
            editor = db.create_user("editor1", "secret123", role="editor")
            admin = db.create_user("admin1", "secret123", role="admin")
            viewer_tok = db.create_session(viewer["id"])["token"]
            editor_tok = db.create_session(editor["id"])["token"]
            admin_tok = db.create_session(admin["id"])["token"]

            with patch.dict(os.environ, {"M2EX_RUNTIME_DB": str(db_path), "M2EX_APP_MODE": "multi_user"}):
                app = create_app()
                with TestClient(app) as client:
                    # Unauthenticated mutation -> 401
                    r_unauth = client.post("/api/campaign/workspace/history", json={})
                    self.assertEqual(r_unauth.status_code, 401)

                    # Viewer mutation -> 403
                    r_viewer = client.post(
                        "/api/campaign/workspace/history",
                        headers={"Authorization": f"Bearer {viewer_tok}"},
                        json={"current": _sample_workspace(), "incoming": _sample_incoming_block()},
                    )
                    self.assertEqual(r_viewer.status_code, 403)

                    # Editor submits -> 200, author=editor1
                    r_ed = client.post(
                        "/api/campaign/workspace/history",
                        headers={"Authorization": f"Bearer {editor_tok}"},
                        json={
                            "project_id": "team_mod",
                            "current": _sample_workspace(),
                            "incoming": _sample_incoming_block(),
                        },
                    )
                    self.assertEqual(r_ed.status_code, 200)
                    entry = r_ed.json()["entry"]
                    self.assertEqual(entry["author"], "editor1")
                    self.assertEqual(entry["status"], "pending")

                    # Admin approves -> 200, actor=admin1
                    r_adm = client.post(
                        f"/api/campaign/workspace/history/{entry['id']}/approve",
                        headers={"Authorization": f"Bearer {admin_tok}"},
                        json={"note": "Approved by admin"},
                    )
                    self.assertEqual(r_adm.status_code, 200)
                    self.assertEqual(r_adm.json()["entry"]["actor"], "admin1")
                    self.assertEqual(r_adm.json()["entry"]["status"], "approved")

                    # Editor rolls back -> 200, actor=editor1
                    r_rb = client.post(
                        f"/api/campaign/workspace/history/{entry['id']}/rollback",
                        headers={"Authorization": f"Bearer {editor_tok}"},
                        json={},
                    )
                    self.assertEqual(r_rb.status_code, 200)
                    self.assertEqual(r_rb.json()["entry"]["actor"], "editor1")
                    self.assertEqual(r_rb.json()["entry"]["status"], "rolled_back")

    def test_campaign_html_contains_history_controls(self) -> None:
        html = (REPO_ROOT / "shells" / "web" / "static" / "campaign.html").read_text(encoding="utf-8")
        self.assertIn("wsBlockHistoryList", html)
        self.assertIn("loadBlockHistory", html)
        self.assertIn("submitBlockToHistory", html)
        self.assertIn("approveBlockHistory", html)
        self.assertIn("rollbackBlockHistory", html)


if __name__ == "__main__":
    unittest.main()
