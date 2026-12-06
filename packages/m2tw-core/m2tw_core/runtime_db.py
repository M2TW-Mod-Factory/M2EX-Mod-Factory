"""Independent mutable runtime SQLite store (`runtime.db`).

Completely separated from `index.db` / `factory.db` (which is a derived,
read-only CAS index that can be wiped and rebuilt at any time). `runtime.db`
persists mutable state:
- `users`: PBKDF2-SHA256 salted password hashes and RBAC roles (`admin|editor|viewer`)
- `sessions`: hashed session tokens with expiry and client metadata
- `jobs`: background/async job records
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

from .config import FactoryConfig

VALID_ROLES: tuple[str, ...] = ("admin", "editor", "viewer")
ROLE_LEVELS: dict[str, int] = {
    "viewer": 1,
    "editor": 2,
    "admin": 3,
}
VALID_JOB_STATUSES: tuple[str, ...] = ("queued", "running", "succeeded", "failed", "cancelled")
VALID_BLOCK_HISTORY_STATUSES: tuple[str, ...] = ("pending", "approved", "rolled_back")

PBKDF2_ALGORITHM = "sha256"
PBKDF2_ITERATIONS = 200_000
PBKDF2_SALT_BYTES = 16


def resolve_runtime_db_path(
    config: FactoryConfig | None = None,
    db_path: Path | str | None = None,
) -> Path:
    """Resolve the path to `runtime.db`, strictly separate from `index.db`/`factory.db`."""
    if db_path is not None:
        return Path(db_path).resolve()
    env_path = os.environ.get("M2EX_RUNTIME_DB")
    if env_path:
        return Path(env_path).resolve()
    cfg = config or FactoryConfig.load()
    return (cfg.projects_dir.parent / "runtime.db").resolve()


def hash_password(password: str, *, iterations: int = PBKDF2_ITERATIONS) -> str:
    """Hash a plaintext password using PBKDF2-HMAC-SHA256 with a random 16-byte salt."""
    if not password:
        raise ValueError("Password must not be empty")
    salt = secrets.token_bytes(PBKDF2_SALT_BYTES)
    dk = hashlib.pbkdf2_hmac(PBKDF2_ALGORITHM, password.encode("utf-8"), salt, iterations)
    return f"pbkdf2_sha256${iterations}${salt.hex()}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored `pbkdf2_sha256$...` hash."""
    if not password or not stored_hash:
        return False
    parts = stored_hash.split("$")
    if len(parts) != 4 or parts[0] != "pbkdf2_sha256":
        return False
    try:
        iterations = int(parts[1])
        salt = bytes.fromhex(parts[2])
        expected_dk = bytes.fromhex(parts[3])
    except ValueError:
        return False
    if iterations <= 0:
        return False
    actual_dk = hashlib.pbkdf2_hmac(PBKDF2_ALGORITHM, password.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(actual_dk, expected_dk)


def hash_session_token(raw_token: str) -> str:
    """Return the SHA-256 hex digest of a raw session token for DB storage."""
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def role_satisfies(user_role: str, required_role: str) -> bool:
    """Return True if `user_role` meets or exceeds `required_role` in the RBAC hierarchy."""
    if user_role not in ROLE_LEVELS or required_role not in ROLE_LEVELS:
        return False
    return ROLE_LEVELS[user_role] >= ROLE_LEVELS[required_role]


def _public_user_dict(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": int(row["id"]),
        "username": str(row["username"]),
        "role": str(row["role"]),
        "is_active": bool(row["is_active"]),
        "created_at": float(row["created_at"]),
        "updated_at": float(row["updated_at"]),
    }


def _campaign_block_history_dict(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": int(row["id"]),
        "project_id": str(row["project_id"] or ""),
        "snapshot_id": str(row["snapshot_id"] or ""),
        "block_id": str(row["block_id"] or ""),
        "block_sha256": str(row["block_sha256"] or ""),
        "block_payload": json.loads(row["block_payload_json"] or "{}"),
        "resolutions": json.loads(row["resolutions_json"] or "{}"),
        "prev_snapshot": json.loads(row["prev_snapshot_json"] or "{}"),
        "merged_snapshot": json.loads(row["merged_snapshot_json"] or "{}"),
        "author": str(row["author"] or ""),
        "actor": str(row["actor"] or ""),
        "status": str(row["status"]),
        "note": str(row["note"] or ""),
        "created_at": float(row["created_at"]),
        "updated_at": float(row["updated_at"]),
        "approved_at": float(row["approved_at"]) if row["approved_at"] is not None else None,
        "rolled_back_at": float(row["rolled_back_at"]) if row["rolled_back_at"] is not None else None,
    }


def _job_dict(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "job_id": str(row["job_id"]),
        "job_type": str(row["job_type"]),
        "status": str(row["status"]),
        "owner_user_id": int(row["owner_user_id"]) if row["owner_user_id"] is not None else None,
        "payload": json.loads(row["payload_json"] or "{}"),
        "result": json.loads(row["result_json"] or "{}"),
        "error_text": str(row["error_text"] or ""),
        "created_at": float(row["created_at"]),
        "updated_at": float(row["updated_at"]),
    }


def _campaign_block_history_dict(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": int(row["id"]),
        "project_id": str(row["project_id"] or ""),
        "snapshot_id": str(row["snapshot_id"] or ""),
        "block_id": str(row["block_id"] or ""),
        "block_sha256": str(row["block_sha256"] or ""),
        "block_payload": json.loads(row["block_payload_json"] or "{}"),
        "resolutions": json.loads(row["resolutions_json"] or "{}"),
        "prev_snapshot": json.loads(row["prev_snapshot_json"] or "{}"),
        "merged_snapshot": json.loads(row["merged_snapshot_json"] or "{}"),
        "author": str(row["author"] or ""),
        "actor": str(row["actor"] or ""),
        "status": str(row["status"]),
        "note": str(row["note"] or ""),
        "created_at": float(row["created_at"]),
        "updated_at": float(row["updated_at"]),
        "approved_at": float(row["approved_at"]) if row["approved_at"] is not None else None,
        "rolled_back_at": float(row["rolled_back_at"]) if row["rolled_back_at"] is not None else None,
    }


def compute_recipe_status(recipe: dict[str, Any]) -> dict[str, Any]:
    """Evaluate whether a paperdoll recipe has all required 3D/skin/track fields or has missing pieces."""
    r = recipe or {}
    missing: list[str] = []
    if not str(r.get("body_mesh_sha") or "").strip():
        missing.append("body_mesh")
    if not str(r.get("skin_texture_sha") or "").strip():
        missing.append("skin_texture")

    inf = r.get("infantry_track") if isinstance(r.get("infantry_track"), dict) else {}
    cav = r.get("cavalry_track") if isinstance(r.get("cavalry_track"), dict) else {}
    inf_on = bool(inf.get("enabled"))
    cav_on = bool(cav.get("enabled"))
    has_skel = bool(
        (inf_on and str(inf.get("skeleton") or "").strip())
        or (cav_on and str(cav.get("skeleton") or "").strip())
        or str(r.get("skeleton") or "").strip()
    )
    if not has_skel:
        missing.append("skeleton")
    if cav_on and not str(cav.get("mount_mesh_sha") or r.get("mount_mesh_sha") or "").strip():
        missing.append("mount_mesh")

    if r.get("stub") and not str(r.get("body_mesh_sha") or "").strip():
        status = "stub"
    elif not missing:
        status = "ready"
    else:
        status = "incomplete"
    return {"status": status, "is_ready": not missing, "missing_fields": missing}


class RuntimeDB:
    """SQLite persistence layer for `runtime.db` (`users`, `sessions`, `jobs`)."""

    def __init__(
        self,
        db_path: Path | str | None = None,
        *,
        config: FactoryConfig | None = None,
    ) -> None:
        self.db_path = resolve_runtime_db_path(config=config, db_path=db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(str(self.db_path), timeout=10.0)
        conn.row_factory = sqlite3.Row
        try:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute("PRAGMA foreign_keys=ON;")
            conn.execute("PRAGMA busy_timeout=5000;")
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    role TEXT NOT NULL CHECK (role IN ('admin', 'editor', 'viewer')),
                    is_active INTEGER NOT NULL DEFAULT 1,
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                );

                CREATE TABLE IF NOT EXISTS sessions (
                    token_hash TEXT PRIMARY KEY,
                    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                    created_at REAL NOT NULL,
                    expires_at REAL NOT NULL,
                    last_seen_at REAL NOT NULL,
                    ip_address TEXT NOT NULL DEFAULT '',
                    user_agent TEXT NOT NULL DEFAULT ''
                );
                CREATE INDEX IF NOT EXISTS idx_sessions_user_id ON sessions(user_id);
                CREATE INDEX IF NOT EXISTS idx_sessions_expires_at ON sessions(expires_at);

                CREATE TABLE IF NOT EXISTS jobs (
                    job_id TEXT PRIMARY KEY,
                    job_type TEXT NOT NULL,
                    status TEXT NOT NULL CHECK (status IN ('queued', 'running', 'succeeded', 'failed', 'cancelled')),
                    owner_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
                    payload_json TEXT NOT NULL DEFAULT '{}',
                    result_json TEXT NOT NULL DEFAULT '{}',
                    error_text TEXT NOT NULL DEFAULT '',
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_jobs_status ON jobs(status);

                CREATE TABLE IF NOT EXISTS mesh_user_tags (
                    mesh_sha256 TEXT PRIMARY KEY,
                    culture TEXT NOT NULL DEFAULT '',
                    armour_tier TEXT NOT NULL DEFAULT '',
                    tags_json TEXT NOT NULL DEFAULT '[]',
                    note TEXT NOT NULL DEFAULT '',
                    updated_at REAL NOT NULL
                );

                CREATE TABLE IF NOT EXISTS campaign_block_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    project_id TEXT NOT NULL DEFAULT 'default',
                    snapshot_id TEXT NOT NULL DEFAULT 'snapshot_0',
                    block_id TEXT NOT NULL DEFAULT '',
                    block_sha256 TEXT NOT NULL DEFAULT '',
                    block_payload_json TEXT NOT NULL DEFAULT '{}',
                    resolutions_json TEXT NOT NULL DEFAULT '{}',
                    prev_snapshot_json TEXT NOT NULL DEFAULT '{}',
                    merged_snapshot_json TEXT NOT NULL DEFAULT '{}',
                    author TEXT NOT NULL DEFAULT '',
                    actor TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL CHECK (status IN ('pending', 'approved', 'rolled_back')),
                    note TEXT NOT NULL DEFAULT '',
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL,
                    approved_at REAL,
                    rolled_back_at REAL
                );
                CREATE INDEX IF NOT EXISTS idx_campaign_block_history_project
                    ON campaign_block_history(project_id, created_at DESC);
                CREATE INDEX IF NOT EXISTS idx_campaign_block_history_status
                    ON campaign_block_history(status);

                CREATE TABLE IF NOT EXISTS paperdoll_recipes (
                    recipe_code TEXT PRIMARY KEY,
                    project_id TEXT NOT NULL DEFAULT '',
                    label TEXT NOT NULL DEFAULT '',
                    recipe_sha256 TEXT NOT NULL DEFAULT '',
                    source_unit_id TEXT NOT NULL DEFAULT '',
                    recipe_json TEXT NOT NULL DEFAULT '{}',
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_paperdoll_recipes_updated
                    ON paperdoll_recipes(updated_at DESC);
                """
            )
            cols = {r["name"] for r in conn.execute("PRAGMA table_info(paperdoll_recipes)").fetchall()}
            if "project_id" not in cols:
                conn.execute("ALTER TABLE paperdoll_recipes ADD COLUMN project_id TEXT NOT NULL DEFAULT ''")

    # ------------------------------------------------------------------
    # Users & Auth
    # ------------------------------------------------------------------
    def user_count(self) -> int:
        with self._connect() as conn:
            row = conn.execute("SELECT COUNT(*) AS cnt FROM users").fetchone()
            return int(row["cnt"]) if row else 0

    def create_user(self, username: str, password: str, role: str = "viewer") -> dict[str, Any]:
        clean_user = username.strip()
        if not clean_user:
            raise ValueError("Username must not be empty")
        if role not in VALID_ROLES:
            raise ValueError(f"Invalid role '{role}'. Must be one of {VALID_ROLES}")
        pw_hash = hash_password(password)
        now = time.time()
        with self._connect() as conn:
            try:
                cur = conn.execute(
                    """
                    INSERT INTO users (username, password_hash, role, is_active, created_at, updated_at)
                    VALUES (?, ?, ?, 1, ?, ?)
                    """,
                    (clean_user, pw_hash, role, now, now),
                )
            except sqlite3.IntegrityError as exc:
                raise ValueError(f"User '{clean_user}' already exists") from exc
            row = conn.execute("SELECT * FROM users WHERE id = ?", (cur.lastrowid,)).fetchone()
            assert row is not None
            return _public_user_dict(row)

    def ensure_bootstrap_admin(self, username: str, password: str) -> dict[str, Any] | None:
        """Create an initial admin user only if the `users` table is empty."""
        if self.user_count() > 0:
            return None
        return self.create_user(username=username, password=password, role="admin")

    def get_user_by_username(self, username: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM users WHERE username = ?", (username.strip(),)).fetchone()
            return _public_user_dict(row) if row else None

    def get_user_by_id(self, user_id: int) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
            return _public_user_dict(row) if row else None

    def list_users(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM users ORDER BY id ASC").fetchall()
            return [_public_user_dict(r) for r in rows]

    def update_user_role(self, username: str, role: str) -> dict[str, Any] | None:
        if role not in VALID_ROLES:
            raise ValueError(f"Invalid role '{role}'. Must be one of {VALID_ROLES}")
        now = time.time()
        with self._connect() as conn:
            cur = conn.execute(
                "UPDATE users SET role = ?, updated_at = ? WHERE username = ?",
                (role, now, username.strip()),
            )
            if cur.rowcount == 0:
                return None
            row = conn.execute("SELECT * FROM users WHERE username = ?", (username.strip(),)).fetchone()
            return _public_user_dict(row) if row else None

    def set_user_active(self, username: str, is_active: bool) -> dict[str, Any] | None:
        now = time.time()
        with self._connect() as conn:
            cur = conn.execute(
                "UPDATE users SET is_active = ?, updated_at = ? WHERE username = ?",
                (1 if is_active else 0, now, username.strip()),
            )
            if cur.rowcount == 0:
                return None
            row = conn.execute("SELECT * FROM users WHERE username = ?", (username.strip(),)).fetchone()
            return _public_user_dict(row) if row else None

    def authenticate_user(self, username: str, password: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM users WHERE username = ?", (username.strip(),)).fetchone()
            if not row or not int(row["is_active"]):
                return None
            if not verify_password(password, str(row["password_hash"])):
                return None
            return _public_user_dict(row)

    # ------------------------------------------------------------------
    # Sessions
    # ------------------------------------------------------------------
    def create_session(
        self,
        user_id: int,
        *,
        ttl_seconds: int = 86400 * 7,
        ip_address: str = "",
        user_agent: str = "",
    ) -> dict[str, Any]:
        raw_token = secrets.token_urlsafe(32)
        tok_hash = hash_session_token(raw_token)
        now = time.time()
        expires_at = now + max(1, int(ttl_seconds))
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO sessions (token_hash, user_id, created_at, expires_at, last_seen_at, ip_address, user_agent)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (tok_hash, user_id, now, expires_at, now, ip_address[:128], user_agent[:256]),
            )
        return {
            "token": raw_token,
            "user_id": user_id,
            "created_at": now,
            "expires_at": expires_at,
        }

    def get_session_user(self, raw_token: str) -> dict[str, Any] | None:
        if not raw_token:
            return None
        tok_hash = hash_session_token(raw_token)
        now = time.time()
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT s.expires_at, u.*
                FROM sessions s
                JOIN users u ON u.id = s.user_id
                WHERE s.token_hash = ?
                """,
                (tok_hash,),
            ).fetchone()
            if not row:
                return None
            if float(row["expires_at"]) <= now:
                conn.execute("DELETE FROM sessions WHERE token_hash = ?", (tok_hash,))
                return None
            if not int(row["is_active"]):
                return None
            conn.execute(
                "UPDATE sessions SET last_seen_at = ? WHERE token_hash = ?",
                (now, tok_hash),
            )
            user = _public_user_dict(row)
            user["session_expires_at"] = float(row["expires_at"])
            return user

    def delete_session(self, raw_token: str) -> bool:
        if not raw_token:
            return False
        tok_hash = hash_session_token(raw_token)
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM sessions WHERE token_hash = ?", (tok_hash,))
            return cur.rowcount > 0

    def delete_user_sessions(self, user_id: int) -> int:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM sessions WHERE user_id = ?", (user_id,))
            return int(cur.rowcount)

    def purge_expired_sessions(self) -> int:
        now = time.time()
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM sessions WHERE expires_at <= ?", (now,))
            return int(cur.rowcount)

    # ------------------------------------------------------------------
    # Jobs
    # ------------------------------------------------------------------
    def create_job(
        self,
        job_id: str,
        job_type: str,
        *,
        owner_user_id: int | None = None,
        payload: dict[str, Any] | None = None,
        status: str = "queued",
    ) -> dict[str, Any]:
        if status not in VALID_JOB_STATUSES:
            raise ValueError(f"Invalid job status '{status}'")
        now = time.time()
        payload_str = json.dumps(payload or {}, ensure_ascii=False)
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO jobs (job_id, job_type, status, owner_user_id, payload_json, result_json, error_text, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, '{}', '', ?, ?)
                """,
                (job_id, job_type, status, owner_user_id, payload_str, now, now),
            )
            row = conn.execute("SELECT * FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
            assert row is not None
            return _job_dict(row)

    def update_job(
        self,
        job_id: str,
        *,
        status: str | None = None,
        result: dict[str, Any] | None = None,
        error_text: str | None = None,
    ) -> dict[str, Any] | None:
        if status is not None and status not in VALID_JOB_STATUSES:
            raise ValueError(f"Invalid job status '{status}'")
        now = time.time()
        with self._connect() as conn:
            existing = conn.execute("SELECT * FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
            if not existing:
                return None
            new_status = status if status is not None else str(existing["status"])
            new_result = json.dumps(result, ensure_ascii=False) if result is not None else str(existing["result_json"])
            new_error = error_text if error_text is not None else str(existing["error_text"])
            conn.execute(
                """
                UPDATE jobs
                SET status = ?, result_json = ?, error_text = ?, updated_at = ?
                WHERE job_id = ?
                """,
                (new_status, new_result, new_error, now, job_id),
            )
            row = conn.execute("SELECT * FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
            return _job_dict(row) if row else None

    def get_job(self, job_id: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM jobs WHERE job_id = ?", (job_id,)).fetchone()
            return _job_dict(row) if row else None

    def list_jobs(self, *, status: str | None = None, limit: int = 50) -> list[dict[str, Any]]:
        with self._connect() as conn:
            if status is not None:
                rows = conn.execute(
                    "SELECT * FROM jobs WHERE status = ? ORDER BY created_at DESC LIMIT ?",
                    (status, max(1, int(limit))),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM jobs ORDER BY created_at DESC LIMIT ?",
                    (max(1, int(limit)),),
                ).fetchall()
            return [_job_dict(r) for r in rows]

    def list_mesh_tags(self) -> dict[str, dict[str, Any]]:
        """Return all user-defined mesh filter tags keyed by `mesh_sha256`."""
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM mesh_user_tags ORDER BY updated_at DESC").fetchall()
            out: dict[str, dict[str, Any]] = {}
            for row in rows:
                try:
                    tags = json.loads(row["tags_json"] or "[]")
                except Exception:
                    tags = []
                out[str(row["mesh_sha256"])] = {
                    "mesh_sha256": str(row["mesh_sha256"]),
                    "culture": str(row["culture"] or ""),
                    "armour_tier": str(row["armour_tier"] or ""),
                    "tags": [str(t) for t in tags if str(t).strip()],
                    "note": str(row["note"] or ""),
                    "updated_at": float(row["updated_at"]),
                }
            return out

    def upsert_mesh_tag(
        self,
        mesh_sha256: str,
        *,
        culture: str = "",
        armour_tier: str = "",
        tags: list[str] | None = None,
        note: str = "",
    ) -> dict[str, Any]:
        """Insert or update user-defined filter tags for a body/equipment `.mesh` SHA-256."""
        sha = str(mesh_sha256 or "").strip().lower()
        if not sha:
            raise ValueError("mesh_sha256 is required")
        clean_tags = sorted({str(t).strip() for t in (tags or []) if str(t).strip()})
        now = time.time()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO mesh_user_tags (mesh_sha256, culture, armour_tier, tags_json, note, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(mesh_sha256) DO UPDATE SET
                    culture = excluded.culture,
                    armour_tier = excluded.armour_tier,
                    tags_json = excluded.tags_json,
                    note = excluded.note,
                    updated_at = excluded.updated_at
                """,
                (sha, str(culture or "").strip(), str(armour_tier or "").strip(), json.dumps(clean_tags, ensure_ascii=False), str(note or "").strip(), now),
            )
        return {
            "mesh_sha256": sha,
            "culture": str(culture or "").strip(),
            "armour_tier": str(armour_tier or "").strip(),
            "tags": clean_tags,
            "note": str(note or "").strip(),
            "updated_at": now,
        }

    # ------------------------------------------------------------------
    # Campaign Block Merge History, Approval & Rollback
    # ------------------------------------------------------------------
    def record_campaign_block_history(
        self,
        *,
        project_id: str = "default",
        snapshot_id: str = "snapshot_0",
        block_id: str = "",
        block_sha256: str = "",
        block_payload: dict[str, Any] | None = None,
        resolutions: dict[str, str] | None = None,
        prev_snapshot: dict[str, Any] | None = None,
        merged_snapshot: dict[str, Any] | None = None,
        author: str = "",
        actor: str = "",
        status: str = "pending",
        note: str = "",
    ) -> dict[str, Any]:
        """Persist a campaign block merge proposal/application with previous snapshot for rollback."""
        if status not in VALID_BLOCK_HISTORY_STATUSES:
            raise ValueError(
                f"Invalid block history status '{status}'. Must be one of {VALID_BLOCK_HISTORY_STATUSES}"
            )
        payload_obj = dict(block_payload or {})
        clean_block_id = str(block_id or payload_obj.get("block_id") or "custom_block").strip()
        clean_sha = str(block_sha256 or payload_obj.get("block_sha256") or "").strip().lower()
        if not clean_sha:
            raw = json.dumps(payload_obj, sort_keys=True, ensure_ascii=False)
            clean_sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()

        now = time.time()
        approved_at = now if status == "approved" else None
        rolled_back_at = now if status == "rolled_back" else None
        clean_author = str(author or "").strip()
        clean_actor = str(actor or (clean_author if status != "pending" else "")).strip()

        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO campaign_block_history (
                    project_id, snapshot_id, block_id, block_sha256,
                    block_payload_json, resolutions_json, prev_snapshot_json, merged_snapshot_json,
                    author, actor, status, note, created_at, updated_at, approved_at, rolled_back_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    str(project_id or "default").strip() or "default",
                    str(snapshot_id or "snapshot_0").strip() or "snapshot_0",
                    clean_block_id,
                    clean_sha,
                    json.dumps(payload_obj, ensure_ascii=False),
                    json.dumps(resolutions or {}, ensure_ascii=False),
                    json.dumps(prev_snapshot or {}, ensure_ascii=False),
                    json.dumps(merged_snapshot or {}, ensure_ascii=False),
                    clean_author,
                    clean_actor,
                    status,
                    str(note or "").strip(),
                    now,
                    now,
                    approved_at,
                    rolled_back_at,
                ),
            )
            row = conn.execute(
                "SELECT * FROM campaign_block_history WHERE id = ?",
                (cur.lastrowid,),
            ).fetchone()
            assert row is not None
            return _campaign_block_history_dict(row)

    def get_campaign_block_history(self, history_id: int) -> dict[str, Any] | None:
        """Return a single campaign block history record by ID."""
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM campaign_block_history WHERE id = ?",
                (int(history_id),),
            ).fetchone()
            return _campaign_block_history_dict(row) if row else None

    def list_campaign_block_history(
        self,
        *,
        project_id: str | None = None,
        snapshot_id: str | None = None,
        status: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[dict[str, Any]]:
        """List campaign block merge history records, newest first."""
        clauses: list[str] = []
        params: list[Any] = []
        if project_id:
            clauses.append("project_id = ?")
            params.append(str(project_id).strip())
        if snapshot_id:
            clauses.append("snapshot_id = ?")
            params.append(str(snapshot_id).strip())
        if status:
            if status not in VALID_BLOCK_HISTORY_STATUSES:
                raise ValueError(
                    f"Invalid block history status '{status}'. Must be one of {VALID_BLOCK_HISTORY_STATUSES}"
                )
            clauses.append("status = ?")
            params.append(status)

        where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        lim = max(1, min(int(limit), 500))
        off = max(0, int(offset))
        with self._connect() as conn:
            rows = conn.execute(
                f"""
                SELECT * FROM campaign_block_history
                {where_sql}
                ORDER BY created_at DESC, id DESC
                LIMIT ? OFFSET ?
                """,
                (*params, lim, off),
            ).fetchall()
            return [_campaign_block_history_dict(r) for r in rows]

    def approve_campaign_block_history(
        self,
        history_id: int,
        *,
        actor: str = "",
        note: str = "",
    ) -> dict[str, Any] | None:
        """Approve a pending campaign block merge entry."""
        now = time.time()
        with self._connect() as conn:
            existing = conn.execute(
                "SELECT * FROM campaign_block_history WHERE id = ?",
                (int(history_id),),
            ).fetchone()
            if not existing:
                return None
            current_status = str(existing["status"])
            if current_status != "pending":
                raise ValueError(f"Cannot approve history #{history_id} from status '{current_status}'")
            new_note = str(note).strip() if note else str(existing["note"] or "")
            conn.execute(
                """
                UPDATE campaign_block_history
                SET status = 'approved', actor = ?, note = ?, approved_at = ?, updated_at = ?
                WHERE id = ?
                """,
                (str(actor or "").strip(), new_note, now, now, int(history_id)),
            )
            row = conn.execute(
                "SELECT * FROM campaign_block_history WHERE id = ?",
                (int(history_id),),
            ).fetchone()
            return _campaign_block_history_dict(row) if row else None

    def rollback_campaign_block_history(
        self,
        history_id: int,
        *,
        actor: str = "",
        note: str = "",
    ) -> dict[str, Any] | None:
        """Roll back a pending or approved campaign block merge entry, returning its `prev_snapshot`."""
        now = time.time()
        with self._connect() as conn:
            existing = conn.execute(
                "SELECT * FROM campaign_block_history WHERE id = ?",
                (int(history_id),),
            ).fetchone()
            if not existing:
                return None
            current_status = str(existing["status"])
            if current_status == "rolled_back":
                raise ValueError(f"History #{history_id} is already rolled_back")
            new_note = str(note).strip() if note else str(existing["note"] or "")
            conn.execute(
                """
                UPDATE campaign_block_history
                SET status = 'rolled_back', actor = ?, note = ?, rolled_back_at = ?, updated_at = ?
                WHERE id = ?
                """,
                (str(actor or "").strip(), new_note, now, now, int(history_id)),
            )
            row = conn.execute(
                "SELECT * FROM campaign_block_history WHERE id = ?",
                (int(history_id),),
            ).fetchone()
            return _campaign_block_history_dict(row) if row else None

    # ------------------------------------------------------------------
    # Paperdoll Recipes (Decoupled Recipe Code Registry)
    # ------------------------------------------------------------------

    def save_paperdoll_recipe(
        self,
        recipe: dict[str, Any],
        *,
        recipe_code: str = "",
        project_id: str = "",
        label: str = "",
    ) -> dict[str, Any]:
        """Store or update a paperdoll recipe with a stable `recipe_code`, optional `project_id`, and SHA-256."""
        import re

        canonical = json.dumps(recipe or {}, ensure_ascii=False, sort_keys=True)
        r_sha = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        src_uid = str((recipe or {}).get("unit_id") or "").strip()
        raw_code = str(recipe_code or "").strip()
        if not raw_code:
            base = (src_uid.split("__")[-1] if src_uid else "custom_unit")
            slug = re.sub(r"[^a-z0-9_]+", "_", base.lower()).strip("_") or "unit"
            raw_code = f"rcp_{slug[:24]}_{r_sha[:8]}"
        else:
            raw_code = re.sub(r"[^a-zA-Z0-9_.-]+", "_", raw_code).strip("_") or f"rcp_{r_sha[:8]}"

        now = time.time()
        clean_label = str(label or "").strip() or src_uid.split("__")[-1] or raw_code
        clean_proj = str(project_id or "").strip()
        with self._connect() as conn:
            existing = conn.execute(
                "SELECT created_at, project_id FROM paperdoll_recipes WHERE recipe_code = ?",
                (raw_code,),
            ).fetchone()
            created_at = float(existing["created_at"]) if existing else now
            if not clean_proj and existing is not None:
                clean_proj = str(existing["project_id"] or "")
            conn.execute(
                """
                INSERT INTO paperdoll_recipes (
                    recipe_code, project_id, label, recipe_sha256, source_unit_id, recipe_json, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(recipe_code) DO UPDATE SET
                    project_id = excluded.project_id,
                    label = excluded.label,
                    recipe_sha256 = excluded.recipe_sha256,
                    source_unit_id = excluded.source_unit_id,
                    recipe_json = excluded.recipe_json,
                    updated_at = excluded.updated_at
                """,
                (raw_code, clean_proj, clean_label, r_sha, src_uid, canonical, created_at, now),
            )
        parsed = json.loads(canonical)
        st = compute_recipe_status(parsed)
        return {
            "recipe_code": raw_code,
            "project_id": clean_proj,
            "label": clean_label,
            "recipe_sha256": r_sha,
            "source_unit_id": src_uid,
            "recipe": parsed,
            **st,
            "created_at": created_at,
            "updated_at": now,
        }

    def get_paperdoll_recipe(self, recipe_code: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM paperdoll_recipes WHERE recipe_code = ?",
                (str(recipe_code or "").strip(),),
            ).fetchone()
        if row is None:
            return None
        parsed = json.loads(row["recipe_json"] or "{}")
        st = compute_recipe_status(parsed)
        return {
            "recipe_code": row["recipe_code"],
            "project_id": str(row["project_id"] or "") if "project_id" in row.keys() else "",
            "label": row["label"],
            "recipe_sha256": row["recipe_sha256"],
            "source_unit_id": row["source_unit_id"],
            "recipe": parsed,
            **st,
            "created_at": row["created_at"],
            "updated_at": row["updated_at"],
        }

    def list_paperdoll_recipes(
        self,
        *,
        project_id: str | None = None,
        q: str | None = None,
        status: str | None = None,
        limit: int = 200,
    ) -> list[dict[str, Any]]:
        clauses: list[str] = []
        params: list[Any] = []
        if project_id:
            clauses.append("project_id = ?")
            params.append(str(project_id).strip())
        if q:
            pat = f"%{str(q).strip().lower()}%"
            clauses.append("(lower(recipe_code) LIKE ? OR lower(label) LIKE ? OR lower(source_unit_id) LIKE ? OR lower(project_id) LIKE ?)")
            params.extend([pat, pat, pat, pat])
        where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        params.append(max(1, int(limit)))
        with self._connect() as conn:
            rows = conn.execute(
                f"SELECT * FROM paperdoll_recipes {where_sql} ORDER BY updated_at DESC LIMIT ?",
                params,
            ).fetchall()
        st_filter = str(status or "").strip().lower()
        out: list[dict[str, Any]] = []
        for row in rows:
            parsed = json.loads(row["recipe_json"] or "{}")
            st = compute_recipe_status(parsed)
            if st_filter == "missing" and st["is_ready"]:
                continue
            if st_filter in {"ready", "incomplete", "stub"} and st["status"] != st_filter:
                continue
            out.append(
                {
                    "recipe_code": row["recipe_code"],
                    "project_id": str(row["project_id"] or "") if "project_id" in row.keys() else "",
                    "label": row["label"],
                    "recipe_sha256": row["recipe_sha256"],
                    "source_unit_id": row["source_unit_id"],
                    "recipe": parsed,
                    **st,
                    "created_at": row["created_at"],
                    "updated_at": row["updated_at"],
                }
            )
        return out

    def delete_paperdoll_recipe(self, recipe_code: str) -> bool:
        with self._connect() as conn:
            cur = conn.execute(
                "DELETE FROM paperdoll_recipes WHERE recipe_code = ?",
                (str(recipe_code or "").strip(),),
            )
            return cur.rowcount > 0
