"""Remote Mod URL Downloader & Background Auto-Ingest Job Runner (`factory fetch-url` & GUI Inbox).

Respects website access controls: never attempts to bypass Cloudflare, CAPTCHA, or anti-bot gates.
If a remote URL returns an HTML interstitial or HTTP 403/503 challenge instead of a downloadable
archive, the job terminates cleanly and instructs the user to download via browser into `inbox/`.
"""

from __future__ import annotations

import os
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from m2tw_indexer.catalog import enrich_units_catalog_from_cas
from m2tw_core.config import FactoryConfig
from m2tw_indexer.ingest import ingest_mod

ALLOWED_ARCHIVE_SUFFIXES = {".zip", ".7z", ".rar", ".exe", ".tar", ".gz", ".bin"}


@dataclass
class FetchJob:
    job_id: str
    url: str
    mod_name: str
    version: str
    auto_ingest: bool
    commit: bool
    purge: bool
    patch_of: str | None
    status: str = "queued"  # queued | downloading | ingesting | done | blocked | failed
    phase_message: str = "Queued"
    downloaded_bytes: int = 0
    total_bytes: int = 0
    saved_path: str | None = None
    ingest_report: dict[str, Any] | None = None
    error: str | None = None
    started_at: float = field(default_factory=time.time)
    finished_at: float | None = None

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["progress_pct"] = (
            round(self.downloaded_bytes * 100.0 / self.total_bytes, 1)
            if self.total_bytes > 0
            else None
        )
        return d


class FetchJobManager:
    """Thread-safe, instance-scoped registry for background URL fetch/ingest jobs."""

    def __init__(self) -> None:
        self._jobs: dict[str, FetchJob] = {}
        self._lock = threading.Lock()

    def start_job(
        self,
        *,
        url: str,
        mod_name: str,
        version: str,
        config: FactoryConfig,
        auto_ingest: bool = True,
        commit: bool = True,
        purge: bool = False,
        patch_of: str | None = None,
    ) -> FetchJob:
        """Launch a background thread that downloads a Mod URL into `inbox/` and optionally ingests it into CAS."""
        jid = uuid.uuid4().hex[:10]
        job = FetchJob(
            job_id=jid,
            url=url.strip(),
            mod_name=mod_name.strip() or f"mod_{jid}",
            version=version.strip() or "1.0",
            auto_ingest=auto_ingest,
            commit=commit,
            purge=purge,
            patch_of=patch_of or None,
        )
        with self._lock:
            self._jobs[jid] = job

        def _runner() -> None:
            try:
                saved = download_mod_url(job.url, config.inbox_dir, job=job)
                if job.auto_ingest:
                    job.status = "ingesting"
                    job.phase_message = f"Dissecting & verifying {saved.name} into CAS..."
                    rep = ingest_mod(
                        source_dir=saved,
                        mod_name=job.mod_name,
                        version=job.version,
                        config=config,
                        commit=job.commit,
                        purge=job.purge,
                        patch_of=job.patch_of,
                        notes=f"Fetched from {job.url}",
                        workers=config.workers,
                    )
                    job.ingest_report = rep.to_dict()
                    if job.commit:
                        job.phase_message = "Enriching catalog with .mesh polycounts & TGA unit cards..."
                        enrich_units_catalog_from_cas(config)
                job.status = "done"
                job.phase_message = "Completed!"
            except PermissionError as exc:
                job.status = "blocked"
                job.error = str(exc)
                job.phase_message = "Blocked / needs direct archive link"
            except Exception as exc:
                job.status = "failed"
                job.error = str(exc)
                job.phase_message = f"Failed: {exc}"
            finally:
                job.finished_at = time.time()

        threading.Thread(target=_runner, daemon=True).start()
        return job

    def list_jobs(self) -> list[dict[str, Any]]:
        with self._lock:
            return [j.to_dict() for j in sorted(self._jobs.values(), key=lambda x: x.started_at, reverse=True)]

    def get_job(self, job_id: str) -> dict[str, Any] | None:
        with self._lock:
            j = self._jobs.get(job_id)
            return j.to_dict() if j else None


