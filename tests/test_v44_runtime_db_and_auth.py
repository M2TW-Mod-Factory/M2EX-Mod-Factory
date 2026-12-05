"""Tests for Phase C Track 3: runtime.db separation, Auth/RBAC, CAS delta sync, and Docker/CI artifacts."""

from __future__ import annotations

import asyncio
import contextlib
import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from typing import Any

from fastapi import FastAPI

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_core.runtime_db import (
    RuntimeDB,
    hash_password,
    hash_session_token,
    resolve_runtime_db_path,
    role_satisfies,
    verify_password,
)
from shells.web.auth import auth_router, cas_router

REPO_ROOT = Path(__file__).resolve().parent.parent


async def _asgi_call(
    app: FastAPI,
    method: str,
    path: str,
    *,
    query_string: str = "",
    headers: dict[str, str] | None = None,
    body: bytes = b"",
) -> tuple[int, dict[str, list[str]], bytes]:
    """Minimal in-process ASGI caller (no httpx/TestClient required)."""
    raw_headers: list[tuple[bytes, bytes]] = []
    for k, v in (headers or {}).items():
        raw_headers.append((k.lower().encode("latin-1"), v.encode("latin-1")))

    scope: dict[str, Any] = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": method.upper(),
        "scheme": "http",
        "path": path,
        "raw_path": path.encode("ascii"),
        "query_string": query_string.encode("ascii"),
        "headers": raw_headers,
        "client": ("127.0.0.1", 12345),
        "server": ("testserver", 80),
    }

    sent_body = False

    async def receive() -> dict[str, Any]:
        nonlocal sent_body
        if not sent_body:
            sent_body = True
            return {"type": "http.request", "body": body, "more_body": False}
        return {"type": "http.disconnect"}

    status_code = 500
    resp_headers: dict[str, list[str]] = {}
    chunks: list[bytes] = []

    async def send(message: dict[str, Any]) -> None:
        nonlocal status_code
        if message["type"] == "http.response.start":
            status_code = int(message["status"])
            for hk, hv in message.get("headers", []):
                name = hk.decode("latin-1").lower()
                resp_headers.setdefault(name, []).append(hv.decode("latin-1"))
        elif message["type"] == "http.response.body":
            chunks.append(message.get("body", b""))

    await app(scope, receive, send)
    return status_code, resp_headers, b"".join(chunks)


def _request(
    app: FastAPI,
    method: str,
    path: str,
    *,
    query_string: str = "",
    json_body: Any | None = None,
    raw_body: bytes | None = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, list[str]], Any]:
    req_headers = dict(headers or {})
    if json_body is not None:
        body = json.dumps(json_body).encode("utf-8")
        req_headers.setdefault("content-type", "application/json")
    else:
        body = raw_body or b""
    status, resp_headers, raw = asyncio.run(
        _asgi_call(app, method, path, query_string=query_string, headers=req_headers, body=body)
    )
    try:
        parsed = json.loads(raw.decode("utf-8")) if raw else None
    except Exception:
        parsed = raw
    return status, resp_headers, parsed


