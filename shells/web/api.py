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
    app = FastAPI(title="M2EX-Mod-Factory GUI API", version="0.6.0")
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

    @app.get("/api/doctor")
    def api_doctor(fix: bool = Query(False)) -> dict[str, Any]:
        return run_doctor(_cfg(), fix=fix).to_dict()

    @app.get("/api/status")
    def api_status() -> dict[str, Any]:
        cfg = _cfg()
        indexes = []
        if cfg.indexes_dir.is_dir():
            for p in sorted(cfg.indexes_dir.glob("*.json")):
                try:
                    raw = json.loads(p.read_text(encoding="utf-8"))
                    indexes.append({
                        "mod_id": raw.get("mod_id", p.stem),
                        "mod_name": raw.get("mod_name", p.stem),
                        "version": raw.get("version", ""),
                        "tier": raw.get("tier", "mod"),
                        "index_only": raw.get("index_only", False),
                        "parent_mod_id": raw.get("parent_mod_id"),
                        "stats": raw.get("stats", {}),
                    })
                except Exception:
                    continue

        cat = _load_catalog(cfg)
        units = cat.get("units", {})
        grade_counts = {"A": 0, "B": 0, "C": 0}
        mesh_counts = {"S": 0, "A": 0, "B": 0, "C": 0}
        skin_counts = {"A": 0, "B": 0, "C": 0}
        reskin_candidates = 0
        sources: set[str] = set()
        for u in units.values():
            g = u.get("quality_grade", "C")
            grade_counts[g] = grade_counts.get(g, 0) + 1
            mg = u.get("mesh_grade", "C")
            mesh_counts[mg] = mesh_counts.get(mg, 0) + 1
            sg = u.get("skin_grade", g)
            skin_counts[sg] = skin_counts.get(sg, 0) + 1
            if u.get("reskin_candidate"):
                reskin_candidates += 1
            sources.add(u.get("source_mod", ""))

        projects = []
        if cfg.projects_dir.is_dir():
            for pdir in sorted(cfg.projects_dir.iterdir()):
                if pdir.is_dir() and (pdir / "project.json").is_file():
                    meta = json.loads((pdir / "project.json").read_text(encoding="utf-8"))
                    profs = [x.stem for x in (pdir / "profiles").glob("*.json")] if (pdir / "profiles").is_dir() else []
                    projects.append({
                        "name": pdir.name,
                        "path": str(pdir),
                        "default_base": meta.get("default_base", ""),
                        "created_at": meta.get("created_at", ""),
                        "profiles": profs,
                        "i18n": meta.get("i18n", {"ui_lang": "zh-TW", "title_mode": "native"}),
                    })

        return {
            "version": "0.6.0",
            "config": cfg.to_dict(),
            "indexes": indexes,
            "catalog_stats": {
                "total_units": len(units),
                "grades": grade_counts,
                "mesh_grades": mesh_counts,
                "skin_grades": skin_counts,
                "reskin_candidates": reskin_candidates,
                "sources": sorted(s for s in sources if s),
            },
            "fonts": list_fonts_status(cfg),
            "projects": projects,
        }

    @app.put("/api/config")
    def api_update_config(req: ConfigUpdateReq) -> dict[str, Any]:
        cfg = _cfg()
        data = cfg.to_dict()
        data.pop("config_source", None)
        for k, v in req.paths.items():
            if k != "factory_root" and k in data["paths"]:
                data["paths"][k] = v
        if req.defaults:
            for k, v in req.defaults.items():
                if k in data["defaults"]:
                    data["defaults"][k] = int(v)
        data["paths"].pop("factory_root", None)
        out_path = cfg.factory_root / "factory.config.local.json"
        out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return {"ok": True, "saved": str(out_path)}

    @app.post("/api/fonts/setup")
    def api_setup_fonts(force: bool = Query(False)) -> dict[str, Any]:
        return setup_fonts(_cfg(), force=force)

    @app.get("/api/base/{mod_id}/meta")
    def api_base_meta(mod_id: str) -> dict[str, Any]:
        cfg = _cfg()
        try:
            return list_base_factions_and_mounts(mod_id, cfg)
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc))

    @app.get("/api/catalog/units")
    def api_catalog_units(
        q: str = Query(""),
        grade: str = Query(""),
        mesh_grade: str = Query(""),
        skin_grade: str = Query(""),
        reskin_only: bool = Query(False),
        source: str = Query(""),
        category: str = Query(""),
        sort: str = Query("mesh_tris"),
        offset: int = Query(0, ge=0),
        limit: int = Query(60, ge=1, le=200),
    ) -> dict[str, Any]:
        cfg = _cfg()
        cat = _load_catalog(cfg)
        units = cat.get("units", {})
        ql = q.strip().lower()
        results = []
        for uid, u in units.items():
            if grade and u.get("quality_grade") != grade:
                continue
            if mesh_grade and u.get("mesh_grade") != mesh_grade:
                continue
            if skin_grade and u.get("skin_grade") != skin_grade:
                continue
            if reskin_only and not u.get("reskin_candidate"):
                continue
            if source and u.get("source_mod") != source:
                continue
            if category and u.get("category", "").lower() != category.lower():
                continue
            if ql:
                hay = f"{uid} {u.get('original_type','')} {u.get('orig_name','')} {u.get('dictionary','')} {' '.join(u.get('ownership',[]))}".lower()
                if ql not in hay:
                    continue
            results.append({"id": uid, **u})

        if sort == "mesh_tris":
            results.sort(
                key=lambda x: (
                    {"S": 0, "A": 1, "B": 2, "C": 3}.get(x.get("mesh_grade", "C"), 4),
                    -(x.get("checks", {}).get("soldier_triangles", 0)),
                    x.get("original_type", ""),
                )
            )
        else:
            results.sort(
                key=lambda x: (
                    {"A": 0, "B": 1, "C": 2}.get(x.get("quality_grade", "C"), 3),
                    x.get("original_type", ""),
                )
            )

        total = len(results)
        return {"total": total, "offset": offset, "limit": limit, "items": results[offset : offset + limit]}

    @app.post("/api/catalog/enrich")
    def api_catalog_enrich() -> dict[str, Any]:
        return enrich_units_catalog_from_cas(_cfg())

    @app.get("/api/card/{sha256}.png")
    def api_unit_card_png(sha256: str) -> Response:
        cfg = _cfg()
        if len(sha256) != 64:
            raise HTTPException(status_code=400, detail="Invalid sha256")
        p = object_path(cfg.media_objects_dir, sha256)
        if not p.is_file():
            raise HTTPException(status_code=404, detail="Card object not found")
        png_bytes = _render_tga_to_png(str(p))
        if not png_bytes:
            raise HTTPException(status_code=422, detail="Could not decode TGA card")
        return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})

    # --- v0.5/v0.6 Reskin, Texture & Live 3D Mesh Studio APIs ---
    @app.get("/api/unit/{unit_id}/textures")
    def api_unit_textures(unit_id: str) -> dict[str, Any]:
        cfg = _cfg()
        try:
            return list_unit_textures_from_cas(unit_id, cfg)
        except (FileNotFoundError, KeyError) as exc:
            raise HTTPException(status_code=404, detail=str(exc))

    @app.get("/api/unit/{unit_id}/mesh3d")
    def api_unit_mesh3d(unit_id: str, model_key: str = Query("")) -> dict[str, Any]:
        try:
            return get_unit_mesh3d_bundle(_cfg(), unit_id, model_key=model_key)
        except (KeyError, FileNotFoundError) as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @app.post("/api/reconstruct")
    def api_reconstruct(req: ReconstructReq) -> dict[str, Any]:
        cfg = _cfg()
        if req.mode not in {"raw", "m2ex"}:
            raise HTTPException(status_code=400, detail="mode must be 'raw' or 'm2ex'")
        base_slug = req.target_name.strip() or f"{req.mod_id.split('@')[0]}_{req.mode}"
        out_dir = (cfg.game_root / "mods" / base_slug) if cfg.game_root else (cfg.projects_dir / "_reconstructed" / base_slug)
        try:
            rep = reconstruct_mod(
                req.mod_id,
                out_dir,
                cfg,
                workers=cfg.workers,
                mode=req.mode,
                ui_lang=req.ui_lang or None,
            )
            return rep.to_dict()
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.post("/api/convert-m2ex")
    def api_convert_m2ex(req: ConvertM2exReq) -> dict[str, Any]:
        cfg = _cfg()
        try:
            rep = convert_mod_to_m2ex(
                source=req.source,
                mod_name=req.mod_name,
                config=cfg,
                output_dir=req.output_dir or None,
                ui_lang=req.ui_lang or None,
                fix_text_encoding=req.fix_text_encoding,
            )
            return rep.to_dict()
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.get("/api/texture/{sha256}.png")
    def api_texture_preview_png(
        sha256: str,
        tier: str = Query("orig"),
        tint: str = Query(""),
        strength: int = Query(30, ge=0, le=85),
        max_px: int = Query(512, ge=128, le=2048),
        keep_alpha: bool = Query(False),
        upgrade_normal: bool = Query(False),
    ) -> Response:
        cfg = _cfg()
        if len(sha256) != 64:
            raise HTTPException(status_code=400, detail="Invalid sha256")
        p = object_path(cfg.media_objects_dir, sha256)
        if not p.is_file():
            gz = p.with_suffix(".gz")
            if gz.is_file():
                p = gz
            else:
                raise HTTPException(status_code=404, detail="Texture object not found")
        png_bytes = _render_texture_preview_png(str(p), tier, tint, strength, max_px=max_px, keep_alpha=keep_alpha)
        if not png_bytes:
            raise HTTPException(status_code=422, detail="Could not decode texture")
        if upgrade_normal:
            from PIL import Image

            with Image.open(io.BytesIO(png_bytes)) as im:
                upgraded = upgrade_normal_image(im)
            out = io.BytesIO()
            (upgraded.convert("RGBA") if keep_alpha else upgraded.convert("RGB")).save(out, format="PNG")
            png_bytes = out.getvalue()
        return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=3600"})

    @app.post("/api/reskin/generate-ug")
    def api_reskin_generate_ug(req: ReskinGenerateReq) -> dict[str, Any]:
        cfg = _cfg()
        p = object_path(cfg.media_objects_dir, req.texture_sha256)
        if not p.is_file():
            raise HTTPException(status_code=404, detail="Texture object not found in CAS")
        pdir = cfg.projects_dir / req.project_name
        if not pdir.is_dir():
            raise HTTPException(status_code=404, detail="Project not found")
        out_dir = pdir / "layers" / req.layer_id / "data" / "unit_models" / "custom_reskins" / req.base_name
        return generate_ug_reskin_bundle(
            p.read_bytes(),
            out_dir,
            req.base_name,
            tint_hex=req.tint_hex,
            tint_strength=req.tint_strength,
        )

    # --- Project, Base Units Override, & Profile/Layers APIs ---
    @app.post("/api/projects/init")
    def api_init_project(req: InitProjectReq) -> dict[str, Any]:
        cfg = _cfg()
        safe_name = "".join(c for c in req.name.strip() if c.isalnum() or c in "-_ ")
        if not safe_name:
            raise HTTPException(status_code=400, detail="Invalid project name")
        pdir = cfg.projects_dir / safe_name
        res = init_project(pdir, req.base_index, cfg, profile_name=req.profile, git_init=True)
        pj = pdir / "project.json"
        pmeta = json.loads(pj.read_text(encoding="utf-8"))
        pmeta["i18n"] = {"ui_lang": req.ui_lang, "title_mode": req.title_mode}
        pj.write_text(json.dumps(pmeta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        prof_path = pdir / "profiles" / f"{req.profile}.json"
        prof = json.loads(prof_path.read_text(encoding="utf-8"))
        prof["i18n"] = {"ui_lang": req.ui_lang, "title_mode": req.title_mode, "detail_prefix_localized_name": True}
        prof["layers"].append({
            "id": "02_custom_units",
            "path": "layers/02_custom_units",
            "enabled": True,
            "description": "Custom and modified units configured in Unit Studio",
        })
        (pdir / "layers" / "02_custom_units").mkdir(parents=True, exist_ok=True)
        prof_path.write_text(json.dumps(prof, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return res

    @app.get("/api/projects/{project_name}/profile/{profile_name}")
    def api_get_profile(project_name: str, profile_name: str) -> dict[str, Any]:
        cfg = _cfg()
        prof_path = cfg.projects_dir / project_name / "profiles" / f"{profile_name}.json"
        if not prof_path.is_file():
            raise HTTPException(status_code=404, detail="Profile not found")
        return json.loads(prof_path.read_text(encoding="utf-8"))

    @app.put("/api/projects/{project_name}/profile/{profile_name}")
    def api_save_profile(project_name: str, profile_name: str, profile_data: dict[str, Any]) -> dict[str, Any]:
        cfg = _cfg()
        pdir = cfg.projects_dir / project_name
        prof_path = pdir / "profiles" / f"{profile_name}.json"
        if not prof_path.is_file():
            raise HTTPException(status_code=404, detail="Profile not found")
        prof_path.write_text(json.dumps(profile_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        # Sync i18n to project.json as well
        pj = pdir / "project.json"
        if pj.is_file() and "i18n" in profile_data:
            pm = json.loads(pj.read_text(encoding="utf-8"))
            pm["i18n"] = profile_data["i18n"]
            pj.write_text(json.dumps(pm, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return {"ok": True, "path": str(prof_path)}

    @app.post("/api/projects/{project_name}/layers")
    def api_add_layer(project_name: str, req: AddLayerReq) -> dict[str, Any]:
        cfg = _cfg()
        safe_id = "".join(c for c in req.layer_id.strip() if c.isalnum() or c in "-_")
        if not safe_id:
            raise HTTPException(status_code=400, detail="Invalid layer_id")
        pdir = cfg.projects_dir / project_name
        prof_path = pdir / "profiles" / f"{req.profile}.json"
        if not prof_path.is_file():
            raise HTTPException(status_code=404, detail="Profile not found")
        prof = json.loads(prof_path.read_text(encoding="utf-8"))
        if any(l["id"] == safe_id for l in prof.get("layers", [])):
            raise HTTPException(status_code=409, detail=f"Layer '{safe_id}' already exists")
        (pdir / "layers" / safe_id).mkdir(parents=True, exist_ok=True)
        prof.setdefault("layers", []).append({
            "id": safe_id,
            "path": f"layers/{safe_id}",
            "enabled": True,
            "description": req.description or "Custom layer",
        })
        prof_path.write_text(json.dumps(prof, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return prof

    @app.get("/api/projects/{project_name}/base-units")
    def api_project_base_units(
        project_name: str,
        q: str = Query(""),
        faction: str = Query(""),
        offset: int = Query(0, ge=0),
        limit: int = Query(60, ge=1, le=200),
    ) -> dict[str, Any]:
        cfg = _cfg()
        pdir = cfg.projects_dir / project_name
        pj = pdir / "project.json"
        if not pj.is_file():
            raise HTTPException(status_code=404, detail="Project not found")
        base_id = json.loads(pj.read_text(encoding="utf-8")).get("default_base", "")
        cat = _load_catalog(cfg).get("units", {})
        ql = q.strip().lower()
        fl = faction.strip().lower()

        items = []
        for uid, u in cat.items():
            if u.get("source_mod") != base_id:
                continue
            if fl and fl not in [o.lower() for o in u.get("ownership", [])]:
                continue
            if ql:
                hay = f"{u.get('original_type','')} {u.get('orig_name','')} {u.get('dictionary','')} {' '.join(u.get('ownership',[]))}".lower()
                if ql not in hay:
                    continue
            items.append({"id": uid, **u})
        items.sort(key=lambda x: x.get("original_type", ""))
        return {"base_index": base_id, "total": len(items), "offset": offset, "limit": limit, "items": items[offset : offset + limit]}

    @app.get("/api/projects/{project_name}/units-spec")
    def api_get_units_spec(project_name: str) -> dict[str, Any]:
        cfg = _cfg()
        spec_path = cfg.projects_dir / project_name / "layers" / "02_custom_units" / "units_spec.json"
        if not spec_path.is_file():
            return {"schema": "m2ex-unit-layer/v1", "base_overrides": [], "added_units": []}
        return json.loads(spec_path.read_text(encoding="utf-8"))

    @app.put("/api/projects/{project_name}/units-spec")
    def api_save_units_spec(project_name: str, spec: dict[str, Any]) -> dict[str, Any]:
        cfg = _cfg()
        spec_path = cfg.projects_dir / project_name / "layers" / "02_custom_units" / "units_spec.json"
        spec_path.parent.mkdir(parents=True, exist_ok=True)
        spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return {
            "ok": True,
            "path": str(spec_path),
            "added_count": len(spec.get("added_units", [])),
            "override_count": len(spec.get("base_overrides", [])),
        }

    @app.get("/api/composer/recipes")
    def api_list_composer_recipes(
        project_id: str = Query(""),
        q: str = Query(""),
        status: str = Query(""),
    ) -> dict[str, Any]:
        from m2tw_core.runtime_db import RuntimeDB

        cfg = _cfg()
        rdb = RuntimeDB(config=cfg)
        items = rdb.list_paperdoll_recipes(project_id=project_id or None, q=q or None, status=status or None)
        return {"ok": True, "count": len(items), "recipes": items}

    @app.post("/api/composer/recipes")
    def api_save_composer_recipe(payload: dict[str, Any]) -> dict[str, Any]:
        from m2tw_core.runtime_db import RuntimeDB

        cfg = _cfg()
        recipe = payload.get("recipe")
        if not isinstance(recipe, dict):
            raise HTTPException(status_code=400, detail="recipe object is required")
        rdb = RuntimeDB(config=cfg)
        saved = rdb.save_paperdoll_recipe(
            recipe,
            recipe_code=str(payload.get("recipe_code") or ""),
            project_id=str(payload.get("project_id") or ""),
            label=str(payload.get("label") or ""),
        )
        return {"ok": True, **saved}

    @app.get("/api/composer/recipes/{recipe_code}")
    def api_get_composer_recipe(recipe_code: str) -> dict[str, Any]:
        from m2tw_core.runtime_db import RuntimeDB

        cfg = _cfg()
        rdb = RuntimeDB(config=cfg)
        item = rdb.get_paperdoll_recipe(recipe_code)
        if not item:
            raise HTTPException(status_code=404, detail=f"Recipe '{recipe_code}' not found")
        return {"ok": True, **item}

    @app.delete("/api/composer/recipes/{recipe_code}")
    def api_delete_composer_recipe(recipe_code: str) -> dict[str, Any]:
        from m2tw_core.runtime_db import RuntimeDB

        cfg = _cfg()
        rdb = RuntimeDB(config=cfg)
        deleted = rdb.delete_paperdoll_recipe(recipe_code)
        if not deleted:
            raise HTTPException(status_code=404, detail=f"Recipe '{recipe_code}' not found")
        return {"ok": True, "recipe_code": recipe_code}

    @app.post("/api/projects/{project_name}/bind-recipe")
    def api_bind_recipe_to_project(project_name: str, payload: dict[str, Any]) -> dict[str, Any]:
        from m2tw_core.runtime_db import RuntimeDB

        cfg = _cfg()
        recipe_code = str(payload.get("recipe_code") or "").strip()
        recipe_obj = payload.get("recipe")
        if recipe_code and not isinstance(recipe_obj, dict):
            rdb = RuntimeDB(config=cfg)
            found = rdb.get_paperdoll_recipe(recipe_code)
            if found:
                recipe_obj = found["recipe"]
                recipe_sha = found["recipe_sha256"]
            else:
                # Allow defining a stub recipe_code first and sculpting it in 3D later
                stub = {"schema": "m2ex-unit-recipe/v2", "unit_id": str(payload.get("unit_id") or recipe_code), "stub": True}
                saved_stub = rdb.save_paperdoll_recipe(
                    stub,
                    recipe_code=recipe_code,
                    project_id=project_name,
                    label=str(payload.get("display_name") or recipe_code),
                )
                recipe_obj = saved_stub["recipe"]
                recipe_sha = saved_stub["recipe_sha256"]
        elif isinstance(recipe_obj, dict):
            import hashlib as _hl
            canonical = json.dumps(recipe_obj, ensure_ascii=False, sort_keys=True)
            recipe_sha = _hl.sha256(canonical.encode("utf-8")).hexdigest()
        else:
            raise HTTPException(status_code=400, detail="recipe_code or recipe is required")

        factions_raw = payload.get("factions") or []
        if isinstance(factions_raw, str):
            factions_list = [x.strip() for x in factions_raw.split(",") if x.strip()]
        else:
            factions_list = [str(x).strip() for x in factions_raw if str(x).strip()]

        display_name = str(payload.get("display_name") or "").strip()
        descr_short = str(payload.get("descr_short") or "").strip()
        descr = str(payload.get("descr") or "").strip()
        lang = str(payload.get("lang") or "zh-TW").strip() or "zh-TW"
        source_asset_id = str(payload.get("source_asset_id") or recipe_obj.get("unit_id") or "").strip()
        unit_id = str(payload.get("unit_id") or recipe_code or f"custom_{recipe_sha[:8]}").strip()
        skin_sha = str(recipe_obj.get("skin_texture_sha") or "").strip().lower()
        texture_mode = str(payload.get("texture_mode") or "shared").strip().lower()
        if texture_mode not in {"shared", "per_faction"}:
            texture_mode = "shared"
        raw_ftex = payload.get("faction_textures")
        ftex_map: dict[str, str] = {}
        if isinstance(raw_ftex, dict):
            for fk, fv in raw_ftex.items():
                if str(fk).strip() and str(fv).strip():
                    ftex_map[str(fk).strip().lower()] = str(fv).strip().lower()

        spec_path = cfg.projects_dir / project_name / "layers" / "02_custom_units" / "units_spec.json"
        if spec_path.is_file():
            spec = json.loads(spec_path.read_text(encoding="utf-8"))
        else:
            spec = {"schema": "m2ex-unit-layer/v1", "base_overrides": [], "added_units": []}
        added = list(spec.get("added_units") or [])

        entry = {
            "id": unit_id,
            "recipe_code": recipe_code,
            "recipe_sha256": recipe_sha,
            "source_asset_id": source_asset_id,
            "naming_mode": "shared",
            "texture_mode": texture_mode,
            "factions": [
                {
                    "faction_id": fid,
                    "texture_sha256": (ftex_map.get(fid.lower()) or skin_sha) if texture_mode == "per_faction" else skin_sha,
                }
                for fid in factions_list
            ],
            "shared": {
                "edu_type": unit_id.replace("_", " "),
                "native_name": display_name or unit_id,
                "i18n": {
                    lang: {
                        "name": display_name or unit_id,
                        "desc_short": descr_short,
                        "desc": descr,
                    }
                },
            },
            "recipe": recipe_obj,
        }
        replaced_idx = next((i for i, x in enumerate(added) if x.get("id") == unit_id), None)
        if replaced_idx is not None:
            added[replaced_idx] = entry
        else:
            added.append(entry)
        spec["added_units"] = added
        spec_path.parent.mkdir(parents=True, exist_ok=True)
        spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return {
            "ok": True,
            "unit_id": unit_id,
            "recipe_code": recipe_code,
            "factions": factions_list,
            "added_count": len(added),
        }

    @app.post("/api/projects/{project_name}/build")
    def api_build_project(project_name: str, req: BuildProjectReq) -> dict[str, Any]:
        cfg = _cfg()
        pdir = cfg.projects_dir / project_name
        if not pdir.is_dir():
            raise HTTPException(status_code=404, detail="Project not found")
        brep = build_project(pdir, req.profile, cfg)
        vrep = validate_mod_dir(brep.output_dir, cfg)
        return {"build": brep.to_dict(), "validate": vrep.to_dict()}

    @app.post("/api/launch")
    def api_launch_m2ex(req: LaunchReq) -> dict[str, Any]:
        cfg = _cfg()
        if not cfg.m2ex_exe or not cfg.m2ex_exe.is_file():
            raise HTTPException(status_code=400, detail="M2EX.exe path is not configured or missing.")
        mod_path = Path(req.mod_dir).resolve()
        cfg_file = mod_path / "configuration.cfg"
        if not cfg_file.is_file():
            raise HTTPException(status_code=400, detail=f"configuration.cfg not found in {mod_path}")
        rel_cfg = (
            f"@{cfg_file.relative_to(cfg.game_root)}"
            if cfg.game_root and str(cfg_file).lower().startswith(str(cfg.game_root).lower())
            else f"@{cfg_file}"
        )
        cmd = [str(cfg.m2ex_exe), rel_cfg]
        if req.rebuild_sound_cache:
            cmd.append("--debug.snd_save_events=1")
        subprocess.Popen(cmd, cwd=str(cfg.game_root or cfg.m2ex_exe.parent))
        return {"ok": True, "command": cmd}

    # --- Inbox & Remote URL Fetch ---
    @app.get("/api/inbox")
    def api_list_inbox() -> dict[str, Any]:
        cfg = _cfg()
        cfg.inbox_dir.mkdir(parents=True, exist_ok=True)
        items = []
        for entry in sorted(cfg.inbox_dir.iterdir()):
            if entry.name.endswith(".part"):
                continue
            items.append({
                "name": entry.name,
                "path": str(entry),
                "is_dir": entry.is_dir(),
                "size_mb": round(entry.stat().st_size / (1024 * 1024), 1) if entry.is_file() else None,
            })
        return {"inbox_dir": str(cfg.inbox_dir), "items": items, "jobs": list_fetch_jobs(app.state.fetch_jobs)}

    @app.post("/api/inbox/ingest")
    def api_inbox_ingest(req: IngestReq) -> dict[str, Any]:
        cfg = _cfg()
        try:
            rep = ingest_mod(
                source_dir=req.source_path,
                mod_name=req.name,
                version=req.ver,
                config=cfg,
                commit=req.commit,
                purge=req.purge,
                patch_of=req.patch_of or None,
                notes=req.notes,
                workers=cfg.workers,
            )
            if req.commit:
                enrich_units_catalog_from_cas(cfg)
            return rep.to_dict()
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.post("/api/inbox/fetch-url")
    def api_inbox_fetch_url(req: FetchUrlReq) -> dict[str, Any]:
        cfg = _cfg()
        job = start_fetch_and_ingest_job(
            url=req.url,
            mod_name=req.name,
            version=req.ver,
            config=cfg,
            auto_ingest=req.auto_ingest,
            commit=req.commit,
            purge=req.purge,
            patch_of=req.patch_of,
            manager=app.state.fetch_jobs,
        )
        return job.to_dict()

    @app.get("/api/inbox/jobs")
    def api_inbox_jobs() -> dict[str, Any]:
        return {"jobs": list_fetch_jobs(app.state.fetch_jobs)}

    @app.get("/api/inbox/jobs/{job_id}")
    def api_inbox_job_detail(job_id: str) -> dict[str, Any]:
        j = get_fetch_job(job_id, manager=app.state.fetch_jobs)
        if not j:
            raise HTTPException(status_code=404, detail="Job not found")
        return j

    # --- v0.5/v0.6 Cloud Backup & CAS Garbage Collection APIs ---
    @app.get("/api/vault/gc")
    def api_vault_gc_preview() -> dict[str, Any]:
        return gc_orphaned_objects(_cfg(), dry_run=True).to_dict()

    @app.post("/api/vault/gc")
    def api_vault_gc_run() -> dict[str, Any]:
        return gc_orphaned_objects(_cfg(), dry_run=False).to_dict()

    @app.delete("/api/indexes/{mod_id}")
    def api_delete_index(
        mod_id: str,
        dry_run: bool = Query(False),
        force: bool = Query(False),
        gc: bool = Query(True),
    ) -> dict[str, Any]:
        try:
            return remove_mod_index(mod_id, _cfg(), dry_run=dry_run, force=force, run_gc=gc).to_dict()
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=409, detail=str(exc))

    @app.get("/api/backup/status")
    def api_backup_status() -> dict[str, Any]:
        cfg = _cfg()
        dry = pack_cloud_backup(cfg, dry_run=True)
        manifest = load_backup_manifest(cfg)
        return {"dry_run": dry.to_dict(), "batches": manifest.get("batches", [])}

    @app.post("/api/backup/pack")
    def api_backup_pack(req: PackBackupReq) -> dict[str, Any]:
        cfg = _cfg()
        try:
            rep = pack_cloud_backup(
                cfg,
                dry_run=req.dry_run,
                volume_mb=req.volume_mb,
                include_m2ex=req.include_m2ex,
            )
            return rep.to_dict()
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.get("/composer", response_class=HTMLResponse)
    def composer_index(response: Response = None) -> str:  # type: ignore[assignment]
        if response is not None:
            response.headers["Cache-Control"] = "no-store"
        html_path = Path(__file__).resolve().parent / "static" / "composer.html"
        return html_path.read_text(encoding="utf-8")

    @app.get("/api/composer/parts")
    def api_composer_parts(
        category: str = Query("body"),
        q: str = Query(""),
        mod_id: str = Query(""),
        culture: str = Query(""),
        rig_family: str = Query(""),
        weapon_type: str = Query(""),
        slot_category: str = Query(""),
        skeleton: str = Query(""),
        track: str = Query(""),
        limit: int = Query(24, ge=1, le=200),
        offset: int = Query(0, ge=0),
    ) -> dict[str, Any]:
        from m2tw_studio.composer_service import list_composer_parts

        return list_composer_parts(
            _cfg(),
            category=category,
            q=q,
            mod_id=mod_id,
            culture=culture,
            rig_family=rig_family,
            weapon_type=weapon_type,
            slot_category=slot_category,
            skeleton=skeleton,
            track=track,
            limit=limit,
            offset=offset,
        )

    @app.get("/api/composer/mesh-tags")
    def api_list_mesh_tags(request: Request) -> dict[str, Any]:
        """List user-defined culture/armour/custom tags for `.mesh` filtering."""
        from .auth import get_runtime_db

        tags_map = get_runtime_db(request).list_mesh_tags()
        cultures = sorted({v["culture"] for v in tags_map.values() if v.get("culture")})
        armours = sorted({v["armour_tier"] for v in tags_map.values() if v.get("armour_tier")})
        custom = sorted({t for v in tags_map.values() for t in (v.get("tags") or [])})
        return {
            "tags": tags_map,
            "facets": {"cultures": cultures, "armour_tiers": armours, "tags": custom},
        }

    @app.post("/api/composer/mesh-tags")
    def api_upsert_mesh_tag(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
        """Persist user-defined culture/armour/custom tags for a `.mesh` in `runtime.db`."""
        from .auth import get_runtime_db

        sha = str(payload.get("mesh_sha256") or "").strip()
        if not sha:
            raise HTTPException(status_code=400, detail="mesh_sha256 is required")
        raw_tags = payload.get("tags") or []
        if isinstance(raw_tags, str):
            raw_tags = [s.strip() for s in raw_tags.split(",") if s.strip()]
        entry = get_runtime_db(request).upsert_mesh_tag(
            sha,
            culture=str(payload.get("culture") or ""),
            armour_tier=str(payload.get("armour_tier") or ""),
            tags=list(raw_tags),
            note=str(payload.get("note") or ""),
        )
        return {"ok": True, "entry": entry}

    @app.get("/api/composer/envmap.png")
    def api_composer_envmap() -> Response:
        try:
            png_bytes = render_composer_envmap_png(_cfg())
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})

    @app.get("/api/composer/mesh3d/{sha256}")
    def api_composer_mesh3d(sha256: str) -> dict[str, Any]:
        if len(sha256) != 64:
            raise HTTPException(status_code=400, detail="Invalid sha256")
        try:
            return get_mesh3d_bundle(_cfg(), sha256)
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

    @app.post("/api/composer/preview3d")
    def api_composer_preview3d(payload: dict[str, Any]) -> dict[str, Any]:
        try:
            return preview_composed_3d(_cfg(), payload)
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.get("/api/composer/skeletons")
    def api_composer_skeletons(
        track: str = Query(""),
        category: str = Query(""),
    ) -> dict[str, Any]:
        return list_composer_skeletons(_cfg(), track=track, category=category)

    @app.get("/api/composer/anim_slots")
    def api_composer_anim_slots(skeleton: str = Query("MTW2_2HSwordsman")) -> dict[str, Any]:
        return list_anim_slots(_cfg(), skeleton)

    @app.get("/api/composer/anim")
    def api_composer_anim(
        skeleton: str = Query("MTW2_2HSwordsman"),
        slot: str = Query("stand_a_idle"),
    ) -> dict[str, Any]:
        try:
            return load_skeleton_anim(_cfg(), skeleton, slot)
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

    @app.post("/api/lint")
    def api_lint_mod(payload: dict[str, Any]) -> dict[str, Any]:
        from m2tw_linter.linter import lint_mod_dir

        mod_dir = str(payload.get("mod_dir") or "").strip()
        if not mod_dir:
            raise HTTPException(status_code=400, detail="mod_dir is required")
        try:
            return lint_mod_dir(mod_dir).to_dict()
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @app.post("/api/mod/debug-json")
    def api_debug_mod_json(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.mod_exporter import debug_mod_spec_json

        if "raw_json" in payload and payload["raw_json"] is not None:
            return debug_mod_spec_json(str(payload["raw_json"]))
        if "spec" in payload and payload["spec"] is not None:
            return debug_mod_spec_json(payload["spec"])
        return debug_mod_spec_json(payload)

    @app.post("/api/studio/render-card")
    def api_studio_render_card(payload: dict[str, Any]) -> dict[str, Any]:
        import base64
        from m2tw_studio.studio import render_tga_from_rgba_png

        b64 = str(payload.get("png_base64") or "").strip()
        if not b64:
            raise HTTPException(status_code=400, detail="png_base64 is required")
        if "," in b64:
            b64 = b64.split(",", 1)[1]
        w = int(payload.get("width") or 48)
        h = int(payload.get("height") or 64)
        tga_bytes = render_tga_from_rgba_png(base64.b64decode(b64), size=(w, h))
        return {"tga_base64": base64.b64encode(tga_bytes).decode("ascii"), "size": [w, h]}

    @app.post("/api/composer/harvest")
    def api_composer_harvest(payload: dict[str, Any]) -> dict[str, Any]:
        from m2tw_indexer.pack_harvest import harvest_official_packs

        cfg = _cfg()
        try:
            kinds_raw = str(payload.get("kinds") or "mesh,texture")
            kinds = tuple(k.strip().lower() for k in kinds_raw.split(",") if k.strip())
            return harvest_official_packs(
                cfg,
                kinds=kinds,
                scope=str(payload.get("scope") or "referenced"),
                dry_run=bool(payload.get("dry_run", True)),
                rebuild=bool(payload.get("rebuild", False)),
            )
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.post("/api/composer/import-anim-file")
    async def api_composer_import_anim_file(
        request: Request,
        filename: str = Query(...),
        mod_id: str = Query("vanilla@m2tw"),
        offset: int = Query(0, ge=0),
        total_size: int = Query(0, ge=0),
        chunk_sha256: str = Query(""),
    ) -> dict[str, Any]:
        import hashlib
        import os
        import re

        allowed = {"skeletons.idx", "skeletons.dat", "pack.idx", "pack.dat"}
        fname = Path(filename).name.lower()
        if fname not in allowed:
            raise HTTPException(status_code=400, detail=f"Only {sorted(allowed)} are supported")
        safe_mod = re.sub(r"[^A-Za-z0-9_@.-]+", "_", mod_id).strip("_") or "vanilla@m2tw"
        cfg = _cfg()
        stage_dir = cfg.data_vault / "staging_anims" / safe_mod
        stage_dir.mkdir(parents=True, exist_ok=True)
        body = await request.body()
        if not body and offset == 0 and total_size > 0:
            raise HTTPException(status_code=400, detail="Empty file body")
        actual_sha = hashlib.sha256(body).hexdigest()
        if chunk_sha256 and actual_sha != chunk_sha256.lower():
            raise HTTPException(status_code=400, detail=f"Chunk SHA-256 mismatch at offset {offset}")
        target = stage_dir / fname
        if offset == 0 and total_size > 0 and (not target.exists() or target.stat().st_size != total_size):
            with target.open("wb") as fp:
                fp.truncate(total_size)
        fd = os.open(target, os.O_CREAT | os.O_RDWR, 0o644)
        try:
            written = os.pwrite(fd, body, offset) if body else 0
        finally:
            os.close(fd)
        staged = sorted(p.name for p in stage_dir.iterdir() if p.is_file())
        return {
            "ok": True,
            "mod_id": safe_mod,
            "filename": fname,
            "offset": offset,
            "chunk_bytes": written,
            "chunk_sha256": actual_sha,
            "staged": staged,
        }

    @app.post("/api/composer/import-anim-commit")
    def api_composer_import_anim_commit(payload: dict[str, Any]) -> dict[str, Any]:
        import re
        import shutil
        from m2tw_indexer.pack_harvest import import_animation_dir

        mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip()
        safe_mod = re.sub(r"[^A-Za-z0-9_@.-]+", "_", mod_id).strip("_") or "vanilla@m2tw"
        cfg = _cfg()
        stage_dir = cfg.data_vault / "staging_anims" / safe_mod
        if not stage_dir.is_dir():
            raise HTTPException(status_code=400, detail="No staged animation archive files found")
        expected_sizes = payload.get("expected_sizes") or {}
        for fname, exp_sz in expected_sizes.items():
            p = stage_dir / Path(str(fname)).name.lower()
            if not p.is_file() or p.stat().st_size != int(exp_sz):
                actual = p.stat().st_size if p.is_file() else -1
                raise HTTPException(status_code=400, detail=f"File size check failed for {fname}: expected {exp_sz}, got {actual}")
        try:
            res = import_animation_dir(cfg, stage_dir, mod_id=safe_mod)
            shutil.rmtree(stage_dir, ignore_errors=True)
            return res
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.get("/api/logs/tail")
    def api_logs_tail(lines: int = Query(80, ge=10, le=500)) -> dict[str, Any]:
        cfg = _cfg()
        if not cfg.game_root:
            return {"path": None, "lines": []}
        log_path = cfg.game_root / "system.log.txt"
        if not log_path.is_file():
            return {"path": str(log_path), "lines": []}
        all_lines = log_path.read_text(encoding="latin-1", errors="ignore").splitlines()
        return {"path": str(log_path), "lines": all_lines[-lines:]}

    @app.get("/api/ui-art")
    def api_list_ui_art(
        mod_id: str = Query("vanilla@m2tw"),
        category: str = Query(""),
        only_overridden: bool = Query(False),
    ) -> dict[str, Any]:
        from orchestrator.ui_art_registry import (
            UI_ART_CATEGORIES,
            apply_ui_art_overrides,
            build_ui_art_registry_from_index,
            load_ui_art_overrides,
            summarize_ui_art_registry,
        )

        cfg = _cfg()
        cat_filter = category.strip().lower()
        if cat_filter and cat_filter not in UI_ART_CATEGORIES:
            raise HTTPException(status_code=400, detail=f"Invalid category: {category!r}")
        try:
            registry = build_ui_art_registry_from_index(cfg, mod_id=mod_id)
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

        saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
        if saved_overrides:
            registry = apply_ui_art_overrides(registry, saved_overrides)

        entries = list(registry.values())
        if cat_filter:
            entries = [e for e in entries if e.get("category") == cat_filter]
        if only_overridden:
            entries = [e for e in entries if e.get("is_overridden")]

        return {
            "mod_id": mod_id,
            "summary": summarize_ui_art_registry(registry),
            "filtered_count": len(entries),
            "entries": entries,
        }

    @app.post("/api/ui-art/override")
    def api_override_ui_art(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.ui_art_registry import (
            apply_ui_art_overrides,
            build_ui_art_registry_from_index,
            is_valid_sha256,
            load_ui_art_overrides,
            normalize_ui_rel_path,
            save_ui_art_overrides,
            summarize_ui_art_registry,
        )

        cfg = _cfg()
        mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip() or "vanilla@m2tw"
        verify_cas = bool(payload.get("verify_cas", False))

        raw_items = payload.get("overrides")
        if raw_items is None:
            raw_items = [
                {
                    "rel_path": payload.get("rel_path"),
                    "replacement_sha256": payload.get("replacement_sha256"),
                    "source_sha256": payload.get("source_sha256"),
                    "category": payload.get("category"),
                    "replacement_vault": payload.get("replacement_vault"),
                    "notes": payload.get("notes"),
                }
            ]

        try:
            registry = build_ui_art_registry_from_index(cfg, mod_id=mod_id)
        except FileNotFoundError:
            registry = {}

        saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
        if saved_overrides:
            registry = apply_ui_art_overrides(registry, saved_overrides)

        try:
            updated_registry = apply_ui_art_overrides(registry, raw_items)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

        cas_missing: list[str] = []
        new_overrides = dict(saved_overrides)
        items_list = raw_items if isinstance(raw_items, list) else [
            {"rel_path": k, **(v if isinstance(v, dict) else {"replacement_sha256": v})}
            for k, v in raw_items.items()
        ]
        touched_paths: list[str] = []
        for item in items_list:
            rel_norm = normalize_ui_rel_path(str(item.get("rel_path") or ""))
            if not rel_norm:
                continue
            touched_paths.append(rel_norm)
            entry = updated_registry.get(rel_norm)
            rep_sha = str((entry or {}).get("replacement_sha256") or "").strip().lower()
            if rep_sha:
                vault = str((entry or {}).get("replacement_vault") or "media")
                in_cas = (
                    object_path(cfg.objects_dir_for_vault(vault), rep_sha).is_file()
                    or object_path(cfg.media_objects_dir, rep_sha).is_file()
                    or object_path(cfg.data_objects_dir, rep_sha).is_file()
                )
                if not in_cas:
                    cas_missing.append(f"{rel_norm}:{rep_sha}")
                new_overrides[rel_norm] = {
                    "rel_path": rel_norm,
                    "replacement_sha256": rep_sha,
                    "category": (entry or {}).get("category"),
                    "replacement_vault": vault,
                    "notes": (entry or {}).get("notes") or "",
                }
                if (entry or {}).get("source_sha256"):
                    new_overrides[rel_norm]["source_sha256"] = entry["source_sha256"]
            else:
                new_overrides.pop(rel_norm, None)

        if verify_cas and cas_missing:
            raise HTTPException(
                status_code=404,
                detail=f"Replacement SHA-256 object(s) not found in CAS: {', '.join(cas_missing)}",
            )

        overrides_path = save_ui_art_overrides(cfg, new_overrides, mod_id=mod_id)
        return {
            "ok": True,
            "mod_id": mod_id,
            "overrides_path": str(overrides_path),
            "touched_paths": touched_paths,
            "cas_missing": cas_missing,
            "summary": summarize_ui_art_registry(updated_registry),
            "entries": [updated_registry[p] for p in touched_paths if p in updated_registry],
        }

    @app.delete("/api/ui-art/override")
    def api_delete_ui_art_override(
        mod_id: str = Query("vanilla@m2tw"),
        rel_path: str = Query(""),
        clear_all: bool = Query(False),
    ) -> dict[str, Any]:
        from orchestrator.ui_art_registry import (
            load_ui_art_overrides,
            normalize_ui_rel_path,
            save_ui_art_overrides,
        )

        cfg = _cfg()
        saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
        if clear_all:
            removed = len(saved_overrides)
            save_ui_art_overrides(cfg, {}, mod_id=mod_id)
            return {"ok": True, "mod_id": mod_id, "removed": removed}

        if not rel_path.strip():
            raise HTTPException(status_code=400, detail="rel_path is required unless clear_all=true")
        norm = normalize_ui_rel_path(rel_path)
        by_low = {k.lower(): k for k in saved_overrides}
        key = by_low.get(norm.lower())
        if key is None:
            raise HTTPException(status_code=404, detail=f"Override not found for {norm}")
        saved_overrides.pop(key)
        save_ui_art_overrides(cfg, saved_overrides, mod_id=mod_id)
        return {"ok": True, "mod_id": mod_id, "removed": 1, "rel_path": key}

    @app.get("/api/ui-art/preview/{sha256}.png")
    def api_ui_art_preview_png(sha256: str) -> Response:
        from orchestrator.ui_art_registry import is_valid_sha256

        cfg = _cfg()
        if not is_valid_sha256(sha256):
            raise HTTPException(status_code=400, detail="Invalid sha256")
        p = object_path(cfg.media_objects_dir, sha256.lower())
        if not p.is_file():
            p = object_path(cfg.data_objects_dir, sha256.lower())
        if not p.is_file():
            raise HTTPException(status_code=404, detail="UI art object not found")
        raw = p.read_bytes()
        if raw.startswith(b"\x89PNG\r\n\x1a\n"):
            return Response(content=raw, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})
        png_bytes = _render_tga_to_png(str(p)) or _render_texture_preview_png(str(p), "orig", "", 0, max_px=1024, keep_alpha=True)
        if not png_bytes:
            raise HTTPException(status_code=422, detail="Could not decode UI art image")
        return Response(content=png_bytes, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})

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

    @app.get("/api/asset-domains")
    def api_list_asset_domains(
        mod_id: str = Query("vanilla@m2tw"),
        domain: str = Query(""),
        q: str = Query(""),
        overridden_only: bool = Query(False),
        offset: int = Query(0, ge=0),
        limit: int = Query(50, ge=1, le=500),
    ) -> dict[str, Any]:
        from orchestrator.asset_domain_registry import (
            apply_domain_overrides,
            build_domain_registry_from_index,
            load_domain_overrides,
            summarize_domain_registry,
        )

        cfg = _cfg()
        try:
            registry = build_domain_registry_from_index(cfg, mod_id=mod_id)
        except FileNotFoundError:
            registry = {}
        saved = load_domain_overrides(cfg, mod_id=mod_id)
        if saved:
            registry = apply_domain_overrides(registry, saved)

        dom_low = domain.strip().lower()
        q_low = q.strip().lower()
        filtered: list[dict[str, Any]] = []
        for entry in registry.values():
            if dom_low and str(entry.get("domain") or "").lower() != dom_low:
                continue
            if overridden_only and not entry.get("overridden"):
                continue
            if q_low and q_low not in str(entry.get("rel_path") or "").lower() and q_low not in str(entry.get("effective_sha256") or "").lower():
                continue
            filtered.append(entry)

        total = len(filtered)
        page_items = filtered[offset : offset + limit]
        return {
            "ok": True,
            "mod_id": mod_id,
            "total": total,
            "offset": offset,
            "limit": limit,
            "items": page_items,
            "summary": summarize_domain_registry(registry),
        }

    @app.post("/api/asset-domains/override")
    def api_override_asset_domain(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.asset_domain_registry import (
            apply_domain_overrides,
            build_domain_registry_from_index,
            is_valid_sha256,
            load_domain_overrides,
            normalize_domain_rel_path,
            save_domain_overrides,
            summarize_domain_registry,
        )

        cfg = _cfg()
        mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip() or "vanilla@m2tw"
        rel_path = normalize_domain_rel_path(str(payload.get("rel_path") or ""))
        rep_sha = str(payload.get("replacement_sha256") or "").strip().lower()
        if not rel_path or not is_valid_sha256(rep_sha):
            raise HTTPException(status_code=400, detail="Valid rel_path and 64-char replacement_sha256 are required")
        if bool(payload.get("verify_cas", False)):
            if not object_path(cfg.media_objects_dir, rep_sha).is_file() and not object_path(cfg.data_objects_dir, rep_sha).is_file():
                raise HTTPException(status_code=404, detail="replacement_sha256 not found in CAS")

        try:
            registry = build_domain_registry_from_index(cfg, mod_id=mod_id)
        except FileNotFoundError:
            registry = {}
        saved = load_domain_overrides(cfg, mod_id=mod_id)
        if saved:
            registry = apply_domain_overrides(registry, saved)
        item = {
            "rel_path": rel_path,
            "replacement_sha256": rep_sha,
            "replacement_vault": str(payload.get("replacement_vault") or "media"),
            "notes": str(payload.get("notes") or ""),
        }
        updated = apply_domain_overrides(registry, [item])
        saved[rel_path] = item
        out_path = save_domain_overrides(cfg, saved, mod_id=mod_id)
        return {
            "ok": True,
            "mod_id": mod_id,
            "rel_path": rel_path,
            "replacement_sha256": rep_sha,
            "overrides_path": str(out_path),
            "summary": summarize_domain_registry(updated),
        }

    @app.delete("/api/asset-domains/override")
    def api_delete_asset_domain_override(
        mod_id: str = Query("vanilla@m2tw"),
        rel_path: str = Query(""),
        clear_all: bool = Query(False),
    ) -> dict[str, Any]:
        from orchestrator.asset_domain_registry import (
            load_domain_overrides,
            normalize_domain_rel_path,
            save_domain_overrides,
        )

        cfg = _cfg()
        saved = load_domain_overrides(cfg, mod_id=mod_id)
        if clear_all:
            n = len(saved)
            save_domain_overrides(cfg, {}, mod_id=mod_id)
            return {"ok": True, "mod_id": mod_id, "removed": n}
        norm = normalize_domain_rel_path(rel_path)
        by_low = {k.lower(): k for k in saved.keys()}
        key = by_low.get(norm.lower())
        if key is None:
            raise HTTPException(status_code=404, detail=f"Override not found for {norm}")
        saved.pop(key)
        save_domain_overrides(cfg, saved, mod_id=mod_id)
        return {"ok": True, "mod_id": mod_id, "removed": 1, "rel_path": key}

    @app.post("/api/texture/flood-recolor")
    def api_texture_flood_recolor(payload: dict[str, Any]) -> dict[str, Any]:
        import base64
        import hashlib
        from m2tw_atlas.reskin import flood_recolor_texture_bytes
        from orchestrator.ui_art_registry import is_valid_sha256

        cfg = _cfg()
        src_sha = str(payload.get("source_sha256") or "").strip().lower()
        if not is_valid_sha256(src_sha):
            raise HTTPException(status_code=400, detail="Valid source_sha256 is required")
        p = object_path(cfg.media_objects_dir, src_sha)
        if not p.is_file():
            p = object_path(cfg.data_objects_dir, src_sha)
        if not p.is_file():
            raise HTTPException(status_code=404, detail="Source texture not found in CAS")

        try:
            res = flood_recolor_texture_bytes(
                p.read_bytes(),
                seed_x=int(payload.get("seed_x") or 0),
                seed_y=int(payload.get("seed_y") or 0),
                target_color=str(payload.get("target_color") or "#b92222"),
                tolerance=int(payload.get("tolerance") if payload.get("tolerance") is not None else 28),
                contiguous=bool(payload.get("contiguous", True)),
                preserve_shading=bool(payload.get("preserve_shading", True)),
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

        tex_bytes = res["texture_bytes"]
        new_sha = hashlib.sha256(tex_bytes).hexdigest()
        if resolve_app_mode() != "demo":
            try:
                dst = object_path(cfg.media_objects_dir, new_sha)
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.is_file():
                    dst.write_bytes(tex_bytes)
            except OSError:
                pass

        return {
            "ok": True,
            "source_sha256": src_sha,
            "texture_sha256": new_sha,
            "width": res["width"],
            "height": res["height"],
            "pixels_changed": res["pixels_changed"],
            "preview_png_b64": base64.b64encode(res["png_bytes"]).decode("ascii"),
        }

    @app.post("/api/texture/stamp-emblem")
    def api_texture_stamp_emblem(payload: dict[str, Any]) -> dict[str, Any]:
        import base64
        import hashlib
        from m2tw_atlas.reskin import stamp_emblem_on_texture_bytes
        from orchestrator.ui_art_registry import is_valid_sha256

        cfg = _cfg()
        src_sha = str(payload.get("source_sha256") or "").strip().lower()
        if not is_valid_sha256(src_sha):
            raise HTTPException(status_code=400, detail="Valid source_sha256 is required")
        p = object_path(cfg.media_objects_dir, src_sha)
        if not p.is_file():
            p = object_path(cfg.data_objects_dir, src_sha)
        if not p.is_file():
            raise HTTPException(status_code=404, detail="Source texture not found in CAS")

        emb_b64 = str(payload.get("emblem_b64") or "").strip()
        if not emb_b64:
            raise HTTPException(status_code=400, detail="emblem_b64 is required")
        if "," in emb_b64 and emb_b64.startswith("data:"):
            emb_b64 = emb_b64.split(",", 1)[1]
        try:
            emb_bytes = base64.b64decode(emb_b64, validate=False)
        except Exception as exc:
            raise HTTPException(status_code=400, detail=f"Invalid emblem_b64: {exc}")

        try:
            res = stamp_emblem_on_texture_bytes(
                p.read_bytes(),
                emb_bytes,
                x=int(payload.get("x") or 0),
                y=int(payload.get("y") or 0),
                width=int(payload.get("width") or 0),
                height=int(payload.get("height") or 0),
                opacity=float(payload.get("opacity") if payload.get("opacity") is not None else 0.95),
                blend_shading=bool(payload.get("blend_shading", True)),
                rotate_deg=float(payload.get("rotate_deg") or 0.0),
                flip_x=bool(payload.get("flip_x", False)),
                flip_y=bool(payload.get("flip_y", False)),
            )
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc))

        tex_bytes = res["texture_bytes"]
        new_sha = hashlib.sha256(tex_bytes).hexdigest()
        if resolve_app_mode() != "demo":
            try:
                dst = object_path(cfg.media_objects_dir, new_sha)
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.is_file():
                    dst.write_bytes(tex_bytes)
            except OSError:
                pass

        return {
            "ok": True,
            "source_sha256": src_sha,
            "texture_sha256": new_sha,
            "width": res["width"],
            "height": res["height"],
            "emblem_box": res["emblem_box"],
            "preview_png_b64": base64.b64encode(res["png_bytes"]).decode("ascii"),
        }

    @app.get("/api/ui-art/spec/{sha256}")
    def api_ui_art_spec(sha256: str) -> dict[str, Any]:
        from PIL import Image
        from orchestrator.ui_art_registry import is_valid_sha256

        cfg = _cfg()
        if not is_valid_sha256(sha256):
            raise HTTPException(status_code=400, detail="Invalid sha256")
        p = object_path(cfg.media_objects_dir, sha256.lower())
        if not p.is_file():
            p = object_path(cfg.data_objects_dir, sha256.lower())
        if not p.is_file():
            raise HTTPException(status_code=404, detail="UI art object not found")
        with Image.open(p) as im:
            return {
                "ok": True,
                "sha256": sha256.lower(),
                "width": int(im.width),
                "height": int(im.height),
                "format": str(im.format or "TGA"),
                "mode": str(im.mode),
            }

    @app.post("/api/ui-art/crop-override")
    def api_crop_override_ui_art(payload: dict[str, Any]) -> dict[str, Any]:
        import base64
        import hashlib
        import io
        from PIL import Image
        from orchestrator.ui_art_registry import (
            apply_ui_art_overrides,
            build_ui_art_registry_from_index,
            classify_ui_art_category,
            load_ui_art_overrides,
            normalize_ui_rel_path,
            save_ui_art_overrides,
            summarize_ui_art_registry,
        )

        cfg = _cfg()
        mod_id = str(payload.get("mod_id") or "vanilla@m2tw").strip() or "vanilla@m2tw"
        rel_path = normalize_ui_rel_path(str(payload.get("rel_path") or ""))
        if not rel_path:
            raise HTTPException(status_code=400, detail="rel_path is required")
        raw_b64 = str(payload.get("image_b64") or "").strip()
        if not raw_b64:
            raise HTTPException(status_code=400, detail="image_b64 is required")
        if "," in raw_b64 and raw_b64.startswith("data:"):
            raw_b64 = raw_b64.split(",", 1)[1]
        try:
            src_bytes = base64.b64decode(raw_b64, validate=False)
            src_im = Image.open(io.BytesIO(src_bytes)).convert("RGBA")
        except Exception as exc:
            raise HTTPException(status_code=422, detail=f"Invalid image data: {exc}")

        try:
            registry = build_ui_art_registry_from_index(cfg, mod_id=mod_id)
        except FileNotFoundError:
            registry = {}
        saved_overrides = load_ui_art_overrides(cfg, mod_id=mod_id)
        if saved_overrides:
            registry = apply_ui_art_overrides(registry, saved_overrides)
        existing = registry.get(rel_path)

        target_w = int(payload.get("target_width") or 0)
        target_h = int(payload.get("target_height") or 0)
        if (target_w <= 0 or target_h <= 0) and existing and existing.get("source_sha256"):
            sp = object_path(cfg.media_objects_dir, str(existing.get("source_sha256")))
            if not sp.is_file():
                sp = object_path(cfg.data_objects_dir, existing.source_sha256)
            if sp.is_file():
                try:
                    with Image.open(sp) as sim:
                        target_w, target_h = int(sim.width), int(sim.height)
                except Exception:
                    pass
        if target_w <= 0 or target_h <= 0:
            low = rel_path.lower()
            if "loading_logo" in low:
                target_w, target_h = 256, 256
            elif "loading_screen" in low:
                target_w, target_h = 1024, 768
            else:
                target_w, target_h = src_im.width, src_im.height

        crop = payload.get("crop")
        if isinstance(crop, dict) and float(crop.get("w") or 0) > 0 and float(crop.get("h") or 0) > 0:
            cx = max(0, int(round(float(crop.get("x") or 0))))
            cy = max(0, int(round(float(crop.get("y") or 0))))
            cw = max(1, int(round(float(crop.get("w")))))
            ch = max(1, int(round(float(crop.get("h")))))
            cx2 = min(src_im.width, cx + cw)
            cy2 = min(src_im.height, cy + ch)
            if cx2 > cx and cy2 > cy:
                src_im = src_im.crop((cx, cy, cx2, cy2))
        else:
            # Center-crop to match target aspect ratio
            target_ratio = target_w / max(1, target_h)
            src_ratio = src_im.width / max(1, src_im.height)
            if src_ratio > target_ratio * 1.01:
                new_w = max(1, int(round(src_im.height * target_ratio)))
                x0 = max(0, (src_im.width - new_w) // 2)
                src_im = src_im.crop((x0, 0, x0 + new_w, src_im.height))
            elif src_ratio < target_ratio * 0.99:
                new_h = max(1, int(round(src_im.width / target_ratio)))
                y0 = max(0, (src_im.height - new_h) // 2)
                src_im = src_im.crop((0, y0, src_im.width, y0 + new_h))

        out_im = src_im.resize((target_w, target_h), Image.Resampling.LANCZOS)
        out_buf = io.BytesIO()
        out_fmt = "PNG" if rel_path.lower().endswith(".png") else "TGA"
        if out_fmt == "PNG":
            out_im.save(out_buf, format="PNG")
        else:
            out_im.save(out_buf, format="TGA", compression=None)
        out_bytes = out_buf.getvalue()
        rep_sha = hashlib.sha256(out_bytes).hexdigest()

        obj_dst = object_path(cfg.media_objects_dir, rep_sha)
        obj_dst.parent.mkdir(parents=True, exist_ok=True)
        if not obj_dst.is_file():
            obj_dst.write_bytes(out_bytes)

        category = str(payload.get("category") or (existing.get("category") if existing else "") or classify_ui_art_category(rel_path) or "ui_icon")
        source_sha = str(payload.get("source_sha256") or (existing.get("source_sha256") if existing else "") or "").strip().lower()
        new_item = {
            "rel_path": rel_path,
            "replacement_sha256": rep_sha,
            "source_sha256": source_sha,
            "category": category,
            "replacement_vault": "media",
            "notes": str(payload.get("notes") or f"Cropped & converted ({target_w}x{target_h} {out_fmt})"),
        }
        updated_registry = apply_ui_art_overrides(registry, [new_item])
        new_overrides: dict[str, dict[str, Any]] = dict(saved_overrides)
        new_overrides[rel_path] = new_item
        overrides_path = save_ui_art_overrides(cfg, new_overrides, mod_id=mod_id)
        return {
            "ok": True,
            "mod_id": mod_id,
            "rel_path": rel_path,
            "replacement_sha256": rep_sha,
            "width": target_w,
            "height": target_h,
            "format": out_fmt,
            "overrides_path": str(overrides_path),
            "summary": summarize_ui_art_registry(updated_registry),
        }

    @app.get("/api/showcase/england-chaos-preset")
    def api_showcase_england_chaos_preset() -> dict[str, Any]:
        """Return a chaotic Any-Mesh + Any-Armament + Any-Mount + M2EX-Dismount preset for England."""
        if resolve_app_mode() != "demo":
            raise HTTPException(status_code=404, detail="Chaos Showcase is only enabled in demo mode.")
        cfg = _cfg()
        cat = _load_catalog(cfg)
        all_units = list((cat.get("units") or {}).items())

        # Collect vanilla@m2tw land soldier_models guaranteed to exist in packs/data_0.pack
        mesh_options: list[dict[str, str]] = []
        seen_models: set[str] = set()
        for uid, u in all_units:
            if str(u.get("source_mod") or "") != "vanilla@m2tw":
                continue
            if str(u.get("category") or "").lower() == "ship":
                continue
            sm = str(u.get("soldier_model") or "").strip()
            if not sm or sm in seen_models or any(k in sm.lower() for k in ("horse", "camel", "elephant")):
                continue
            seen_models.add(sm)
            mesh_options.append({"model": sm, "label": sm, "source_mod": "vanilla@m2tw"})
            if len(mesh_options) >= 60:
                break

        mounts_cycle = ["heavy horse", "barded horse", "eastern armoured horse", "camel", "elephant", "elephant_cannon"]
        weapons_cycle = [
            {"pri": "lance", "pri_atk": 16, "pri_chg": 12, "missile": "no", "range": 0, "ammo": 0, "sec": "sword", "sec_atk": 11},
            {"pri": "arquebus", "pri_atk": 15, "pri_chg": 2, "missile": "arquebus_bullet", "range": 110, "ammo": 25, "sec": "mace", "sec_atk": 9},
            {"pri": "longbow", "pri_atk": 12, "pri_chg": 2, "missile": "arrow", "range": 160, "ammo": 30, "sec": "sword", "sec_atk": 10},
            {"pri": "two_handed_sword", "pri_atk": 18, "pri_chg": 8, "missile": "no", "range": 0, "ammo": 0, "sec": "none", "sec_atk": 0},
            {"pri": "halberd", "pri_atk": 15, "pri_chg": 7, "missile": "no", "range": 0, "ammo": 0, "sec": "sword", "sec_atk": 10},
            {"pri": "crossbow", "pri_atk": 14, "pri_chg": 2, "missile": "bolt", "range": 140, "ammo": 28, "sec": "mace", "sec_atk": 9},
        ]

        picked: list[dict[str, Any]] = []
        seen_types: set[str] = set()
        for idx, (uid, u) in enumerate(all_units):
            if str(u.get("category") or "").lower() == "ship":
                continue
            utype = str(u.get("original_type") or uid)
            if utype in seen_types:
                continue
            seen_types.add(utype)
            stats = dict(u.get("stats") or {})
            w = weapons_cycle[idx % len(weapons_cycle)]
            mnt = mounts_cycle[idx % len(mounts_cycle)]
            smodel = str(u.get("soldier_model") or (mesh_options[idx % len(mesh_options)]["model"] if mesh_options else "peasant"))
            picked.append({
                "unit_id": uid,
                "type": f"Test Unit {len(picked) + 1} - {utype}",
                "dictionary": f"Test_Unit_{len(picked) + 1}",
                "source_mod": str(u.get("source_mod") or "vanilla"),
                "category": "cavalry" if mnt else "infantry",
                "class": "missile" if w["missile"] != "no" else "heavy",
                "soldier_model": smodel,
                "soldier_count": 24 if "elephant" not in mnt else 6,
                "pri_weapon": w["pri"],
                "pri_missile": w["missile"],
                "pri_range": w["range"],
                "pri_ammo": w["ammo"],
                "sec_weapon": w["sec"],
                "sec_attack": w["sec_atk"],
                "attack": w["pri_atk"],
                "charge": w["pri_chg"],
                "defence": int(stats.get("defence") or 14),
                "cost": int(stats.get("cost") or 750),
                "mount": mnt,
                "can_dismount": True,
                "dismount_model": smodel,
                "ownership": ["england"],
            })
            if len(picked) >= 6:
                break

        if not picked:
            for idx in range(4):
                w = weapons_cycle[idx]
                mnt = mounts_cycle[idx]
                smodel = ["teutonic_knights", "jaguar_warriors", "sherwood_archers", "dismounted_feudal_knights"][idx]
                picked.append({
                    "unit_id": f"chaos_{smodel}",
                    "type": f"Test Unit {idx + 1} - {smodel.replace('_', ' ').title()}",
                    "dictionary": f"Test_Unit_{idx + 1}",
                    "source_mod": "showcase_preset",
                    "category": "cavalry",
                    "class": "missile" if w["missile"] != "no" else "heavy",
                    "soldier_model": smodel,
                    "soldier_count": 32,
                    "pri_weapon": w["pri"],
                    "pri_missile": w["missile"],
                    "pri_range": w["range"],
                    "pri_ammo": w["ammo"],
                    "sec_weapon": w["sec"],
                    "sec_attack": w["sec_atk"],
                    "attack": w["pri_atk"],
                    "charge": w["pri_chg"],
                    "defence": 16,
                    "cost": 850,
                    "mount": mnt,
                    "can_dismount": True,
                    "dismount_model": smodel,
                    "ownership": ["england"],
                })

        # Test Unit 7: Always Cannon (siege), with a randomly picked foot Mesh
        import random
        infantry_meshes = [
            mo["model"] for mo in mesh_options
            if not any(k in mo["model"].lower() for k in ("horse", "camel", "elephant"))
        ]
        rand_artillery_mesh = random.choice(infantry_meshes) if infantry_meshes else "jaguar_warriors"
        picked.append({
            "unit_id": "chaos_random_cannon",
            "type": f"Test Unit 7 - Cannon ({rand_artillery_mesh})",
            "dictionary": "Test_Unit_7",
            "source_mod": "showcase_preset",
            "category": "siege",
            "class": "missile",
            "engine": "cannon",
            "soldier_model": rand_artillery_mesh,
            "soldier_count": 16,
            "pri_weapon": "arquebus",
            "pri_missile": "cannon_shot",
            "pri_range": 340,
            "pri_ammo": 30,
            "sec_weapon": "sword",
            "sec_attack": 14,
            "attack": 45,
            "charge": 4,
            "defence": 14,
            "cost": 1150,
            "mount": "",
            "can_dismount": False,
            "dismount_model": rand_artillery_mesh,
            "ownership": ["england"],
        })

        return {
            "mod_name": "england_chaos_demo",
            "faction": "england",
            "units": picked,
            "mesh_options": mesh_options[:60],
            "mount_options": ["", "heavy horse", "mailed horse", "barded horse", "eastern armoured horse", "camel", "elephant", "elephant_rocket", "elephant_cannon"],
            "weapon_options": weapons_cycle,
        }

    @app.post("/api/showcase/export-mod-zip")
    def api_showcase_export_mod_zip(payload: dict[str, Any]) -> Response:
        """Export an ultra-lightweight custom unit mix-and-match mod bundle (.zip + install_mod.bat) in memory."""
        if resolve_app_mode() != "demo":
            raise HTTPException(status_code=404, detail="Chaos Showcase export is only enabled in demo mode.")
        import io
        import re
        import tempfile
        import zipfile
        from orchestrator.mod_exporter import compile_mod_from_spec_json
        from orchestrator.recipe_builder import export_recipe_bundle

        raw_name = str(payload.get("mod_name") or "england_chaos_demo")
        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", raw_name).strip("_") or "england_chaos_demo"
        faction = re.sub(r"[^A-Za-z0-9_]+", "_", str(payload.get("faction") or "england")).strip("_") or "england"
        raw_units = payload.get("units") or []
        if not isinstance(raw_units, list) or not raw_units:
            raise HTTPException(status_code=400, detail="At least one unit is required to export a mod bundle.")

        base_edu_units: list[dict[str, Any]] = []
        base_models: dict[str, dict[str, Any]] = {}
        base_models_ci: dict[str, str] = {}
        seen_names: set[str] = set()
        try:
            from m2tw_indexer import db as fdb
            cfg_now = _cfg()
            db_file = fdb.db_path(cfg_now)
            if db_file.is_file():
                conn = fdb.connect(cfg_now, readonly=True)
                try:
                    rows = conn.execute(
                        "SELECT cr.doc_json FROM config_records cr "
                        "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                        "WHERE mr.mod_id = 'vanilla@m2tw' AND cr.kind = 'edu' "
                        "ORDER BY mr.rowid"
                    ).fetchall()
                    for (doc_str,) in rows:
                        d = json.loads(doc_str)
                        if d.get("raw_block") and d.get("type"):
                            base_edu_units.append({"type": d["type"], "raw_block": d["raw_block"]})
                            seen_names.add(str(d["type"]))
                    m_rows = conn.execute(
                        "SELECT cr.doc_json FROM config_records cr "
                        "JOIN mod_record_refs mr ON cr.record_sha256 = mr.record_sha256 "
                        "WHERE mr.mod_id = 'vanilla@m2tw' AND cr.kind = 'modeldb' "
                        "ORDER BY mr.rowid"
                    ).fetchall()
                    for (mdoc_str,) in m_rows:
                        md = json.loads(mdoc_str)
                        mname = str(md.get("name") or "").strip()
                        if mname:
                            base_models[mname] = md
                            base_models_ci[mname.lower()] = mname
                finally:
                    conn.close()
        except Exception:
            pass

        def _lp(s: str) -> str:
            return f"{len(s)} {s}" if s else "0"

        def _model_tex_att_rows(md: dict[str, Any]) -> tuple[list[str], list[str], list[str]]:
            extra_paths: list[str] = []
            ftexs = list(md.get("faction_textures") or [])
            if ftexs and not any(str(ft.get("faction") or "").lower() == faction.lower() for ft in ftexs):
                ft_copy = dict(ftexs[0])
                ft_copy["faction"] = faction
                ftexs.append(ft_copy)
            tex_rows: list[str] = []
            for ft in ftexs:
                fac = str(ft.get("faction") or "")
                diff = str(ft.get("diffuse_path") or ft.get("diffuse") or "")
                norm = str(ft.get("normal_path") or ft.get("normal") or "")
                spr = str(ft.get("sprite_path") or ft.get("sprite") or "")
                tex_rows.append(f"{_lp(fac)} {_lp(diff)} {_lp(norm)} {_lp(spr)}")
                for p in (diff, norm, spr):
                    if p:
                        extra_paths.append(p if p.startswith("data/") else f"data/{p}")
            fatts = list(md.get("faction_attachments") or [])
            if fatts and not any(str(fa.get("faction") or "").lower() == faction.lower() for fa in fatts):
                fa_copy = dict(fatts[0])
                fa_copy["faction"] = faction
                fatts.append(fa_copy)
            att_rows: list[str] = []
            for fa in fatts:
                fac = str(fa.get("faction") or "")
                adiff = str(fa.get("att_diffuse_path") or fa.get("diffuse") or "")
                anorm = str(fa.get("att_normal_path") or fa.get("normal") or "")
                att_rows.append(f"{_lp(fac)} {_lp(adiff)} {_lp(anorm)} 0")
                for p in (adiff, anorm):
                    if p:
                        extra_paths.append(p if p.startswith("data/") else f"data/{p}")
            return tex_rows, att_rows, extra_paths

        weapon_donor_models = {
            "sword": ["dismounted_english_knights", "feudal_knights"],
            "mace": ["mailed_knights", "dismounted_feudal_knights"],
            "longbow": ["sherwood_archers", "longbowmen", "yeoman_archers"],
            "crossbow": ["pavise_crossbowmen", "crossbowmen", "genoese_crossbowmen"],
            "arquebus": ["arquebusiers", "hand_gunners", "musketeers"],
            "halberd": ["halberd_militia", "swiss_pikemen", "heavy_billmen"],
            "two_handed_sword": ["dismounted_feudal_knights", "forlorn_hope", "zweihander"],
            "lance": ["feudal_knights", "mailed_knights"],
        }
        extra_vanilla_assets: list[str] = []
        mesh_syntheses: list[dict[str, Any]] = []
        if base_models:
            extra_vanilla_assets.append("data/unit_models/battle_models.modeldb")

        edu_units: list[dict[str, Any]] = []
        for idx, u in enumerate(raw_units[:40]):
            if not isinstance(u, dict):
                continue
            utype = str(u.get("type") or u.get("unit_id") or f"Chaos_Unit_{idx+1}").strip()
            if utype in seen_names:
                utype = f"{utype}_{idx+1}"
            seen_names.add(utype)
            udict = re.sub(r"[^A-Za-z0-9_]+", "_", str(u.get("dictionary") or utype)).strip("_") or f"Chaos_Unit_{idx+1}"
            sc = max(1, min(240, int(u.get("soldier_count") or 40)))
            atk = max(1, min(99, int(u.get("attack") or 12)))
            chg = max(0, min(99, int(u.get("charge") or 6)))
            dfn = max(0, min(99, int(u.get("defence") or 14)))
            cost = max(10, min(50000, int(u.get("cost") or 650)))
            mnt = str(u.get("mount") or "").strip()
            smodel = str(u.get("soldier_model") or "peasant").strip()
            pri_missile = str(u.get("pri_missile") or "no").strip() or "no"
            pri_range = int(u.get("pri_range") or (140 if pri_missile != "no" else 0))
            pri_ammo = int(u.get("pri_ammo") or (25 if pri_missile != "no" else 0))
            sec_weapon = str(u.get("sec_weapon") or "sword").strip()
            sec_atk = int(u.get("sec_attack") or (10 if sec_weapon not in ("", "none", "no") else 0))
            can_dismount = bool(u.get("can_dismount", bool(mnt))) and bool(mnt)
            dismount_model = str(u.get("dismount_model") or smodel).strip()
            cat_val = "cavalry" if mnt else str(u.get("category") or "infantry")
            cls_val = "missile" if pri_missile != "no" else str(u.get("class") or "heavy")

            unit_doc: dict[str, Any] = {
                "type": utype,
                "dictionary": udict,
                "category": cat_val,
                "class": cls_val,
                "engine": str(u.get("engine") or ("cannon" if cat_val == "siege" else "")) or None,
                "soldier_model": smodel,
                "ownership": [faction],
                "mount": mnt or None,
                "stats": {
                    "soldier_count": sc,
                    "pri_atk": atk,
                    "pri_chg": chg,
                    "pri_missile": pri_missile,
                    "pri_range": pri_range,
                    "pri_ammo": pri_ammo,
                    "pri_weapon_type": "missile" if pri_missile != "no" else "melee",
                    "pri_tech_type": "missile_gunpowder" if "musket" in pri_missile else ("missile_mechanical" if pri_missile != "no" else "melee_simple"),
                    "sec_atk": sec_atk,
                    "sec_chg": max(0, sec_atk // 3),
                    "sec_weapon_type": "melee" if sec_atk > 0 else "no",
                    "armour": max(0, dfn // 2),
                    "defence_skill": max(0, dfn - dfn // 2),
                    "shield": 3 if sec_weapon in ("sword", "mace") else 0,
                    "cost": cost,
                    "upkeep": max(10, cost // 4),
                },
            }
            dw_key = str(u.get("dismount_weapon") or ("longbow" if pri_missile == "arrow" else "crossbow" if pri_missile == "bolt" else "arquebus" if "musket" in pri_missile else "sword"))
            src_key = base_models_ci.get(smodel.lower())
            if src_key and src_key in base_models:
                src_md = base_models[src_key]
                src_meshes = list(src_md.get("meshes") or [])
                if src_meshes:
                    body_rel = src_meshes[0] if src_meshes[0].startswith("data/") else f"data/{src_meshes[0]}"
                    extra_vanilla_assets.append(body_rel)
                    tex_rows, att_rows, tex_paths = _model_tex_att_rows(src_md)
                    extra_vanilla_assets.extend(tex_paths)

                    pri_w = str(u.get("pri_weapon") or "lance")
                    attach_rel = ""
                    attach_md = None
                    for cand in weapon_donor_models.get(pri_w, []):
                        ck = base_models_ci.get(cand.lower())
                        if ck and base_models[ck].get("meshes"):
                            attach_md = base_models[ck]
                            cm = attach_md["meshes"][0]
                            attach_rel = cm if cm.startswith("data/") else f"data/{cm}"
                            extra_vanilla_assets.append(attach_rel)
                            _, d_att_rows, d_att_paths = _model_tex_att_rows(attach_md)
                            if d_att_rows:
                                att_rows = d_att_rows
                                extra_vanilla_assets.extend(d_att_paths)
                            break

                    synth_name = f"chaos_unit_{idx + 1}"
                    out_mesh_rel = f"data/unit_models/_Chaos/{synth_name}_lod0.mesh"
                    src_skels = list(src_md.get("skeletons") or [])
                    if mnt:
                        mnt_low = mnt.lower()
                        m_type = "Camel" if "camel" in mnt_low else ("Elephant" if "elephant" in mnt_low else "Horse")
                        if m_type == "Horse":
                            skel_pri = "MTW2_HR_Bow" if pri_missile != "no" else "MTW2_HR_Sword"
                        else:
                            skel_pri = src_skels[0] if src_skels else "MTW2_HR_Sword"
                        pri_anim = "MTW2_HR_Bow_Primary" if pri_missile != "no" else "MTW2_Sword_Primary"
                    else:
                        m_type = "None"
                        donor_skels = list((attach_md or {}).get("skeletons") or [])
                        skel_pri = donor_skels[0] if donor_skels else (src_skels[0] if src_skels else "MTW2_Swordsman")
                        pri_anim = "MTW2_Sword_Primary"

                    mesh_syntheses.append({
                        "model_name": synth_name,
                        "base_model": src_key,
                        "body_mesh": body_rel,
                        "attach_mesh": attach_rel,
                        "out_mesh": out_mesh_rel,
                        "tex_rows": tex_rows,
                        "att_rows": att_rows,
                        "mount_type": m_type,
                        "skeleton_pri": skel_pri,
                        "pri_anim": pri_anim,
                    })
                    unit_doc["soldier_model"] = synth_name
                    unit_doc["armour_ug_models"] = synth_name

                    if can_dismount:
                        dm_name = f"{synth_name}_dismount"
                        dm_out = f"data/unit_models/_Chaos/{dm_name}_lod0.mesh"
                        dm_attach = ""
                        dm_md = None
                        dm_att_rows = list(att_rows)
                        for cand in weapon_donor_models.get(dw_key, []):
                            ck = base_models_ci.get(cand.lower())
                            if ck and base_models[ck].get("meshes"):
                                dm_md = base_models[ck]
                                cm = dm_md["meshes"][0]
                                dm_attach = cm if cm.startswith("data/") else f"data/{cm}"
                                extra_vanilla_assets.append(dm_attach)
                                _, d2_att_rows, d2_att_paths = _model_tex_att_rows(dm_md)
                                if d2_att_rows:
                                    dm_att_rows = d2_att_rows
                                    extra_vanilla_assets.extend(d2_att_paths)
                                break
                        dm_skels = list((dm_md or {}).get("skeletons") or [])
                        d_skel = dm_skels[0] if dm_skels else "MTW2_Swordsman"
                        mesh_syntheses.append({
                            "model_name": dm_name,
                            "base_model": src_key,
                            "body_mesh": body_rel,
                            "attach_mesh": dm_attach,
                            "out_mesh": dm_out,
                            "tex_rows": tex_rows,
                            "att_rows": dm_att_rows,
                            "mount_type": "None",
                            "skeleton_pri": d_skel,
                            "pri_anim": "MTW2_Sword_Primary",
                        })
                        dismount_model = dm_name

            if can_dismount:
                dw_map = {
                    "sword": f"{max(6, atk - 2)}, {max(2, chg // 2)}, no, 0, 0, melee, melee_simple, slashing, sword, 25, 1",
                    "two_handed_sword": f"{max(8, atk)}, {max(3, chg // 2)}, no, 0, 0, melee, melee_simple, slashing, sword, 25, 1",
                    "halberd": f"{max(7, atk - 1)}, {max(3, chg // 2)}, no, 0, 0, melee, melee_simple, piercing, spear, 25, 1",
                    "mace": f"{max(7, atk - 1)}, {max(2, chg // 2)}, no, 0, 0, melee, melee_simple, blunt, mace, 25, 1",
                    "longbow": f"{max(6, atk - 2)}, 2, arrow, 160, 30, missile, missile_mechanical, piercing, none, 25, 1",
                    "crossbow": f"{max(7, atk - 1)}, 2, bolt, 140, 28, missile, missile_mechanical, piercing, none, 25, 1",
                    "arquebus": f"{max(8, atk)}, 2, arquebus_bullet, 110, 25, missile, missile_gunpowder, piercing, none, 25, 1",
                }
                d_pri = dw_map.get(dw_key, dw_map["sword"])
                unit_doc["can_dismount"] = True
                unit_doc["dismount_model"] = dismount_model
                unit_doc["dismount_stat_pri"] = d_pri
            edu_units.append(unit_doc)

        export_mode = str(payload.get("export_mode") or "legacy_edu").strip().lower()
        mod_spec: dict[str, Any] = {
            "schema_version": "m2ex.mod_spec.v1",
            "mod_id": safe_name,
            "mod_name": safe_name,
            "target_faction": faction,
            "export_mode": export_mode,
            "edu": {"units": edu_units if export_mode == "m2ex_squirrel" else (base_edu_units + edu_units)},
        }
        if export_mode == "m2ex_squirrel":
            mod_spec["custom_units"] = edu_units

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            tmp_cfg = FactoryConfig.default(dev_root=tmp_path / "_cfg")
            tmp_cfg.ensure_dirs()
            compile_mod_from_spec_json(tmp_cfg, mod_spec, tmp_path, check_lint=False)

            # Generate procedural RGBA TGA unit card + unit_info card per custom unit
            art_files = _generate_procedural_unit_cards(edu_units, default_faction=faction)

            export_recipe_bundle(
                None,
                mod_spec,
                tmp_path,
                art_files=art_files,
                extra_vanilla_assets=extra_vanilla_assets,
                mesh_syntheses=mesh_syntheses,
                include_runner=True,
                include_installer=True,
            )
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for p in sorted(tmp_path.rglob("*")):
                    if p.is_file() and "_cfg" not in p.parts:
                        zf.write(p, p.relative_to(tmp_path).as_posix())
            buf.seek(0)
            return Response(
                content=buf.getvalue(),
                media_type="application/zip",
                headers={"Content-Disposition": f'attachment; filename="{safe_name}.zip"'},
            )

    def _generate_procedural_unit_cards(
        units: list[dict[str, Any]],
        default_faction: str = "england",
    ) -> dict[str, bytes]:
        """Generate deterministic RGBA TGA unit + unit_info cards for custom EDU units."""
        art_files: dict[str, bytes] = {}
        if not units:
            return art_files
        try:
            import hashlib
            import io
            from PIL import Image, ImageDraw

            for udoc in units:
                udict = str(udoc.get("dictionary") or "").strip()
                if not udict:
                    continue
                owners = [
                    str(f).strip() for f in (udoc.get("ownership") or []) if str(f).strip()
                ] or [str(udoc.get("faction") or default_faction).strip() or default_faction]
                for fac in owners:
                    seed = hashlib.sha256(
                        f"{fac}:{udict}:{udoc.get('soldier_model')}:{udoc.get('mount')}".encode("utf-8")
                    ).digest()
                    bg = (40 + seed[0] % 120, 30 + seed[1] % 90, 35 + seed[2] % 110, 255)
                    accent = (180 + seed[3] % 70, 120 + seed[4] % 110, 40 + seed[5] % 100, 255)
                    for rel, sz in (
                        (f"data/ui/units/{fac}/#{udict}.tga", (48, 64)),
                        (f"data/ui/unit_info/{fac}/{udict}_info.tga", (160, 210)),
                    ):
                        im = Image.new("RGBA", sz, bg)
                        dr = ImageDraw.Draw(im)
                        w_px, h_px = sz
                        dr.rectangle([2, 2, w_px - 3, h_px - 3], outline=accent, width=max(2, w_px // 24))
                        dr.polygon(
                            [
                                (w_px // 2, h_px // 5),
                                (w_px * 3 // 4, h_px // 2),
                                (w_px // 2, h_px * 4 // 5),
                                (w_px // 4, h_px // 2),
                            ],
                            fill=accent,
                        )
                        if udoc.get("mount"):
                            dr.rectangle([4, h_px - max(8, h_px // 8), w_px - 5, h_px - 4], fill=(220, 180, 70, 255))
                        tga_buf = io.BytesIO()
                        im.save(tga_buf, format="TGA")
                        art_files[rel] = tga_buf.getvalue()
        except Exception:
            pass
        return art_files

    def _prefer_vanilla_unit_cards(
        units: list[dict[str, Any]],
        mod_root: Path,
        art_files: dict[str, bytes],
        default_faction: str = "england",
    ) -> None:
        """Replace synthetic diamond placeholder cards with matching real vanilla TGAs when available."""
        for udoc in units:
            udict = str(udoc.get("dictionary") or "").strip()
            if not udict:
                continue
            owners = [
                str(f).strip() for f in (udoc.get("ownership") or []) if str(f).strip()
            ] or [str(udoc.get("faction") or default_faction).strip() or default_faction]
            soldier = str(udoc.get("soldier_model") or "").strip().lower()
            uclass = str(udoc.get("class") or "").strip().lower()
            ucat = str(udoc.get("category") or "").strip().lower()
            name_l = f"{udict} {udoc.get('type') or ''} {soldier}".lower()

            candidates: list[str] = []
            if udoc.get("card_source"):
                candidates.append(str(udoc["card_source"]).strip())
            if soldier:
                candidates.append(soldier)
            if "arquebus" in name_l or "musket" in name_l:
                candidates.extend(["arquebusiers", "hand_gunners"])
            if "grenadier" in name_l:
                candidates.extend(["hand_gunners", "arquebusiers"])
            if "cuirassier" in name_l or "reiter" in name_l or "pistol" in name_l:
                candidates.extend(["reiters", "feudal_knights"])
            if "teutonic" in name_l and "sergeant" in name_l:
                candidates.extend(["armored_sergeants", "teutonic_knights"])
            elif "sergeant" in name_l:
                candidates.extend(["armored_sergeants", "sergeant_spearmen"])
            if "spear" in name_l or uclass == "spearmen":
                candidates.extend(["sergeant_spearmen", "spear_militia", "peasant_spearmen"])
            if ucat == "cavalry" or udoc.get("mount"):
                candidates.extend(["reiters", "feudal_knights", "mounted_sergeants"])
            elif uclass == "missile":
                candidates.extend(["arquebusiers", "crossbow_militia", "peasant_archers"])
            else:
                candidates.extend(["armored_sergeants", "sergeant_spearmen", "dismounted_feudal_knights"])

            for fac in owners:
                units_dir = mod_root / "data" / "ui" / "units" / fac
                info_dir = mod_root / "data" / "ui" / "unit_info" / fac
                chosen_base: str | None = None
                for cand in candidates:
                    if (units_dir / f"#{cand}.tga").is_file() and (info_dir / f"{cand}_info.tga").is_file():
                        chosen_base = cand
                        break
                if chosen_base is None and units_dir.is_dir():
                    for cand in candidates:
                        if (units_dir / f"#{cand}.tga").is_file():
                            chosen_base = cand
                            break
                if chosen_base:
                    u_src = units_dir / f"#{chosen_base}.tga"
                    if u_src.is_file():
                        art_files[f"data/ui/units/{fac}/#{udict}.tga"] = u_src.read_bytes()
                    i_src = info_dir / f"{chosen_base}_info.tga"
                    if i_src.is_file():
                        art_files[f"data/ui/unit_info/{fac}/{udict}_info.tga"] = i_src.read_bytes()

    @app.post("/api/mod/seed-features")
    def api_mod_seed_features(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.feature_preset_builder import seed_feature_defaults_from_base

        base_mod_id = str(payload.get("base_mod_id") or "vanilla@m2tw").strip()
        features = dict(payload.get("features") or {})
        seeded = seed_feature_defaults_from_base(_cfg(), base_mod_id, features)
        return {"ok": True, "spec": seeded}

    @app.post("/api/mod/validate-spec")
    def api_mod_validate_spec(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.feature_preset_builder import validate_enabled_features
        from orchestrator.mod_exporter import verify_edu_modeldb_refs

        errs = validate_enabled_features(payload)
        ref_rep = verify_edu_modeldb_refs(payload, Path("."))
        if not ref_rep.get("ok", True):
            errs.extend(ref_rep.get("errors") or [])
        return {"ok": len(errs) == 0, "errors": errs}

    @app.get("/api/mod/sample-spec")
    def api_mod_sample_spec(name: str = "teutonic_prussia_exp") -> dict[str, Any]:
        import json as _json
        import re as _re
        safe = _re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("_") or "teutonic_prussia_exp"
        sample_path = Path("exports") / f"{safe}.json"
        if sample_path.is_file():
            return {"ok": True, "spec": _json.loads(sample_path.read_text(encoding="utf-8"))}
        return {
            "ok": True,
            "spec": {
                "schema_version": "m2ex.mod_spec.v1",
                "mod_id": "m2ex_sample_mod",
                "base_mod_id": "vanilla@m2tw",
                "export_mode": "m2ex_squirrel",
                "features": {"hoi_logistics_refit": True, "aor_ethnicity": True, "vassal_tribute_rebellion": True},
                "descr_ex": {"max_factions": 35, "unit_replenish_rate": 15.0, "unit_replenish_cost": 0.5, "siege_surrender": True},
            },
        }

    @app.post("/api/mod/compile-spec-zip")
    def api_mod_compile_spec_zip(payload: dict[str, Any]) -> Response:
        import io
        import re
        import tempfile
        import zipfile
        from orchestrator.mod_exporter import compile_mod_from_spec_json
        from orchestrator.recipe_builder import export_recipe_bundle

        spec = dict(payload)
        spec.setdefault("schema_version", "m2ex.mod_spec.v1")
        spec.setdefault("export_mode", "m2ex_squirrel")
        raw_name = str(spec.get("mod_id") or spec.get("mod_name") or "m2ex_custom_mod")
        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", raw_name).strip("_") or "m2ex_custom_mod"
        spec["mod_id"] = safe_name

        custom_units = list(spec.get("custom_units") or [])
        edu_units = list((spec.get("edu") or {}).get("units") or [])
        seen_dicts: set[str] = set()
        card_units: list[dict[str, Any]] = []
        for udoc in custom_units + edu_units:
            udict = str(udoc.get("dictionary") or "").strip()
            if udict and udict not in seen_dicts:
                seen_dicts.add(udict)
                card_units.append(udoc)
        art_files = _generate_procedural_unit_cards(
            card_units,
            default_faction=str(spec.get("default_faction") or "england"),
        )
        extra_vanilla_assets = list(spec.get("extra_vanilla_assets") or [])
        mesh_syntheses = list(spec.get("mesh_syntheses") or [])

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            try:
                compile_mod_from_spec_json(_cfg(), spec, tmp_path, check_lint=True)
            except ValueError as exc:
                raise HTTPException(status_code=422, detail=str(exc)) from exc
            _prefer_vanilla_unit_cards(
                card_units,
                tmp_path,
                art_files,
                default_faction=str(spec.get("default_faction") or "england"),
            )
            export_recipe_bundle(
                None,
                spec,
                tmp_path,
                art_files=art_files,
                extra_vanilla_assets=extra_vanilla_assets,
                mesh_syntheses=mesh_syntheses,
                include_runner=True,
                include_installer=True,
            )
            for rel_path, raw_bytes in art_files.items():
                direct_path = tmp_path / rel_path
                if not direct_path.exists():
                    direct_path.parent.mkdir(parents=True, exist_ok=True)
                    direct_path.write_bytes(raw_bytes)
            from orchestrator.acceptance_trace import generate_acceptance_test_plan
            plan_rep = generate_acceptance_test_plan(spec)
            (tmp_path / "TEST_PLAN.md").write_text(plan_rep["markdown"], encoding="utf-8")
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for p in sorted(tmp_path.rglob("*")):
                    if p.is_file():
                        zf.write(p, p.relative_to(tmp_path).as_posix())
            buf.seek(0)
            return Response(
                content=buf.getvalue(),
                media_type="application/zip",
                headers={"Content-Disposition": f'attachment; filename="{safe_name}.zip"'},
            )

    @app.get("/tree-blueprint", response_class=HTMLResponse)
    def tree_blueprint_page() -> HTMLResponse:
        p = Path(__file__).parent / "static" / "tree_blueprint.html"
        if not p.is_file():
            raise HTTPException(status_code=404, detail="tree_blueprint.html not found")
        return HTMLResponse(p.read_text(encoding="utf-8"))

    @app.post("/api/factory/upload-chunk")
    def api_factory_upload_chunk(payload: dict[str, Any]) -> dict[str, Any]:
        """Receive a batch of base64-encoded files from browser folder/zip picker."""
        import base64

        cfg = _cfg()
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

    @app.post("/api/factory/upload-commit")
    def api_factory_upload_commit(payload: dict[str, Any]) -> dict[str, Any]:
        """Finalize a browser upload session: ingest vanilla+DLCs or a single mod/art pack."""
        import shutil
        import zipfile

        cfg = _cfg()
        sid = re.sub(r"[^A-Za-z0-9_-]+", "_", str(payload.get("session_id") or "")).strip("_")
        stage_root = (cfg.inbox_dir / "_browser_upload" / sid).resolve()
        if not sid or not stage_root.is_dir():
            raise HTTPException(status_code=404, detail="upload session not found")

        # Unwrap single top-level directory from webkitdirectory (e.g. "Medieval II Total War/data/...")
        top_dirs = [p for p in stage_root.iterdir() if p.is_dir()]
        top_files = [p for p in stage_root.iterdir() if p.is_file()]
        scan_root = top_dirs[0] if (len(top_dirs) == 1 and not top_files) else stage_root

        def _do_ingest(src: Path, mid: str, tier: str) -> dict[str, Any]:
            m_name, m_ver = mid.split("@", 1) if "@" in mid else (mid, "local")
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
            return {"mod_id": mid, "status": "ingested", "files": rep_d.get("total_files", 0)}

        results: list[dict[str, Any]] = []
        try:
            if payload.get("auto_detect_dlc"):
                if (scan_root / "data").is_dir():
                    results.append(_do_ingest(scan_root, "vanilla@m2tw", "vanilla"))
                mods_dir = scan_root / "mods"
                if mods_dir.is_dir():
                    for sub in sorted(mods_dir.iterdir()):
                        if sub.is_dir() and (sub / "data").is_dir():
                            mid = f"kingdoms_{sub.name}@official" if sub.name in {"americas", "british_isles", "crusades", "teutonic"} else f"{sub.name}@local"
                            results.append(_do_ingest(sub, mid, "dlc" if "@official" in mid else "mod"))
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
                results.append(_do_ingest(target_src, mod_id, tier))
        finally:
            shutil.rmtree(stage_root, ignore_errors=True)

        return {"ok": True, "ingested": results}

    @app.get("/api/vault/preview-tga")
    def api_vault_preview_tga(rel_path: str, mod_id: str = Query("vanilla@m2tw")) -> Response:
        """Render a .tga asset from the vault (index JSON or factory.db) as PNG for browser UI preview."""
        from PIL import Image
        from m2tw_indexer import db as fdb
        from orchestrator.mod_exporter import _read_vault_bytes

        cfg = _cfg()
        norm = rel_path.replace("\\", "/").lstrip("/").lower()
        if not norm:
            raise HTTPException(status_code=400, detail="rel_path is required")

        # 1) Try mod index JSON (media_objects_dir / data_objects_dir) — primary source for vanilla@m2tw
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

        # 2) Fallback: factory.db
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

    @app.post("/api/factory/initialize")
    def api_factory_initialize(payload: dict[str, Any] | None = None) -> dict[str, Any]:
        """Scan M2TW root for vanilla + DLC packs, ingest into vault, and auto-fetch M2EX."""
        from orchestrator.m2ex_release import fetch_m2ex_release, find_local_m2ex_exe

        body = payload or {}
        cfg = _cfg()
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
                m_name, m_ver = mod_id.split("@", 1) if "@" in mod_id else (mod_id, "local")
                rep = ingest_mod(
                    source_dir=src_dir,
                    mod_name=m_name,
                    version=m_ver,
                    config=cfg,
                    commit=True,
                    official_base=(tier in {"vanilla", "dlc"}),
                    workers=cfg.workers,
                )
                rep_d = rep.to_dict() if hasattr(rep, "to_dict") else dict(rep)
                ingested.append({"mod_id": mod_id, "status": "ingested", "files": rep_d.get("total_files", 0)})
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

    @app.get("/api/system/runtime-and-updates")
    def api_system_runtime_and_updates() -> dict[str, Any]:
        """Detect Docker vs raw repo runtime and check GitHub for asset vs core code updates."""
        from orchestrator.updater import check_github_updates

        return check_github_updates(_cfg().factory_root)

    @app.post("/api/system/apply-update")
    def api_system_apply_update() -> dict[str, Any]:
        """Apply safe online update (blocks core-code updates inside Docker with rebuild prompt)."""
        from orchestrator.updater import apply_hot_update

        return apply_hot_update(_cfg().factory_root)

    @app.post("/api/project-db/init")
    def api_project_db_init(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.project_db import init_project_db

        cfg = _cfg()
        mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "custom_project")).strip("_") or "custom_project"
        base_mod_id = str(payload.get("base_mod_id") or "vanilla@m2tw").strip()
        db_file = cfg.projects_dir / mod_id / "project.db"
        return init_project_db(cfg, db_file, mod_id=mod_id, base_mod_id=base_mod_id)

    @app.get("/api/project-db/list")
    def api_project_db_list() -> dict[str, Any]:
        cfg = _cfg()
        items: list[dict[str, Any]] = []
        if cfg.projects_dir.is_dir():
            for p in sorted(cfg.projects_dir.iterdir()):
                db_f = p / "project.db"
                if p.is_dir() and db_f.is_file():
                    items.append({"mod_id": p.name, "db_path": str(db_f)})
        return {"ok": True, "projects": items}

    @app.post("/api/project-db/diff")
    def api_project_db_diff(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.project_db import diff_fragment_against_db

        cfg = _cfg()
        mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "custom_project")).strip("_") or "custom_project"
        fragment = payload.get("fragment")
        if not isinstance(fragment, dict):
            raise HTTPException(status_code=400, detail="fragment must be a JSON object")
        db_file = cfg.projects_dir / mod_id / "project.db"
        if not db_file.is_file():
            raise HTTPException(status_code=404, detail=f"project.db not found for {mod_id}")
        return diff_fragment_against_db(db_file, fragment)

    @app.post("/api/project-db/merge")
    def api_project_db_merge(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.project_db import merge_fragment_into_db

        cfg = _cfg()
        mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "custom_project")).strip("_") or "custom_project"
        fragment = payload.get("fragment")
        if not isinstance(fragment, dict):
            raise HTTPException(status_code=400, detail="fragment must be a JSON object")
        source_name = str(payload.get("source_name") or "manual_import.json").strip() or "manual_import.json"
        db_file = cfg.projects_dir / mod_id / "project.db"
        if not db_file.is_file():
            from orchestrator.project_db import init_project_db
            init_project_db(cfg, db_file, mod_id=mod_id, base_mod_id=str(fragment.get("base_mod_id") or "vanilla@m2tw"))
        return merge_fragment_into_db(db_file, fragment, source_name=source_name)

    @app.get("/api/project-db/changelog")
    def api_project_db_changelog(mod_id: str, limit: int = 50) -> dict[str, Any]:
        from orchestrator.project_db import get_project_changelog

        cfg = _cfg()
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", mod_id).strip("_") or "custom_project"
        db_file = cfg.projects_dir / safe / "project.db"
        if not db_file.is_file():
            raise HTTPException(status_code=404, detail=f"project.db not found for {safe}")
        return {"ok": True, "mod_id": safe, "entries": get_project_changelog(db_file, limit=limit)}

    @app.get("/api/project-db/bom")
    def api_project_db_bom(mod_id: str) -> dict[str, Any]:
        from orchestrator.project_db import get_bom_manifest

        cfg = _cfg()
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", mod_id).strip("_") or "custom_project"
        db_file = cfg.projects_dir / safe / "project.db"
        if not db_file.is_file():
            raise HTTPException(status_code=404, detail=f"project.db not found for {safe}")
        return {"ok": True, "mod_id": safe, "bom": get_bom_manifest(db_file)}

    @app.get("/api/project-db/tree")
    def api_project_db_get_tree(mod_id: str) -> dict[str, Any]:
        from orchestrator.project_db import load_tree_state

        cfg = _cfg()
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", mod_id).strip("_") or "custom_project"
        db_file = cfg.projects_dir / safe / "project.db"
        if not db_file.is_file():
            raise HTTPException(status_code=404, detail=f"project.db not found for {safe}")
        return load_tree_state(db_file)

    @app.post("/api/project-db/tree")
    def api_project_db_save_tree(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.project_db import save_tree_state

        cfg = _cfg()
        mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "")).strip("_")
        tree_state = payload.get("tree_state")
        if not mod_id or not isinstance(tree_state, dict):
            raise HTTPException(status_code=400, detail="mod_id and tree_state dict are required")
        db_file = cfg.projects_dir / mod_id / "project.db"
        if not db_file.is_file():
            raise HTTPException(status_code=404, detail=f"project.db not found for {mod_id}")
        return save_tree_state(db_file, tree_state)

    @app.get("/api/project-db/export")
    def api_project_db_export(mod_id: str, section: str = "") -> dict[str, Any]:
        from orchestrator.project_db import export_full_spec_json, export_section_json

        cfg = _cfg()
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", mod_id).strip("_") or "custom_project"
        db_file = cfg.projects_dir / safe / "project.db"
        if not db_file.is_file():
            raise HTTPException(status_code=404, detail=f"project.db not found for {safe}")
        if section:
            return {"ok": True, "section": section, "data": export_section_json(db_file, section)}
        return {"ok": True, "spec": export_full_spec_json(db_file)}

    @app.post("/api/project-db/check-assets")
    def api_project_db_check_assets(payload: dict[str, Any]) -> dict[str, Any]:
        from orchestrator.project_db import audit_missing_sha256

        cfg = _cfg()
        if isinstance(payload.get("spec"), dict):
            return audit_missing_sha256(cfg, payload["spec"])
        mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "")).strip("_")
        db_file = cfg.projects_dir / mod_id / "project.db"
        if not mod_id or not db_file.is_file():
            raise HTTPException(status_code=404, detail="Provide spec or valid mod_id")
        return audit_missing_sha256(cfg, db_file)

    @app.post("/api/acceptance/test-plan")
    def api_acceptance_test_plan(payload: dict[str, Any]) -> dict[str, Any]:
        """Generate a mod-specific in-game acceptance test plan from spec or project_db."""
        from orchestrator.acceptance_trace import generate_acceptance_test_plan
        from orchestrator.project_db import export_full_spec_json

        spec = payload.get("spec")
        if not isinstance(spec, dict):
            mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "")).strip("_")
            db_file = _cfg().projects_dir / mod_id / "project.db"
            if mod_id and db_file.is_file():
                spec = export_full_spec_json(db_file)
            else:
                spec = payload
        return generate_acceptance_test_plan(spec)

    @app.post("/api/acceptance/trace-log")
    def api_acceptance_trace_log(payload: dict[str, Any]) -> dict[str, Any]:
        """Trace and verify a submitted system.log.txt against the mod's acceptance plan."""
        from orchestrator.acceptance_trace import analyze_system_log
        from orchestrator.project_db import export_full_spec_json

        log_text = str(payload.get("log_text") or "")
        if not log_text.strip():
            raise HTTPException(status_code=400, detail="log_text is required")
        spec = payload.get("spec")
        if not isinstance(spec, dict):
            mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "")).strip("_")
            db_file = _cfg().projects_dir / mod_id / "project.db"
            if mod_id and db_file.is_file():
                spec = export_full_spec_json(db_file)
        return analyze_system_log(log_text, spec)

    @app.post("/api/project-db/compile-zip")
    def api_project_db_compile_zip(payload: dict[str, Any]) -> Response:
        from orchestrator.project_db import export_full_spec_json

        cfg = _cfg()
        mod_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(payload.get("mod_id") or "")).strip("_")
        db_file = cfg.projects_dir / mod_id / "project.db"
        if not mod_id or not db_file.is_file():
            raise HTTPException(status_code=404, detail=f"project.db not found for {mod_id}")
        spec = export_full_spec_json(db_file)
        return api_mod_compile_spec_zip(spec)

    from .buildings_api import router as buildings_router
    from .campaign_api import router as campaign_router
    from .cook_api import router as cook_router
    from .emblem_api import router as emblem_router
    from .voice_api import router as voice_router
    from .auth import auth_router, cas_router
    app.include_router(buildings_router)
    app.include_router(campaign_router)
    app.include_router(cook_router)
    app.include_router(emblem_router)
    app.include_router(voice_router)
    app.include_router(auth_router)
    app.include_router(cas_router)

    return app
