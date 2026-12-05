"""FastAPI authentication, RBAC, and CAS delta-sync routers.

Provides:
- `auth_router` (`APIRouter(prefix="/api/auth")`): login, logout, session lookup, bootstrap & user role management
- `cas_router` (`APIRouter(prefix="/api/cas")`): `POST /api/cas/has-blobs` (batch cap <= 1000) and `POST /api/cas/upload` (server-side SHA-256 recomputation)
- `require_user` and `require_role(role)` FastAPI dependencies backed by `runtime.db`
"""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path
from typing import Any, Callable, Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response
from pydantic import BaseModel, Field

from m2tw_core.cas import classify_vault, object_path, store_object
from m2tw_core.config import FactoryConfig
from m2tw_core.runtime_db import (
    RuntimeDB,
    VALID_ROLES,
    role_satisfies,
)

SESSION_COOKIE_NAME = "m2ex_session"
MAX_HAS_BLOBS_BATCH = 1000
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

auth_router = APIRouter(prefix="/api/auth", tags=["auth"])
cas_router = APIRouter(prefix="/api/cas", tags=["cas"])
router = auth_router


class LoginReq(BaseModel):
    username: str
    password: str
    ttl_seconds: int = Field(default=86400 * 7, ge=60, le=86400 * 30)


class CreateUserReq(BaseModel):
    username: str
    password: str
    role: Literal["admin", "editor", "viewer"] = "viewer"


class UpdateRoleReq(BaseModel):
    role: Literal["admin", "editor", "viewer"]


class BootstrapAdminReq(BaseModel):
    username: str
    password: str


class HasBlobsReq(BaseModel):
    hashes: list[str]
    vault: Literal["auto", "data", "media"] = "auto"


def _get_cfg(request: Request) -> FactoryConfig:
    cfg_path = getattr(request.app.state, "config_path", None) or os.environ.get("M2EX_CONFIG") or None
    return FactoryConfig.load(cfg_path)


def get_runtime_db(request: Request) -> RuntimeDB:
    """Resolve `RuntimeDB` from `app.state.runtime_db` or `FactoryConfig`."""
    existing = getattr(request.app.state, "runtime_db", None)
    if isinstance(existing, RuntimeDB):
        return existing
    db_path = getattr(request.app.state, "runtime_db_path", None)
    cfg = _get_cfg(request)
    db = RuntimeDB(db_path=db_path, config=cfg)
    request.app.state.runtime_db = db
    return db


def extract_session_token(request: Request) -> str:
    """Extract session token from HTTP-only cookie or `Authorization: Bearer ...` header."""
    auth_header = request.headers.get("authorization", "")
    if auth_header.lower().startswith("bearer "):
        token = auth_header[7:].strip()
        if token:
            return token
    cookie_token = request.cookies.get(SESSION_COOKIE_NAME, "").strip()
    return cookie_token


def get_current_user(request: Request) -> dict[str, Any] | None:
    """Return the authenticated user dict for the current request, or None."""
    token = extract_session_token(request)
    if not token:
        return None
    db = get_runtime_db(request)
    return db.get_session_user(token)


def require_user(request: Request) -> dict[str, Any]:
    """FastAPI dependency requiring an authenticated, active session."""
    user = get_current_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Authentication required")
    return user


