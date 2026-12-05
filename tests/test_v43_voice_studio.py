"""Unit and integration tests for v4.3 Offline-First AI Voice Studio & SubprocessJobRunner."""

from __future__ import annotations

import asyncio
import base64
import io
import sys
import tempfile
import time
import unittest
import wave
from pathlib import Path
from unittest import mock

import orchestrator  # noqa: F401
from fastapi import FastAPI
try:
    from fastapi.testclient import TestClient
except RuntimeError:
    TestClient = None  # type: ignore[assignment]
from starlette.requests import Request

from m2tw_core.job_runner import (
    JOB_STATUS_CANCELLED,
    JOB_STATUS_COMPLETED,
    JOB_STATUS_FAILED,
    SubprocessJobRunner,
)
from m2tw_indexer.parsers.sounds import parse_sounds_text
from m2tw_studio.voice_studio import (
    ENGINE_PRIORITY,
    VoicePackSpec,
    build_tts_command,
    detect_available_engines,
    generate_voice_pack,
    load_voice_semantics_manifest,
    select_tts_engine,
    synthesize_pcm_wav_bytes,
)
from shells.web.voice_api import (
    VoiceGenerateReq,
    VoicePreviewReq,
    api_voice_engines,
    api_voice_generate,
    api_voice_get_job,
    api_voice_list_jobs,
    api_voice_preview,
    api_voice_semantics,
    router as voice_router,
)


class TestV43SubprocessJobRunner(unittest.IsolatedAsyncioTestCase):
    async def test_submit_wait_and_list_jobs(self) -> None:
        runner = SubprocessJobRunner(max_concurrent=2)
        rec = await runner.submit(
            "echo_ok",
            [sys.executable, "-c", "print('voice-ok')"],
            metadata={"tag": "unit"},
        )
        done = await runner.wait(rec.job_id, timeout=10.0)
        self.assertEqual(done.status, JOB_STATUS_COMPLETED)
        self.assertEqual(done.returncode, 0)
        self.assertIn("voice-ok", done.stdout)
        self.assertEqual(done.progress, 1.0)
        self.assertEqual(runner.get(rec.job_id), done)
        self.assertEqual(len(runner.list_jobs()), 1)

    async def test_failed_subprocess_and_cancel(self) -> None:
        runner = SubprocessJobRunner(max_concurrent=2)
        fail_rec = await runner.submit(
            "fail_cmd",
            [sys.executable, "-c", "import sys; sys.stderr.write('boom'); sys.exit(3)"],
        )
        fail_done = await runner.wait(fail_rec.job_id, timeout=10.0)
        self.assertEqual(fail_done.status, JOB_STATUS_FAILED)
        self.assertEqual(fail_done.returncode, 3)
        self.assertIn("boom", fail_done.stderr)

        slow_rec = await runner.submit(
            "slow_cmd",
            [sys.executable, "-c", "import time; time.sleep(10)"],
        )
        await asyncio.sleep(0.1)
        cancelled = await runner.cancel(slow_rec.job_id)
        self.assertTrue(cancelled)
        self.assertEqual(runner.get(slow_rec.job_id).status, JOB_STATUS_CANCELLED)
        await runner.shutdown()

    async def test_submit_callable_nonblocking(self) -> None:
        runner = SubprocessJobRunner(max_concurrent=2)
        rec = await runner.submit_callable("py_task", lambda x, y: {"sum": x + y}, 19, 23)
        done = await runner.wait(rec.job_id, timeout=5.0)
        self.assertEqual(done.status, JOB_STATUS_COMPLETED)
        self.assertEqual(done.metadata["result"], {"sum": 42})


