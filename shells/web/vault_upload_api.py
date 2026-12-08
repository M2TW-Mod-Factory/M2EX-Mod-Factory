"""Atomic FastAPI router for Browser Local Upload Ingest, Vault .tga Preview, and Auto-Setup."""

from __future__ import annotations

import base64
import io
import re
import shutil
import zipfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import Response

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.reconstruct import load_mod_index
from m2tw_studio.composer_service import render_tga_to_png as _render_tga_to_png

router = APIRouter(tags=["vault", "upload"])


def _cfg(request: Request) -> FactoryConfig:
    getter = getattr(request.app.state, "get_cfg", None)
    if callable(getter):
        return getter()
    from shells.web.api import FactoryConfig as _FC
    return _FC.load(getattr(request.app.state, "config_path", None))


def _ingest_dir_as_mod(cfg: FactoryConfig, src: Path, mod_id: str, tier: str) -> dict[str, Any]:
    m_name, m_ver = mod_id.split("@", 1) if "@" in mod_id else (mod_id, "local")
    rep = ingest_mod(
        source_dir=src,
        mod_name=m_name,
        version=m_ver,
        config=cfg,
        commit=True,
        official_base=(tier in {"vanilla", "dlc"}),
        workers=cfg.workers,
    )
    rep_d = rep.to_dict() if hasattr(rep, "to_dict") else dict(rep)
    return {"mod_id": mod_id, "status": "ingested", "files": rep_d.get("total_files", 0)}


