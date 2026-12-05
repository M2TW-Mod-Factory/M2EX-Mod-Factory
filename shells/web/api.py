"""FastAPI local & LAN backend serving M2EX-Mod-Factory GUI and JSON APIs (v0.5)."""

from __future__ import annotations

import io
import json
import logging
import os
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
        "/api/mod/debug-json",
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

    from .buildings_api import router as buildings_router
    from .campaign_api import router as campaign_router
    from .emblem_api import router as emblem_router
    from .voice_api import router as voice_router
    from .auth import auth_router, cas_router
    app.include_router(buildings_router)
    app.include_router(campaign_router)
    app.include_router(emblem_router)
    app.include_router(voice_router)
    app.include_router(auth_router)
    app.include_router(cas_router)

    return app