def require_role(required_role: str) -> Callable[[dict[str, Any]], dict[str, Any]]:
    """FastAPI dependency factory enforcing RBAC role (`viewer` < `editor` < `admin`)."""
    if required_role not in VALID_ROLES:
        raise ValueError(f"Invalid required_role '{required_role}'. Must be one of {VALID_ROLES}")

    def _dependency(user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
        if not role_satisfies(str(user.get("role", "")), required_role):
            raise HTTPException(
                status_code=403,
                detail=f"Insufficient permissions: requires '{required_role}' role",
            )
        return user

    return _dependency


def _is_https_request(request: Request) -> bool:
    proto = request.headers.get("x-forwarded-proto", "").split(",")[0].strip().lower()
    if proto == "https":
        return True
    return request.url.scheme == "https"


# ----------------------------------------------------------------------
# Auth Endpoints (/api/auth)
# ----------------------------------------------------------------------
@auth_router.post("/bootstrap")
def api_auth_bootstrap(req: BootstrapAdminReq, request: Request) -> dict[str, Any]:
    """Create the initial admin user only when no users exist yet."""
    db = get_runtime_db(request)
    try:
        user = db.ensure_bootstrap_admin(req.username, req.password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if user is None:
        raise HTTPException(status_code=409, detail="Users already exist; bootstrap disabled")
    return {"user": user}


@auth_router.post("/login")
def api_auth_login(req: LoginReq, request: Request, response: Response) -> dict[str, Any]:
    db = get_runtime_db(request)
    user = db.authenticate_user(req.username, req.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    client_ip = request.headers.get("x-forwarded-for", "").split(",")[0].strip()
    if not client_ip and request.client:
        client_ip = request.client.host
    user_agent = request.headers.get("user-agent", "")

    session = db.create_session(
        int(user["id"]),
        ttl_seconds=req.ttl_seconds,
        ip_address=client_ip,
        user_agent=user_agent,
    )
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=session["token"],
        max_age=req.ttl_seconds,
        httponly=True,
        samesite="lax",
        secure=_is_https_request(request),
    )
    return {
        "user": user,
        "token": session["token"],
        "expires_at": session["expires_at"],
    }


@auth_router.post("/logout")
def api_auth_logout(request: Request, response: Response) -> dict[str, Any]:
    token = extract_session_token(request)
    deleted = False
    if token:
        deleted = get_runtime_db(request).delete_session(token)
    response.delete_cookie(key=SESSION_COOKIE_NAME)
    return {"ok": True, "revoked": deleted}


@auth_router.get("/me")
def api_auth_me(user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    return {"user": user}


@auth_router.get("/users")
def api_auth_list_users(
    request: Request,
    _admin: dict[str, Any] = Depends(require_role("admin")),
) -> dict[str, Any]:
    return {"users": get_runtime_db(request).list_users()}


@auth_router.post("/users")
def api_auth_create_user(
    req: CreateUserReq,
    request: Request,
    _admin: dict[str, Any] = Depends(require_role("admin")),
) -> dict[str, Any]:
    try:
        user = get_runtime_db(request).create_user(req.username, req.password, role=req.role)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"user": user}


@auth_router.patch("/users/{username}/role")
def api_auth_update_role(
    username: str,
    req: UpdateRoleReq,
    request: Request,
    _admin: dict[str, Any] = Depends(require_role("admin")),
) -> dict[str, Any]:
    try:
        user = get_runtime_db(request).update_user_role(username, req.role)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not user:
        raise HTTPException(status_code=404, detail=f"User '{username}' not found")
    return {"user": user}


# ----------------------------------------------------------------------
# CAS Delta Sync Endpoints (/api/cas)
# ----------------------------------------------------------------------
def _normalize_sha256(digest: str) -> str:
    clean = digest.strip().lower()
    if not _SHA256_RE.match(clean):
        raise HTTPException(status_code=400, detail=f"Invalid SHA-256 digest: '{digest}'")
    return clean


def _blob_exists(cfg: FactoryConfig, digest: str, vault: str) -> bool:
    if vault in ("data", "auto") and object_path(cfg.data_objects_dir, digest).is_file():
        return True
    if vault in ("media", "auto") and object_path(cfg.media_objects_dir, digest).is_file():
        return True
    return False


@cas_router.post("/has-blobs")
def api_cas_has_blobs(
    req: HasBlobsReq,
    request: Request,
    _user: dict[str, Any] = Depends(require_role("viewer")),
) -> dict[str, Any]:
    """Check which SHA-256 blobs already exist in CAS (batch capped at 1,000 hashes)."""
    if len(req.hashes) > MAX_HAS_BLOBS_BATCH:
        raise HTTPException(
            status_code=400,
            detail=f"Batch size {len(req.hashes)} exceeds maximum of {MAX_HAS_BLOBS_BATCH} hashes",
        )
    cfg = _get_cfg(request)
    present: list[str] = []
    missing: list[str] = []
    seen: set[str] = set()
    for raw_hash in req.hashes:
        digest = _normalize_sha256(raw_hash)
        if digest in seen:
            continue
        seen.add(digest)
        if _blob_exists(cfg, digest, req.vault):
            present.append(digest)
        else:
            missing.append(digest)
    return {
        "present": present,
        "missing": missing,
        "checked": len(seen),
        "vault": req.vault,
    }


@cas_router.post("/upload")
async def api_cas_upload(
    request: Request,
    vault: Literal["auto", "data", "media"] = Query("auto"),
    rel_path: str = Query(""),
    _user: dict[str, Any] = Depends(require_role("editor")),
) -> dict[str, Any]:
    """Upload a raw blob into CAS.

    Always recomputes SHA-256 server-side and never trusts any client-supplied hash.
    Skips 0-byte payloads.
    """
    payload = await request.body()
    size_bytes = len(payload)
    server_sha256 = hashlib.sha256(payload).hexdigest()

    if size_bytes == 0:
        return {
            "sha256": server_sha256,
            "size_bytes": 0,
            "skipped": True,
            "reason": "empty_blob",
            "deduplicated": False,
        }

    cfg = _get_cfg(request)
    target_vault = classify_vault(rel_path or "blob.bin", size_bytes) if vault == "auto" else vault
    objects_root = cfg.objects_dir_for_vault(target_vault)
    objects_root.mkdir(parents=True, exist_ok=True)

    # Write to temp file and store via CAS atomic primitive
    tmp_path = objects_root / f".upload-{server_sha256}-{os.getpid()}.tmp"
    try:
        tmp_path.write_bytes(payload)
        stored_new = store_object(tmp_path, objects_root, server_sha256)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass

    return {
        "sha256": server_sha256,
        "vault": target_vault,
        "size_bytes": size_bytes,
        "skipped": False,
        "deduplicated": not stored_new,
    }