class TestV43VoiceStudio(unittest.TestCase):
    def test_manifest_loads_136_vocals(self) -> None:
        manifest = load_voice_semantics_manifest()
        self.assertEqual(manifest["vocal_count"], 136)
        self.assertEqual(len(manifest["vocals"]), 136)
        self.assertIn("Unit_Move", manifest["vocals"])

    def test_engine_priority_and_commands(self) -> None:
        self.assertEqual(ENGINE_PRIORITY, ("piper", "kokoro", "edge-tts", "synth"))
        engines = detect_available_engines()
        self.assertEqual([e["id"] for e in engines], list(ENGINE_PRIORITY))
        self.assertTrue(engines[-1]["available"])

        with mock.patch("m2tw_studio.voice_studio.shutil.which", return_value=None), mock.patch(
            "m2tw_studio.voice_studio.importlib.util.find_spec", return_value=None
        ):
            self.assertEqual(select_tts_engine("auto"), "synth")
            self.assertEqual(select_tts_engine("piper", allow_fallback=True), "synth")
            with self.assertRaises(RuntimeError):
                select_tts_engine("piper", allow_fallback=False)

        cmd_piper, stdin_piper = build_tts_command("piper", text="Charge!", output_wav="out.wav", model_path="m.onnx")
        self.assertEqual(cmd_piper[0], "piper")
        self.assertIn("m.onnx", cmd_piper)
        self.assertEqual(stdin_piper, "Charge!")

        cmd_edge, stdin_edge = build_tts_command("edge-tts", text="前進！", output_wav="out.wav", language="zh-TW", pitch=1.2)
        self.assertEqual(cmd_edge[1:3], ["-m", "edge_tts"])
        self.assertIsNone(stdin_edge)

    def test_deterministic_pcm_wav_synthesis(self) -> None:
        w1 = synthesize_pcm_wav_bytes("Charge!", vocal_key="Unit_Attack", gender="male", pitch=1.0)
        w2 = synthesize_pcm_wav_bytes("Charge!", vocal_key="Unit_Attack", gender="male", pitch=1.0)
        w3 = synthesize_pcm_wav_bytes("Charge!", vocal_key="Unit_Attack", gender="female", pitch=1.3)
        self.assertEqual(w1, w2)
        self.assertNotEqual(w1, w3)

        with wave.open(io.BytesIO(w1), "rb") as wf:
            self.assertEqual(wf.getnchannels(), 1)
            self.assertEqual(wf.getsampwidth(), 2)
            self.assertEqual(wf.getframerate(), 22050)
            self.assertGreater(wf.getnframes(), 1000)

    def test_generate_full_136_voice_pack_and_roundtrip_parse(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            spec = VoicePackSpec(
                culture="steppe",
                accent="Mongolian",
                unit_classes=("General",),
                gender="male",
                pitch=0.95,
                language="zh-TW",
                engine="synth",
                variants_per_vocal=1,
            )
            res = generate_voice_pack(spec, td)
            self.assertEqual(res["vocal_count"], 136)
            self.assertEqual(res["wav_count"], 136)
            self.assertEqual(res["engines_used"], ["synth"])

            txt_path = Path(res["txt_path"])
            self.assertTrue(txt_path.is_file())
            parsed = parse_sounds_text(txt_path.read_text(encoding="utf-8"))
            self.assertIn("unit_voice", parsed["banks"])
            self.assertEqual(parsed["banks"]["unit_voice"]["event_count"], 136)
            first_ev = parsed["events"][0]
            self.assertEqual(first_ev["context"]["accent"], "Mongolian")
            self.assertEqual(first_ev["context"]["class"], "General")

            # Verify every referenced WAV exists and is valid RIFF PCM
            for ref in parsed["audio_refs"]:
                wav_file = Path(td) / ref
                self.assertTrue(wav_file.is_file(), f"Missing generated WAV: {wav_file}")
                self.assertTrue(wav_file.read_bytes().startswith(b"RIFF"))


class TestV43VoiceAPIAndUI(unittest.TestCase):
    def setUp(self) -> None:
        self.app = FastAPI()
        self.app.include_router(voice_router)
        self.client = TestClient(self.app) if TestClient is not None else None

    @staticmethod
    def _dummy_request(app: FastAPI) -> Request:
        return Request({"type": "http", "app": app, "headers": [], "query_string": b""})

    def test_voice_api_endpoints_and_async_job(self) -> None:
        route_paths = {getattr(r, "path", "") for r in self.app.routes} | {
            getattr(r, "path", "") for r in voice_router.routes
        }
        self.assertIn("/api/voice/engines", route_paths)
        self.assertIn("/api/voice/semantics", route_paths)
        self.assertIn("/api/voice/preview", route_paths)
        self.assertIn("/api/voice/generate", route_paths)
        self.assertIn("/api/voice/jobs/{job_id}", route_paths)

        if self.client is not None:
            r_eng = self.client.get("/api/voice/engines")
            self.assertEqual(r_eng.status_code, 200)
            self.assertIn("engines", r_eng.json())

            r_sem = self.client.get("/api/voice/semantics?category=siege")
            self.assertEqual(r_sem.status_code, 200)
            d_sem = r_sem.json()
        else:
            self.assertIn("engines", api_voice_engines())
            d_sem = api_voice_semantics(
                self._dummy_request(self.app),
                category="siege",
                tone=None,
                search=None,
            )

        self.assertEqual(d_sem["vocal_count"], 136)
        self.assertGreater(d_sem["filtered_count"], 0)

        prev_req = VoicePreviewReq(
            text="Raise the banners!",
            vocal_key="Unit_Move",
            gender="male",
            pitch=1.1,
            engine="synth",
            return_format="json",
        )
        if self.client is not None:
            r_prev = self.client.post("/api/voice/preview", json=prev_req.model_dump())
            self.assertEqual(r_prev.status_code, 200)
            prev_data = r_prev.json()
        else:
            prev_data = asyncio.run(api_voice_preview(prev_req))

        self.assertEqual(prev_data["engine_used"], "synth")
        raw_wav = base64.b64decode(prev_data["wav_b64"])
        self.assertTrue(raw_wav.startswith(b"RIFF"))

        with tempfile.TemporaryDirectory() as td:
            gen_req = VoiceGenerateReq(
                culture="northern_european",
                accent="English",
                unit_classes=["General", "Heavy"],
                gender="male",
                pitch=1.0,
                language="en",
                engine="synth",
                vocal_keys=["Unit_Move", "Unit_Attack"],
                output_dir=td,
                async_job=True,
            )

            async def _run_async_flow() -> dict:
                res = await api_voice_generate(self._dummy_request(self.app), gen_req)
                jid = res["job"]["job_id"]
                for _ in range(40):
                    st = api_voice_get_job(jid)["job"]
                    if st["status"] in {"completed", "failed"}:
                        return st
                    await asyncio.sleep(0.05)
                return api_voice_get_job(jid)["job"]

            if self.client is not None:
                with self.client as client:
                    r_gen = client.post("/api/voice/generate", json=gen_req.model_dump())
                    self.assertEqual(r_gen.status_code, 200)
                    job_id = r_gen.json()["job"]["job_id"]
                    final_job = None
                    for _ in range(40):
                        rj = client.get(f"/api/voice/jobs/{job_id}")
                        self.assertEqual(rj.status_code, 200)
                        final_job = rj.json()["job"]
                        if final_job["status"] in {"completed", "failed", "cancelled"}:
                            break
                        time.sleep(0.05)
            else:
                final_job = asyncio.run(_run_async_flow())
                self.assertGreaterEqual(api_voice_list_jobs(status=None, limit=10)["count"], 1)

            self.assertIsNotNone(final_job)
            self.assertEqual(final_job["status"], "completed")
            self.assertEqual(final_job["metadata"]["result"]["wav_count"], 4)
            self.assertTrue((Path(td) / "data" / "export_descr_sounds_units_voice.txt").is_file())

    def test_voice_html_exists(self) -> None:
        html_path = Path(__file__).resolve().parent.parent / "shells" / "web" / "static" / "voice.html"
        self.assertTrue(html_path.is_file())
        content = html_path.read_text(encoding="utf-8")
        self.assertIn("/api/voice/director-prompt", content)
        self.assertIn("/api/voice/split-archive", content)


if __name__ == "__main__":
    unittest.main()
