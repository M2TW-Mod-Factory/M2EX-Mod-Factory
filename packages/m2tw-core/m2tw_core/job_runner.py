"""Non-blocking async subprocess and background job runner for FastAPI & CLI."""

from __future__ import annotations

import asyncio
import os
import subprocess
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

JOB_STATUS_PENDING = "pending"
JOB_STATUS_RUNNING = "running"
JOB_STATUS_COMPLETED = "completed"
JOB_STATUS_FAILED = "failed"
JOB_STATUS_CANCELLED = "cancelled"


@dataclass
class JobRecord:
    """Tracked state and output for an asynchronous job."""

    job_id: str
    name: str
    command: list[str]
    status: str = JOB_STATUS_PENDING
    created_at: float = field(default_factory=time.time)
    started_at: float | None = None
    finished_at: float | None = None
    returncode: int | None = None
    stdout: str = ""
    stderr: str = ""
    error: str | None = None
    progress: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "job_id": self.job_id,
            "name": self.name,
            "command": list(self.command),
            "status": self.status,
            "created_at": self.created_at,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "returncode": self.returncode,
            "stdout": self.stdout,
            "stderr": self.stderr,
            "error": self.error,
            "progress": self.progress,
            "metadata": dict(self.metadata),
        }


class SubprocessJobRunner:
    """Manages async subprocess (and offloaded callable) jobs without blocking event loops."""

    def __init__(self, *, max_concurrent: int = 4, max_history: int = 100) -> None:
        if max_concurrent < 1:
            raise ValueError("max_concurrent must be >= 1")
        if max_history < 1:
            raise ValueError("max_history must be >= 1")
        self._max_concurrent = max_concurrent
        self._max_history = max_history
        self._semaphore: asyncio.Semaphore | None = None
        self._semaphore_loop: asyncio.AbstractEventLoop | None = None
        self._jobs: dict[str, JobRecord] = {}
        self._tasks: dict[str, asyncio.Task[None]] = {}
        self._procs: dict[str, asyncio.subprocess.Process] = {}

    def _get_semaphore(self) -> asyncio.Semaphore:
        loop = asyncio.get_running_loop()
        if self._semaphore is None or self._semaphore_loop is not loop:
            self._semaphore = asyncio.Semaphore(self._max_concurrent)
            self._semaphore_loop = loop
        return self._semaphore

    def _prune_history(self) -> None:
        if len(self._jobs) <= self._max_history:
            return
        finished = [
            j for j in self._jobs.values()
            if j.status in {JOB_STATUS_COMPLETED, JOB_STATUS_FAILED, JOB_STATUS_CANCELLED}
        ]
        finished.sort(key=lambda j: j.created_at)
        while len(self._jobs) > self._max_history and finished:
            victim = finished.pop(0)
            self._jobs.pop(victim.job_id, None)

    def get(self, job_id: str) -> JobRecord | None:
        return self._jobs.get(job_id)

    def list_jobs(self, *, status: str | None = None, limit: int = 50) -> list[JobRecord]:
        items = list(self._jobs.values())
        if status is not None:
            items = [j for j in items if j.status == status]
        items.sort(key=lambda j: j.created_at, reverse=True)
        return items[: max(1, limit)]

    async def submit(
        self,
        name: str,
        command: Sequence[str],
        *,
        cwd: Path | str | None = None,
        env: Mapping[str, str] | None = None,
        timeout: float | None = None,
        stdin_text: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> JobRecord:
        """Schedule an async subprocess job and return its initial JobRecord immediately."""
        cmd_list = [str(c) for c in command]
        if not cmd_list:
            raise ValueError("command must not be empty")

        job_id = uuid.uuid4().hex[:12]
        rec = JobRecord(
            job_id=job_id,
            name=name,
            command=cmd_list,
            status=JOB_STATUS_PENDING,
            metadata=dict(metadata or {}),
        )
        self._jobs[job_id] = rec
        self._prune_history()

        task = asyncio.create_task(
            self._run_subprocess(
                rec,
                cwd=str(cwd) if cwd is not None else None,
                env=dict(env) if env is not None else None,
                timeout=timeout,
                stdin_text=stdin_text,
            )
        )
        self._tasks[job_id] = task
        return rec

    async def submit_callable(
        self,
        name: str,
        fn: Callable[..., Any],
        *args: Any,
        metadata: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> JobRecord:
        """Run a blocking Python callable in a worker thread without blocking the event loop."""
        job_id = uuid.uuid4().hex[:12]
        rec = JobRecord(
            job_id=job_id,
            name=name,
            command=[f"callable:{getattr(fn, '__name__', 'fn')}"],
            status=JOB_STATUS_PENDING,
            metadata=dict(metadata or {}),
        )
        self._jobs[job_id] = rec
        self._prune_history()

        async def _runner() -> None:
            sem = self._get_semaphore()
            try:
                async with sem:
                    if rec.status == JOB_STATUS_CANCELLED:
                        return
                    rec.status = JOB_STATUS_RUNNING
                    rec.started_at = time.time()
                    result = await asyncio.to_thread(fn, *args, **kwargs)
                    if isinstance(result, dict):
                        rec.metadata["result"] = result
                    rec.returncode = 0
                    rec.progress = 1.0
                    rec.status = JOB_STATUS_COMPLETED
            except asyncio.CancelledError:
                rec.status = JOB_STATUS_CANCELLED
                rec.error = "cancelled"
            except Exception as exc:  # noqa: BLE001
                rec.status = JOB_STATUS_FAILED
                rec.returncode = 1
                rec.error = str(exc)
            finally:
                rec.finished_at = time.time()
                self._tasks.pop(job_id, None)

        self._tasks[job_id] = asyncio.create_task(_runner())
        return rec

    async def _run_subprocess(
        self,
        rec: JobRecord,
        *,
        cwd: str | None,
        env: dict[str, str] | None,
        timeout: float | None,
        stdin_text: str | None,
    ) -> None:
        sem = self._get_semaphore()
        proc_env = None
        if env is not None:
            proc_env = os.environ.copy()
            proc_env.update(env)

        stdin_bytes = stdin_text.encode("utf-8") if stdin_text is not None else None
        stdin_pipe = asyncio.subprocess.PIPE if stdin_bytes is not None else None

        try:
            async with sem:
                if rec.status == JOB_STATUS_CANCELLED:
                    return
                rec.status = JOB_STATUS_RUNNING
                rec.started_at = time.time()

                try:
                    proc = await asyncio.create_subprocess_exec(
                        *rec.command,
                        stdin=stdin_pipe,
                        stdout=asyncio.subprocess.PIPE,
                        stderr=asyncio.subprocess.PIPE,
                        cwd=cwd,
                        env=proc_env,
                    )
                except NotImplementedError:
                    # Fallback for Windows SelectorEventLoop where create_subprocess_exec is unsupported
                    completed = await asyncio.to_thread(
                        subprocess.run,
                        rec.command,
                        input=stdin_bytes,
                        capture_output=True,
                        cwd=cwd,
                        env=proc_env,
                        timeout=timeout,
                        check=False,
                    )
                    rec.stdout = completed.stdout.decode("utf-8", errors="replace")
                    rec.stderr = completed.stderr.decode("utf-8", errors="replace")
                    rec.returncode = completed.returncode
                    rec.progress = 1.0
                    rec.status = JOB_STATUS_COMPLETED if completed.returncode == 0 else JOB_STATUS_FAILED
                    if completed.returncode != 0:
                        rec.error = f"Process exited with code {completed.returncode}"
                    return

                self._procs[rec.job_id] = proc
                try:
                    comm = proc.communicate(input=stdin_bytes)
                    stdout_b, stderr_b = await (
                        asyncio.wait_for(comm, timeout=timeout) if timeout is not None else comm
                    )
                    rec.stdout = stdout_b.decode("utf-8", errors="replace")
                    rec.stderr = stderr_b.decode("utf-8", errors="replace")
                    rec.returncode = proc.returncode
                    rec.progress = 1.0
                    if rec.status != JOB_STATUS_CANCELLED:
                        rec.status = JOB_STATUS_COMPLETED if proc.returncode == 0 else JOB_STATUS_FAILED
                        if proc.returncode != 0:
                            rec.error = f"Process exited with code {proc.returncode}"
                except asyncio.TimeoutError:
                    await self._terminate_proc(proc)
                    rec.status = JOB_STATUS_FAILED
                    rec.returncode = -1
                    rec.error = f"Timed out after {timeout}s"
        except asyncio.CancelledError:
            proc = self._procs.get(rec.job_id)
            if proc is not None:
                await self._terminate_proc(proc)
            rec.status = JOB_STATUS_CANCELLED
            rec.error = "cancelled"
        except Exception as exc:  # noqa: BLE001
            rec.status = JOB_STATUS_FAILED
            rec.returncode = -1
            rec.error = str(exc)
        finally:
            rec.finished_at = time.time()
            self._procs.pop(rec.job_id, None)
            self._tasks.pop(rec.job_id, None)

    @staticmethod
    async def _terminate_proc(proc: asyncio.subprocess.Process) -> None:
        if proc.returncode is not None:
            return
        try:
            proc.terminate()
            await asyncio.wait_for(proc.wait(), timeout=2.0)
        except Exception:  # noqa: BLE001
            try:
                proc.kill()
                await proc.wait()
            except Exception:  # noqa: BLE001
                pass

    async def wait(self, job_id: str, *, timeout: float | None = None) -> JobRecord:
        rec = self._jobs.get(job_id)
        if rec is None:
            raise KeyError(f"Unknown job_id: {job_id}")
        task = self._tasks.get(job_id)
        if task is not None:
            if timeout is not None:
                await asyncio.wait_for(asyncio.shield(task), timeout=timeout)
            else:
                await task
        return rec

    async def cancel(self, job_id: str) -> bool:
        rec = self._jobs.get(job_id)
        if rec is None:
            return False
        if rec.status in {JOB_STATUS_COMPLETED, JOB_STATUS_FAILED, JOB_STATUS_CANCELLED}:
            return False
        rec.status = JOB_STATUS_CANCELLED
        proc = self._procs.get(job_id)
        if proc is not None and proc.returncode is None:
            try:
                proc.kill()
            except Exception:  # noqa: BLE001
                pass
        task = self._tasks.get(job_id)
        if task is not None and not task.done():
            task.cancel()
            try:
                await asyncio.wait_for(task, timeout=2.0)
            except (asyncio.CancelledError, asyncio.TimeoutError):
                pass
        return True

    async def shutdown(self, *, cancel_running: bool = True) -> None:
        if cancel_running:
            for job_id in list(self._tasks.keys()):
                await self.cancel(job_id)
        else:
            tasks = list(self._tasks.values())
            if tasks:
                await asyncio.gather(*tasks, return_exceptions=True)


__all__ = [
    "JOB_STATUS_CANCELLED",
    "JOB_STATUS_COMPLETED",
    "JOB_STATUS_FAILED",
    "JOB_STATUS_PENDING",
    "JOB_STATUS_RUNNING",
    "JobRecord",
    "SubprocessJobRunner",
]