@router.post("/api/factory/upload-chunk")
def api_factory_upload_chunk(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    """Receive a batch of base64-encoded files from browser folder/zip picker."""
    cfg = _cfg(request)
    sid = re.sub(r"[^A-Za-z0-9_-]+", "_", str(payload.get("session_id") or "")).strip("_")
    files = payload.get("files") or []
    if not sid or not isinstance(files, list):
        raise HTTPException(status_code=400, detail="session_id and files list required")
    stage_root = (cfg.inbox_dir / "_browser_upload" / sid).resolve()
    stage_root.mkdir(parents=True, exist_ok=True)
    written = 0
    for item in files:
        if not isinstance(item, dict):
            continue
        rel = str(item.get("rel_path") or "").replace("\\", "/").lstrip("/")
        if not rel or ".." in Path(rel).parts:
            continue
        dst = (stage_root / rel).resolve()
        if stage_root not in dst.parents:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(base64.b64decode(str(item.get("b64") or "")))
        written += 1
    return {"ok": True, "session_id": sid, "written": written}


@router.post("/api/factory/upload-commit")
def api_factory_upload_commit(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    """Finalize a browser upload session: ingest vanilla+DLCs or a single mod/art pack."""
    cfg = _cfg(request)
    sid = re.sub(r"[^A-Za-z0-9_-]+", "_", str(payload.get("session_id") or "")).strip("_")
    stage_root = (cfg.inbox_dir / "_browser_upload" / sid).resolve()
    if not sid or not stage_root.is_dir():
        raise HTTPException(status_code=404, detail="upload session not found")

    top_dirs = [p for p in stage_root.iterdir() if p.is_dir()]
    top_files = [p for p in stage_root.iterdir() if p.is_file()]
    scan_root = top_dirs[0] if (len(top_dirs) == 1 and not top_files) else stage_root

    results: list[dict[str, Any]] = []
    try:
        if payload.get("auto_detect_dlc"):
            if (scan_root / "data").is_dir():
                results.append(_ingest_dir_as_mod(cfg, scan_root, "vanilla@m2tw", "vanilla"))
            mods_dir = scan_root / "mods"
            if mods_dir.is_dir():
                for sub in sorted(mods_dir.iterdir()):
                    if sub.is_dir() and (sub / "data").is_dir():
                        mid = f"kingdoms_{sub.name}@official" if sub.name in {"americas", "british_isles", "crusades", "teutonic"} else f"{sub.name}@local"
                        results.append(_ingest_dir_as_mod(cfg, sub, mid, "dlc" if "@official" in mid else "mod"))
        else:
            mod_id = str(payload.get("mod_id") or "uploaded_mod@local").strip()
            tier = str(payload.get("source_tier") or "mod").strip()
            zips = [p for p in stage_root.rglob("*.zip")]
            target_src = zips[0] if (len(zips) == 1 and len(top_dirs) == 0) else scan_root
            if target_src.is_file() and zipfile.is_zipfile(target_src):
                unpack = stage_root / "_unzipped"
                with zipfile.ZipFile(target_src) as zf:
                    zf.extractall(unpack)
                u_dirs = [p for p in unpack.iterdir() if p.is_dir()]
                target_src = u_dirs[0] if (len(u_dirs) == 1 and not [p for p in unpack.iterdir() if p.is_file()]) else unpack
            results.append(_ingest_dir_as_mod(cfg, target_src, mod_id, tier))
    finally:
        shutil.rmtree(stage_root, ignore_errors=True)

    return {"ok": True, "ingested": results}


@router.get("/api/vault/preview-tga")
def api_vault_preview_tga(request: Request, rel_path: str, mod_id: str = Query("vanilla@m2tw")) -> Response:
    """Render a .tga asset from the vault (index JSON or factory.db) as PNG for browser UI preview."""
    from PIL import Image
    from m2tw_indexer import db as fdb
    from orchestrator.mod_exporter import _read_vault_bytes

    cfg = _cfg(request)
    norm = rel_path.replace("\\", "/").lstrip("/").lower()
    if not norm:
        raise HTTPException(status_code=400, detail="rel_path is required")

    if cfg.indexes_dir.is_dir():
        idx_candidates = [cfg.indexes_dir / f"{mod_id}.json"] if mod_id else []
        idx_candidates.extend(sorted(cfg.indexes_dir.glob("*.json")))
        seen_idx: set[Path] = set()
        for idx_p in idx_candidates:
            if idx_p in seen_idx or not idx_p.is_file():
                continue
            seen_idx.add(idx_p)
            try:
                idx_obj = load_mod_index(cfg.indexes_dir, idx_p.stem)
            except Exception:
                continue
            for rec in (idx_obj.get("files") or {}).values():
                rp = str(rec.get("rel_path") or "").replace("\\", "/").lower()
                if rp == norm or rp.endswith("/" + norm) or rp.endswith(norm):
                    sha = str(rec.get("sha256") or "")
                    for base_dir in (cfg.media_objects_dir, cfg.data_objects_dir):
                        obj_p = object_path(base_dir, sha)
                        if obj_p.is_file():
                            png_bytes = _render_tga_to_png(str(obj_p))
                            if png_bytes:
                                return Response(content=png_bytes, media_type="image/png")
                            im = Image.open(obj_p).convert("RGBA")
                            buf = io.BytesIO()
                            im.save(buf, format="PNG")
                            return Response(content=buf.getvalue(), media_type="image/png")

    db_p = fdb.db_path(cfg)
    if db_p.is_file():
        conn = fdb.connect(cfg, readonly=True)
        try:
            row = conn.execute(
                "SELECT f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256 = b.sha256 "
                "WHERE LOWER(f.rel_path) LIKE ? LIMIT 1",
                (f"%{norm}",),
            ).fetchone()
        finally:
            conn.close()
        if row:
            raw = _read_vault_bytes(cfg, row["sha256"], row["vault"])
            if raw is not None:
                im = Image.open(io.BytesIO(raw)).convert("RGBA")
                buf = io.BytesIO()
                im.save(buf, format="PNG")
                return Response(content=buf.getvalue(), media_type="image/png")

    raise HTTPException(status_code=404, detail=f"Asset not found in vault: {rel_path}")


@router.post("/api/factory/initialize")
def api_factory_initialize(request: Request, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    """Scan M2TW root for vanilla + DLC packs, ingest into vault, and auto-fetch M2EX."""
    from orchestrator.m2ex_release import fetch_m2ex_release, find_local_m2ex_exe

    body = payload or {}
    cfg = _cfg(request)
    raw_root = str(body.get("game_root") or cfg.game_root or "").strip()
    if not raw_root:
        raise HTTPException(status_code=400, detail="game_root is required")
    root_path = Path(raw_root)
    if not root_path.is_dir():
        raise HTTPException(status_code=400, detail=f"game_root directory not found: {raw_root}")

    ingested: list[dict[str, Any]] = []
    targets: list[tuple[str, str, Path]] = []
    if (root_path / "data").is_dir():
        targets.append(("vanilla@m2tw", "vanilla", root_path))
    mods_dir = root_path / "mods"
    if mods_dir.is_dir():
        for sub in sorted(mods_dir.iterdir()):
            if sub.is_dir() and (sub / "data").is_dir():
                mid = f"kingdoms_{sub.name}@official" if sub.name in {"americas", "british_isles", "crusades", "teutonic"} else f"{sub.name}@local"
                targets.append((mid, "dlc" if "@official" in mid else "mod", sub))

    existing_mods = {p.stem for p in cfg.indexes_dir.glob("*.json")} if cfg.indexes_dir.is_dir() else set()
    for mod_id, tier, src_dir in targets:
        if mod_id in existing_mods and not body.get("force"):
            ingested.append({"mod_id": mod_id, "status": "already_indexed"})
            continue
        try:
            ingested.append(_ingest_dir_as_mod(cfg, src_dir, mod_id, tier))
        except Exception as exc:
            ingested.append({"mod_id": mod_id, "status": "error", "error": str(exc)})

    m2ex_exe = find_local_m2ex_exe(root_path)
    m2ex_info: dict[str, Any] = {"present": m2ex_exe is not None, "exe": str(m2ex_exe) if m2ex_exe else ""}
    if m2ex_exe is None or body.get("download_m2ex"):
        try:
            rel = fetch_m2ex_release(root_path)
            m2ex_info = {"present": True, "downloaded": True, **rel}
        except Exception as exc:
            m2ex_info["error"] = str(exc)

    return {"ok": True, "game_root": str(root_path), "ingested": ingested, "m2ex": m2ex_info}