def _safe_filename_from_url(url: str, content_disp: str | None = None) -> str:
    if content_disp:
        m = re.search(r'filename="?([^";\r\n]+)"?', content_disp, re.I)
        if m:
            raw = Path(m.group(1).strip()).name
            if raw:
                return re.sub(r'[<>:"/\\|?*]', "_", raw)
    parsed = urllib.parse.urlparse(url)
    name = Path(urllib.parse.unquote(parsed.path)).name
    if not name or "." not in name:
        name = f"mod_download_{int(time.time())}.zip"
    return re.sub(r'[<>:"/\\|?*]', "_", name)


def download_mod_url(
    url: str,
    dest_dir: Path,
    *,
    job: FetchJob | None = None,
    timeout: int = 60,
) -> Path:
    """Stream-download a direct archive link into `dest_dir` with anti-HTML/anti-bot detection."""
    parsed = urllib.parse.urlparse(url.strip())
    if parsed.scheme not in {"http", "https"}:
        raise ValueError("Only http:// and https:// URLs are supported.")

    dest_dir.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(
        url.strip(),
        headers={"User-Agent": "M2EX-Mod-Factory/0.4 (+local-mod-manager)"},
    )
    try:
        resp = urllib.request.urlopen(req, timeout=timeout)
    except urllib.error.HTTPError as exc:
        if exc.code in {403, 429, 503}:
            raise PermissionError(
                f"Remote host returned HTTP {exc.code} (likely Cloudflare / anti-bot protection). "
                "Please download the file in your browser and copy/upload it into D:\\M2TW_Dev\\inbox\\."
            ) from exc
        raise RuntimeError(f"HTTP error {exc.code}: {exc.reason}") from exc

    with resp:
        ctype = (resp.headers.get("Content-Type") or "").lower()
        cdisp = resp.headers.get("Content-Disposition")
        clen = int(resp.headers.get("Content-Length") or 0)
        fname = _safe_filename_from_url(resp.geturl(), cdisp)
        out_path = dest_dir / fname
        tmp_path = out_path.with_name(f".{fname}.part")

        if "text/html" in ctype:
            raise PermissionError(
                "Target URL returned an HTML webpage (not a direct archive link — e.g. ModDB download page or Cloudflare challenge). "
                "Copy the direct mirror file link or download in your browser."
            )

        if job:
            job.status = "downloading"
            job.total_bytes = clen
            job.phase_message = f"Downloading {fname}..."

        first_chunk = True
        downloaded = 0
        try:
            with tmp_path.open("wb") as fp:
                while True:
                    chunk = resp.read(256 * 1024)
                    if not chunk:
                        break
                    if first_chunk:
                        first_chunk = False
                        head = chunk[:256].lstrip().lower()
                        if head.startswith((b"<!doctype html", b"<html", b"<head")):
                            raise PermissionError(
                                "Downloaded content is HTML instead of a binary archive (likely a download interstitial or anti-bot page)."
                            )
                    fp.write(chunk)
                    downloaded += len(chunk)
                    if job:
                        job.downloaded_bytes = downloaded
            os.replace(tmp_path, out_path)
        finally:
            if tmp_path.exists():
                tmp_path.unlink(missing_ok=True)

        if job:
            job.saved_path = str(out_path)
        return out_path


def start_fetch_and_ingest_job(
    *,
    url: str,
    mod_name: str,
    version: str,
    config: FactoryConfig,
    auto_ingest: bool = True,
    commit: bool = True,
    purge: bool = False,
    patch_of: str | None = None,
    manager: FetchJobManager | None = None,
) -> FetchJob:
    """Launch a background thread that downloads a Mod URL into `inbox/` and optionally ingests it into CAS."""
    mgr = manager if manager is not None else FetchJobManager()
    return mgr.start_job(
        url=url,
        mod_name=mod_name,
        version=version,
        config=config,
        auto_ingest=auto_ingest,
        commit=commit,
        purge=purge,
        patch_of=patch_of,
    )


def list_fetch_jobs(manager: FetchJobManager | None = None) -> list[dict[str, Any]]:
    if manager is None:
        return []
    return manager.list_jobs()


def get_fetch_job(job_id: str, manager: FetchJobManager | None = None) -> dict[str, Any] | None:
    if manager is None:
        return None
    return manager.get_job(job_id)
