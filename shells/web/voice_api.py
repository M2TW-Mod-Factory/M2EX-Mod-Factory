"""FastAPI router for Offline-First Multi-Language AI Voice Studio."""

from __future__ import annotations

import asyncio
import base64
import os
import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import Response
from pydantic import BaseModel, Field

from m2tw_core.config import FactoryConfig
from m2tw_core.job_runner import SubprocessJobRunner
from m2tw_studio.voice_studio import (
    CULTURE_ACCENT_PRESETS,
    DEFAULT_VOICE_FOLDER,
    VoicePackSpec,
    build_batch_director_prompt,
    detect_available_engines,
    generate_voice_pack,
    list_battlefield_script_presets,
    load_voice_semantics_manifest,
    split_wav_by_silence,
    synthesize_line_to_wav,
)

router = APIRouter(prefix="/api/voice", tags=["voice"])
_job_runner = SubprocessJobRunner(max_concurrent=2, max_history=100)


def get_voice_job_runner() -> SubprocessJobRunner:
    return _job_runner


def _get_cfg(request: Request) -> FactoryConfig:
    cfg_path = getattr(request.app.state, "config_path", None) or os.environ.get("M2EX_CONFIG") or None
    return FactoryConfig.load(cfg_path)


def _manifest_path_for_cfg(cfg: FactoryConfig) -> Path:
    return cfg.data_vault / "manifests" / "voice_semantics.json"


class VoicePreviewReq(BaseModel):
    text: str = Field(..., min_length=1, max_length=500)
    vocal_key: str = "Unit_Move"
    culture: str = "northern_european"
    accent: str = "English"
    gender: str = "male"
    pitch: float = Field(default=1.0, ge=0.5, le=2.0)
    language: str = "en"
    engine: str = "auto"
    return_format: str = "wav"


class VoiceGenerateReq(BaseModel):
    culture: str = "northern_european"
    accent: str = "English"
    unit_classes: list[str] = Field(default_factory=lambda: ["General"])
    gender: str = "male"
    pitch: float = Field(default=1.0, ge=0.5, le=2.0)
    language: str = "en"
    engine: str = "auto"
    vocal_keys: list[str] | None = None
    variants_per_vocal: int = Field(default=1, ge=1, le=4)
    folder_rel: str = DEFAULT_VOICE_FOLDER
    output_dir: str | None = None
    async_job: bool = True
    custom_lines: dict[str, list[str]] = Field(default_factory=dict)


@router.get("/engines")
def api_voice_engines() -> dict[str, Any]:
    return {
        "engines": detect_available_engines(),
        "presets": CULTURE_ACCENT_PRESETS,
    }


@router.get("/semantics")
def api_voice_semantics(
    request: Request,
    category: str | None = Query(None),
    tone: str | None = Query(None),
    search: str | None = Query(None),
) -> dict[str, Any]:
    cfg = _get_cfg(request)
    manifest = load_voice_semantics_manifest(_manifest_path_for_cfg(cfg))
    vocals_map: dict[str, dict[str, Any]] = manifest.get("vocals", {})
    q = (search or "").strip().lower()

    items: list[dict[str, Any]] = []
    for key, entry in vocals_map.items():
        if category and entry.get("category") != category:
            continue
        if tone and entry.get("tone") != tone:
            continue
        if q:
            haystack = " ".join([
                key,
                str(entry.get("semantic_intent", "")),
                " ".join(entry.get("en_templates", [])),
                " ".join(entry.get("zh_tw_templates", [])),
            ]).lower()
            if q not in haystack:
                continue
        items.append(entry)

    return {
        "schema": manifest.get("schema", "m2tw-voice-semantics/v1"),
        "vocal_count": manifest.get("vocal_count", len(vocals_map)),
        "filtered_count": len(items),
        "all_accents": manifest.get("all_accents", []),
        "all_classes": manifest.get("all_classes", []),
        "vocals": items,
    }


@router.post("/preview")
async def api_voice_preview(req: VoicePreviewReq) -> Any:
    def _run_preview() -> tuple[bytes, dict[str, Any]]:
        with tempfile.TemporaryDirectory() as td:
            out_wav = Path(td) / "preview.wav"
            info = synthesize_line_to_wav(
                req.text,
                out_wav,
                vocal_key=req.vocal_key,
                culture=req.culture,
                accent=req.accent,
                gender=req.gender,
                pitch=req.pitch,
                language=req.language,
                engine=req.engine,
            )
            return out_wav.read_bytes(), info

    try:
        wav_bytes, info = await asyncio.to_thread(_run_preview)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    mime = "audio/wav" if wav_bytes[:4] == b"RIFF" else "audio/mpeg"
    if req.return_format.lower() == "json":
        return {
            "engine_used": info["engine_used"],
            "fallback": info["fallback"],
            "mime": mime,
            "bytes": len(wav_bytes),
            "wav_b64": base64.b64encode(wav_bytes).decode("ascii"),
        }
    return Response(content=wav_bytes, media_type=mime)


