"""FastAPI local & LAN backend serving M2EX-Mod-Factory GUI and JSON APIs (v0.5)."""

from __future__ import annotations

import io
import json
import logging
import os
import re
import subprocess
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel

from m2tw_core.backup import load_backup_manifest, pack_cloud_backup
from m2tw_core.cas import object_path
from m2tw_indexer.catalog import enrich_units_catalog_from_cas, list_base_factions_and_mounts
from m2tw_core.config import FactoryConfig
from orchestrator.convert import convert_mod_to_m2ex
from m2tw_core.doctor import run_doctor
from m2tw_indexer.fetch_url import FetchJobManager, get_fetch_job, list_fetch_jobs, start_fetch_and_ingest_job
from m2tw_core.fonts import list_fonts_status, setup_fonts
from m2tw_indexer.gc import gc_orphaned_objects, remove_mod_index
from m2tw_indexer.ingest import ingest_mod
from m2tw_indexer.parsers.edu import parse_edu_text
from orchestrator.project import build_project, init_project
from m2tw_indexer.reconstruct import load_mod_index, reconstruct_mod
from m2tw_atlas.material_upgrade import upgrade_normal_image
from m2tw_atlas.reskin import (
    generate_ug_reskin_bundle,
    list_unit_textures_from_cas,
)
from m2tw_studio.composer_service import (
    get_mesh3d_bundle,
    get_unit_mesh3d_bundle,
    list_anim_slots,
    list_composer_parts,
    list_composer_skeletons,
    load_skeleton_anim,
    preview_composed_3d,
    render_composer_envmap_png,
    render_texture_preview_png as _render_texture_preview_png,
    render_tga_to_png as _render_tga_to_png,
)
from m2tw_linter.validate import validate_mod_dir

STATIC_DIR = Path(__file__).resolve().parent / "static"
logger = logging.getLogger(__name__)


class InitProjectReq(BaseModel):
    name: str
    base_index: str
    profile: str = "dev"
    ui_lang: str = "zh-TW"
    title_mode: str = "native"


class BuildProjectReq(BaseModel):
    profile: str = "dev"


class IngestReq(BaseModel):
    source_path: str
    name: str
    ver: str
    commit: bool = False
    purge: bool = False
    patch_of: str | None = None
    notes: str = ""


class FetchUrlReq(BaseModel):
    url: str
    name: str
    ver: str = "1.0"
    auto_ingest: bool = True
    commit: bool = True
    purge: bool = False
    patch_of: str | None = None


class LaunchReq(BaseModel):
    mod_dir: str
    rebuild_sound_cache: bool = False


class ConfigUpdateReq(BaseModel):
    paths: dict[str, Any]
    defaults: dict[str, Any] | None = None


class AddLayerReq(BaseModel):
    layer_id: str
    description: str = ""
    profile: str = "dev"


class ReskinGenerateReq(BaseModel):
    texture_sha256: str
    project_name: str
    base_name: str
    tint_hex: str = "#1d3557"
    tint_strength: float = 0.30
    layer_id: str = "02_custom_units"


class PackBackupReq(BaseModel):
    dry_run: bool = False
    volume_mb: int = 2000
    include_m2ex: bool = False


class ConvertM2exReq(BaseModel):
    source: str
    mod_name: str
    output_dir: str | None = None
    ui_lang: str | None = None
    fix_text_encoding: bool = True


class ReconstructReq(BaseModel):
    mod_id: str
    mode: str = "raw"  # "raw" | "m2ex"
    target_name: str = ""
    ui_lang: str | None = None