class TestV44RuntimeDBAndAuth(unittest.TestCase):
    def test_runtime_db_separation_and_schema(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(dev_root=td)
            rt_path = resolve_runtime_db_path(config=cfg)
            index_db_path = cfg.data_vault / "db" / "factory.db"

            self.assertNotEqual(rt_path, index_db_path.resolve())
            self.assertNotIn(str(cfg.data_vault.resolve()), str(rt_path))

            db = RuntimeDB(config=cfg)
            self.assertTrue(db.db_path.is_file())

            with contextlib.closing(sqlite3.connect(str(db.db_path))) as conn:
                tables = {
                    row[0]
                    for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
                }
            self.assertTrue({"users", "sessions", "jobs"}.issubset(tables))

    def test_password_hashing_and_rbac_hierarchy(self) -> None:
        h1 = hash_password("s3cr3t-pass")
        h2 = hash_password("s3cr3t-pass")
        self.assertTrue(h1.startswith("pbkdf2_sha256$"))
        self.assertNotEqual(h1, h2)  # random salt per hash
        self.assertTrue(verify_password("s3cr3t-pass", h1))
        self.assertFalse(verify_password("wrong-pass", h1))
        self.assertFalse(verify_password("", h1))

        self.assertTrue(role_satisfies("admin", "viewer"))
        self.assertTrue(role_satisfies("admin", "editor"))
        self.assertTrue(role_satisfies("admin", "admin"))
        self.assertTrue(role_satisfies("editor", "viewer"))
        self.assertFalse(role_satisfies("editor", "admin"))
        self.assertFalse(role_satisfies("viewer", "editor"))
        self.assertFalse(role_satisfies("unknown", "viewer"))

    def test_runtime_db_users_sessions_and_jobs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = RuntimeDB(Path(td) / "runtime.db")
            admin = db.ensure_bootstrap_admin("root", "admin-pw")
            self.assertIsNotNone(admin)
            assert admin is not None
            self.assertEqual(admin["role"], "admin")
            self.assertIsNone(db.ensure_bootstrap_admin("other", "pw"))

            with self.assertRaises(ValueError):
                db.create_user("badrole", "pw", role="superuser")

            editor = db.create_user("modder", "mod-pw", role="editor")
            self.assertEqual(editor["role"], "editor")
            self.assertIsNotNone(db.authenticate_user("modder", "mod-pw"))
            self.assertIsNone(db.authenticate_user("modder", "wrong"))

            sess = db.create_session(int(editor["id"]), ttl_seconds=3600)
            raw_tok = sess["token"]
            # Token must be hashed in DB, never stored in plaintext
            with contextlib.closing(sqlite3.connect(str(db.db_path))) as conn:
                row = conn.execute("SELECT token_hash FROM sessions").fetchone()
            self.assertEqual(row[0], hash_session_token(raw_tok))
            self.assertNotEqual(row[0], raw_tok)

            loaded = db.get_session_user(raw_tok)
            self.assertIsNotNone(loaded)
            assert loaded is not None
            self.assertEqual(loaded["username"], "modder")

            # Expired session returns None and is purged
            exp_sess = db.create_session(int(editor["id"]), ttl_seconds=1)
            with contextlib.closing(sqlite3.connect(str(db.db_path))) as conn:
                conn.execute(
                    "UPDATE sessions SET expires_at = 1.0 WHERE token_hash = ?",
                    (hash_session_token(exp_sess["token"]),),
                )
                conn.commit()
            self.assertIsNone(db.get_session_user(exp_sess["token"]))

            # Jobs table CRUD
            job = db.create_job("job-1", "mesh_decimate", owner_user_id=int(editor["id"]), payload={"lod": 2})
            self.assertEqual(job["status"], "queued")
            updated = db.update_job("job-1", status="succeeded", result={"faces": 1200})
            self.assertIsNotNone(updated)
            assert updated is not None
            self.assertEqual(updated["status"], "succeeded")
            self.assertEqual(updated["result"]["faces"], 1200)
            self.assertEqual(len(db.list_jobs(status="succeeded")), 1)

    def test_auth_rbac_and_cas_delta_sync_endpoints(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            cfg = FactoryConfig.default(dev_root=td)
            cfg.ensure_dirs()
            cfg_file = Path(td) / "factory.config.json"
            cfg.save_local(cfg_file)

            app = FastAPI()
            app.state.config_path = str(cfg_file)
            app.state.runtime_db = RuntimeDB(Path(td) / "runtime.db")
            app.include_router(auth_router)
            app.include_router(cas_router)

            # 1. Bootstrap admin
            st, _, body = _request(app, "POST", "/api/auth/bootstrap", json_body={"username": "admin", "password": "pw1"})
            self.assertEqual(st, 200)
            self.assertEqual(body["user"]["role"], "admin")

            st, _, _ = _request(app, "POST", "/api/auth/bootstrap", json_body={"username": "admin2", "password": "pw2"})
            self.assertEqual(st, 409)

            # 2. Login + cookie + bearer
            st, _, _ = _request(app, "POST", "/api/auth/login", json_body={"username": "admin", "password": "bad"})
            self.assertEqual(st, 401)

            st, hdrs, body = _request(app, "POST", "/api/auth/login", json_body={"username": "admin", "password": "pw1"})
            self.assertEqual(st, 200)
            admin_token = body["token"]
            set_cookies = hdrs.get("set-cookie", [])
            self.assertTrue(any("m2ex_session=" in c and "HttpOnly" in c for c in set_cookies))

            st, _, _ = _request(app, "GET", "/api/auth/me")
            self.assertEqual(st, 401)

            st, _, me = _request(app, "GET", "/api/auth/me", headers={"Authorization": f"Bearer {admin_token}"})
            self.assertEqual(st, 200)
            self.assertEqual(me["user"]["username"], "admin")

            # 3. Create viewer & editor via admin
            st, _, _ = _request(
                app,
                "POST",
                "/api/auth/users",
                json_body={"username": "guest", "password": "g1", "role": "viewer"},
                headers={"Authorization": f"Bearer {admin_token}"},
            )
            self.assertEqual(st, 200)
            st, _, _ = _request(
                app,
                "POST",
                "/api/auth/users",
                json_body={"username": "artist", "password": "a1", "role": "editor"},
                headers={"Authorization": f"Bearer {admin_token}"},
            )
            self.assertEqual(st, 200)

            st, _, body = _request(app, "POST", "/api/auth/login", json_body={"username": "guest", "password": "g1"})
            viewer_token = body["token"]
            st, _, body = _request(app, "POST", "/api/auth/login", json_body={"username": "artist", "password": "a1"})
            editor_token = body["token"]

            # Viewer cannot create users or upload CAS blobs
            st, _, _ = _request(
                app,
                "POST",
                "/api/auth/users",
                json_body={"username": "x", "password": "p", "role": "viewer"},
                headers={"Authorization": f"Bearer {viewer_token}"},
            )
            self.assertEqual(st, 403)

            st, _, _ = _request(
                app,
                "POST",
                "/api/cas/upload",
                raw_body=b"hello",
                headers={"Authorization": f"Bearer {viewer_token}"},
            )
            self.assertEqual(st, 403)

            # 4. CAS upload recomputes SHA-256 server-side and ignores client hash
            payload = b"m2tw-texture-binary-payload"
            expected_sha = hashlib.sha256(payload).hexdigest()
            st, _, up = _request(
                app,
                "POST",
                "/api/cas/upload",
                query_string="vault=media&claimed_sha256=" + ("0" * 64),
                raw_body=payload,
                headers={"Authorization": f"Bearer {editor_token}"},
            )
            self.assertEqual(st, 200)
            self.assertEqual(up["sha256"], expected_sha)
            self.assertFalse(up["deduplicated"])
            self.assertFalse(up["skipped"])
            self.assertTrue(object_path(cfg.media_objects_dir, expected_sha).is_file())

            # Second upload deduplicates
            st, _, up2 = _request(
                app,
                "POST",
                "/api/cas/upload",
                query_string="vault=media",
                raw_body=payload,
                headers={"Authorization": f"Bearer {editor_token}"},
            )
            self.assertEqual(st, 200)
            self.assertTrue(up2["deduplicated"])

            # 0-byte upload is skipped
            st, _, up_empty = _request(
                app,
                "POST",
                "/api/cas/upload",
                raw_body=b"",
                headers={"Authorization": f"Bearer {editor_token}"},
            )
            self.assertEqual(st, 200)
            self.assertTrue(up_empty["skipped"])

            # 5. CAS has-blobs: batch cap <= 1000 enforced
            too_many = [f"{i:064x}" for i in range(1001)]
            st, _, _ = _request(
                app,
                "POST",
                "/api/cas/has-blobs",
                json_body={"hashes": too_many},
                headers={"Authorization": f"Bearer {viewer_token}"},
            )
            self.assertEqual(st, 400)

            missing_sha = "f" * 64
            st, _, hb = _request(
                app,
                "POST",
                "/api/cas/has-blobs",
                json_body={"hashes": [expected_sha, missing_sha]},
                headers={"Authorization": f"Bearer {viewer_token}"},
            )
            self.assertEqual(st, 200)
            self.assertEqual(hb["present"], [expected_sha])
            self.assertEqual(hb["missing"], [missing_sha])

            # 6. Logout revokes session
            st, _, _ = _request(
                app,
                "POST",
                "/api/auth/logout",
                headers={"Authorization": f"Bearer {editor_token}"},
            )
            self.assertEqual(st, 200)
            st, _, _ = _request(app, "GET", "/api/auth/me", headers={"Authorization": f"Bearer {editor_token}"})
            self.assertEqual(st, 401)

    def test_deployment_artifacts_exist_and_conform(self) -> None:
        dockerfile = (REPO_ROOT / "docker" / "Dockerfile").read_text(encoding="utf-8")
        self.assertIn("python:3.11-slim", dockerfile)
        self.assertIn("--proxy-headers", dockerfile)

        compose = (REPO_ROOT / "docker" / "docker-compose.yml").read_text(encoding="utf-8")
        self.assertIn("traefik:v3", compose)
        self.assertIn("m2ex-mod-factory", compose)
        self.assertIn("--proxy-headers", compose)
        self.assertIn("M2EX_VAULT_MOUNT_MODE", compose)

        ci = (REPO_ROOT / ".github" / "workflows" / "docker-ci.yml").read_text(encoding="utf-8")
        self.assertIn("ghcr.io", ci)
        self.assertIn("linux/amd64,linux/arm64", ci)

        extras = (REPO_ROOT / "requirements-extras.txt").read_text(encoding="utf-8")
        self.assertIn("pywebview", extras)


if __name__ == "__main__":
    unittest.main()