@router.post("/generate")
async def api_voice_generate(request: Request, req: VoiceGenerateReq) -> dict[str, Any]:
    cfg = _get_cfg(request)
    manifest_path = _manifest_path_for_cfg(cfg)
    out_dir = Path(req.output_dir) if req.output_dir else (cfg.projects_dir / f"voice_{req.accent.lower()}")

    spec = VoicePackSpec(
        culture=req.culture,
        accent=req.accent,
        unit_classes=tuple(req.unit_classes or ["General"]),
        gender=req.gender,
        pitch=req.pitch,
        language=req.language,
        engine=req.engine,
        vocal_keys=tuple(req.vocal_keys) if req.vocal_keys is not None else None,
        variants_per_vocal=req.variants_per_vocal,
        folder_rel=req.folder_rel,
        custom_lines=req.custom_lines,
    )

    if req.async_job:
        rec = await _job_runner.submit_callable(
            f"voice_pack:{req.accent}",
            generate_voice_pack,
            spec,
            out_dir,
            manifest_path=manifest_path,
            metadata={"accent": req.accent, "culture": req.culture, "output_dir": str(out_dir)},
        )
        return {"job": rec.to_dict()}

    try:
        result = await asyncio.to_thread(generate_voice_pack, spec, out_dir, manifest_path=manifest_path)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"result": result}


@router.get("/jobs")
def api_voice_list_jobs(status: str | None = Query(None), limit: int = Query(50, ge=1, le=200)) -> dict[str, Any]:
    jobs = [j.to_dict() for j in _job_runner.list_jobs(status=status, limit=limit)]
    return {"jobs": jobs, "count": len(jobs)}


@router.get("/jobs/{job_id}")
def api_voice_get_job(job_id: str) -> dict[str, Any]:
    rec = _job_runner.get(job_id)
    if rec is None:
        raise HTTPException(status_code=404, detail=f"Job not found: {job_id}")
    return {"job": rec.to_dict()}


@router.post("/jobs/{job_id}/cancel")
async def api_voice_cancel_job(job_id: str) -> dict[str, Any]:
    cancelled = await _job_runner.cancel(job_id)
    rec = _job_runner.get(job_id)
    if rec is None:
        raise HTTPException(status_code=404, detail=f"Job not found: {job_id}")
    return {"cancelled": cancelled, "job": rec.to_dict()}


@router.get("/script-presets")
def api_voice_script_presets() -> dict[str, Any]:
    """List built-in battlefield voice script presets across cultures, languages, and genders."""
    return {"presets": list_battlefield_script_presets()}


@router.post("/director-prompt")
def api_voice_director_prompt(payload: dict[str, Any]) -> dict[str, Any]:
    """Generate a single-shot AI Studio Flash TTS prompt with pauses for batch splitting."""
    lines = payload.get("lines") or [
        "Cavalry to the van, three ranks deep! Lower your lances!",
        "For the King and England! Forward!",
        "Hold the line, men! Steady!",
    ]
    prompt = build_batch_director_prompt(
        list(lines),
        accent=str(payload.get("accent") or "English"),
        role=str(payload.get("role") or "medieval heavy cavalry knight shouting on a battlefield"),
    )
    return {"prompt": prompt, "line_count": len(lines)}


@router.post("/split-archive")
def api_voice_split_archive(payload: dict[str, Any]) -> dict[str, Any]:
    """Split a multi-line 16-bit PCM WAV by silence and archive as M2TW mono WAV clips."""
    raw_b64 = str(payload.get("wav_b64") or "").strip()
    if not raw_b64:
        raise HTTPException(status_code=400, detail="wav_b64 is required")
    try:
        wav_bytes = base64.b64decode(raw_b64)
        res = split_wav_by_silence(
            wav_bytes,
            min_silence_ms=int(payload.get("min_silence_ms") or 450),
            silence_thresh=int(payload.get("silence_thresh") or 450),
            target_rate=int(payload.get("target_rate") or 22050),
            encoding=str(payload.get("encoding") or "pcm16"),
            out_dir=payload.get("out_dir") or None,
            names=payload.get("names") or None,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {
        "sample_rate": res["sample_rate"],
        "encoding": res.get("encoding", "pcm16"),
        "clip_count": res["clip_count"],
        "clips": [
            {
                "index": c["index"],
                "name": c["name"],
                "duration_ms": c["duration_ms"],
                "bytes": c["bytes"],
                "written_path": c["written_path"],
                "wav_b64": base64.b64encode(c["wav_bytes"]).decode("ascii"),
            }
            for c in res["clips"]
        ],
    }