def create_app(config_path: str | None = None) -> FastAPI:
    from .deps import set_active_config_path
    set_active_config_path(config_path)
    app = FastAPI(title="M2EX-Mod-Factory GUI API", version="0.6.0")
    app.state.config_path = config_path
    app.state.fetch_jobs = FetchJobManager()

    def _cfg() -> FactoryConfig:
        return FactoryConfig.load(config_path)

    def _load_catalog(cfg: FactoryConfig) -> dict[str, Any]:
        p = cfg.catalog_dir / "units_catalog.json"
        if not p.is_file():
            return {"units": {}}
        return json.loads(p.read_text(encoding="utf-8"))

    @app.get("/favicon.ico", include_in_schema=False)
    def favicon() -> Response:
        return Response(status_code=204)

    @app.get("/", response_class=HTMLResponse)
    def index_page() -> HTMLResponse:
        html_file = STATIC_DIR / "index.html"
        return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})

    @app.get("/manual", response_class=HTMLResponse)
    def manual_page() -> HTMLResponse:
        html_file = STATIC_DIR / "manual.html"
        return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})

    @app.get("/copyright", response_class=HTMLResponse)
    def copyright_page() -> HTMLResponse:
        html_file = STATIC_DIR / "copyright.html"
        return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})

    def resolve_app_mode() -> str:
        raw = (os.environ.get("M2EX_APP_MODE") or "").strip().lower()
        if raw in {"single_user", "single"}:
            return "single_user"
        if raw in {"multi_user", "multi", "team"}:
            return "multi_user"
        if raw in {"demo", "showcase"} or os.environ.get("M2EX_SHOWCASE_READONLY") == "1":
            return "demo"
        return "single_user"

    @app.get("/api/health")
    def api_health() -> dict[str, Any]:
        mode = resolve_app_mode()
        return {
            "ok": True,
            "status": "healthy",
            "app_mode": mode,
            "auth_required": mode == "multi_user",
            "showcase_readonly": mode == "demo",
        }

    _SHOWCASE_SAFE_POSTS = {
        "/api/composer/preview3d",
        "/api/texture/flood-recolor",
        "/api/texture/stamp-emblem",
        "/api/mod/debug-json",
        "/api/mod/seed-features",
        "/api/mod/validate-spec",
        "/api/mod/compile-spec-zip",
        "/api/voice/preview",
        "/api/buildings/validate",
        "/api/buildings/cities/check",
        "/api/emblem/uv-check",
        "/api/emblem/fit",
        "/api/campaign/workspace/derive-region",
        "/api/campaign/workspace/compile",
        "/api/campaign/workspace/export-block",
        "/api/campaign/workspace/diff-block",
        "/api/campaign/workspace/merge-block",
        "/api/campaign/workspace/export-recipe-zip",
        "/api/showcase/export-mod-zip",
        "/api/auth/login",
        "/api/auth/logout",
    }
    _AUTH_PUBLIC_POSTS = {
        "/api/auth/bootstrap",
        "/api/auth/login",
        "/api/auth/logout",
    }

    @app.middleware("http")
    async def showcase_readonly_guard(request: Request, call_next: Any) -> Any:
        mode = resolve_app_mode()
        if mode == "demo":
            if request.method not in {"GET", "HEAD", "OPTIONS"} and request.url.path not in _SHOWCASE_SAFE_POSTS:
                from fastapi.responses import JSONResponse

                return JSONResponse(
                    status_code=403,
                    content={
                        "detail": (
                            "Demo 模式僅供 Showcase 展示；要實際建置或測試請 git clone 到本機進行。"
                            " (Showcase Demo is read-only; please git clone locally to test.)"
                        ),
                        "app_mode": "demo",
                        "showcase_readonly": True,
                    },
                )
        elif mode == "multi_user":
            if request.method not in {"GET", "HEAD", "OPTIONS"} and request.url.path not in _AUTH_PUBLIC_POSTS:
                from fastapi.responses import JSONResponse
                from .auth import get_current_user

                user = get_current_user(request)
                if not user:
                    return JSONResponse(
                        status_code=401,
                        content={"detail": "Multi-user mode requires login.", "app_mode": "multi_user"},
                    )
                if str(user.get("role") or "").lower() == "viewer":
                    return JSONResponse(
                        status_code=403,
                        content={"detail": "Viewer role is read-only in multi-user mode.", "app_mode": "multi_user"},
                    )
        return await call_next(request)

    @app.get("/static/{asset_name}")
    def static_asset(asset_name: str) -> Response:
        safe_name = Path(asset_name).name
        target = STATIC_DIR / safe_name
        ext = target.suffix.lower()
        if not target.is_file() or ext not in {".html", ".js", ".css"}:
            raise HTTPException(status_code=404, detail="Static asset not found")
        media_map = {
            ".html": "text/html; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
            ".css": "text/css; charset=utf-8",
        }
        return Response(
            content=target.read_bytes(),
            media_type=media_map[ext],
            headers={"Cache-Control": "no-store"},
        )

    @app.get("/composer", response_class=HTMLResponse)
    def composer_index(response: Response = None) -> str:  # type: ignore[assignment]
        if response is not None:
            response.headers["Cache-Control"] = "no-store"
        html_path = Path(__file__).resolve().parent / "static" / "composer.html"
        return html_path.read_text(encoding="utf-8")

    @app.get("/ui-art", response_class=HTMLResponse)
    @app.get("/api/ui-art/ui", response_class=HTMLResponse)
    def ui_art_page() -> HTMLResponse:
        html_file = STATIC_DIR / "ui_art.html"
        return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})

    @app.get("/texture-painter", response_class=HTMLResponse)
    def texture_painter_page() -> HTMLResponse:
        html_file = STATIC_DIR / "texture_painter.html"
        return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})

    @app.get("/asset-domains", response_class=HTMLResponse)
    def asset_domains_page() -> HTMLResponse:
        html_file = STATIC_DIR / "asset_domains.html"
        return HTMLResponse(html_file.read_text(encoding="utf-8"), headers={"Cache-Control": "no-store"})

    @app.get("/tree-blueprint", response_class=HTMLResponse)
    def tree_blueprint_page() -> HTMLResponse:
        p = Path(__file__).parent / "static" / "tree_blueprint.html"
        if not p.is_file():
            raise HTTPException(status_code=404, detail="tree_blueprint.html not found")
        return HTMLResponse(p.read_text(encoding="utf-8"))

    from .mod_compiler_api import api_mod_compile_spec_zip, router as mod_compiler_router
    from .ui_art_api import router as ui_art_router
    from .composer_api import router as composer_router
    from .catalog_vault_api import FETCH_JOBS, router as catalog_vault_router
    from .legacy_projects_api import router as legacy_projects_router
    from .buildings_api import router as buildings_router
    from .campaign_api import router as campaign_router
    from .cook_api import router as cook_router
    from .emblem_api import router as emblem_router
    from .voice_api import router as voice_router
    from .project_db_api import router as project_db_router
    from .acceptance_api import router as acceptance_router
    from .system_api import router as system_router
    from .vault_upload_api import router as vault_upload_router
    from .auth import auth_router, cas_router

    app.state.fetch_jobs = FETCH_JOBS
    app.state.get_cfg = _cfg
    app.state.compile_spec_zip = api_mod_compile_spec_zip

    for r in (
        mod_compiler_router,
        ui_art_router,
        composer_router,
        catalog_vault_router,
        legacy_projects_router,
        buildings_router,
        campaign_router,
        cook_router,
        emblem_router,
        voice_router,
        project_db_router,
        acceptance_router,
        system_router,
        vault_upload_router,
        auth_router,
        cas_router,
    ):
        app.include_router(r)

    return app
