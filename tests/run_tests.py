"""Unified cross-platform test runner & Markdown/JSON report generator."""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import time
import unittest
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
UNIT_DIR = Path(__file__).resolve().parent / "unit"
REPORT_MD = Path(__file__).resolve().parent / "TEST_REPORT.md"
REPORT_JSON = Path(__file__).resolve().parent / "test_report.json"

for p in [
    REPO_ROOT,
    *(pkg for pkg in (REPO_ROOT / "packages").glob("m2tw-*") if pkg.is_dir()),
]:
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))


class _RecordingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.records: list[dict[str, str]] = []

    def addSuccess(self, test: unittest.TestCase) -> None:
        super().addSuccess(test)
        self.records.append({"test": test.id(), "status": "PASS", "detail": ""})

    def addSkip(self, test: unittest.TestCase, reason: str) -> None:
        super().addSkip(test, reason)
        self.records.append({"test": test.id(), "status": "SKIP", "detail": reason})

    def addFailure(self, test: unittest.TestCase, err) -> None:
        super().addFailure(test, err)
        self.records.append({"test": test.id(), "status": "FAIL", "detail": self._exc_info_to_string(err, test)})

    def addError(self, test: unittest.TestCase, err) -> None:
        super().addError(test, err)
        self.records.append({"test": test.id(), "status": "ERROR", "detail": self._exc_info_to_string(err, test)})


def run_suite(*, write_report: bool = False, verbosity: int = 2) -> int:
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(UNIT_DIR), pattern="test_*.py", top_level_dir=str(REPO_ROOT))
    runner = unittest.TextTestRunner(verbosity=verbosity, resultclass=_RecordingResult)
    t0 = time.perf_counter()
    res: _RecordingResult = runner.run(suite)  # type: ignore[assignment]
    elapsed = round(time.perf_counter() - t0, 3)

    summary = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "os": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "python": platform.python_version(),
        "total": res.testsRun,
        "passed": sum(1 for r in res.records if r["status"] == "PASS"),
        "skipped": len(res.skipped),
        "failed": len(res.failures),
        "errors": len(res.errors),
        "elapsed_sec": elapsed,
        "ok": res.wasSuccessful(),
        "cases": res.records,
    }

    if write_report:
        REPORT_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        lines = [
            "# M2EX-Mod-Factory Test Report",
            "",
            f"- **Timestamp (UTC)**: `{summary['timestamp']}`",
            f"- **Environment**: `{summary['os']}` | Python `{summary['python']}`",
            f"- **Result**: `{'PASS' if summary['ok'] else 'FAIL'}` ({summary['passed']}/{summary['total']} passed, {summary['skipped']} skipped, {summary['failed']} failed, {summary['errors']} errors in `{elapsed}s`)",
            "",
            "| Test Case | Status | Detail |",
            "| :--- | :---: | :--- |",
        ]
        for rec in res.records:
            short_id = rec["test"].replace("tests.unit.", "")
            detail = rec["detail"].splitlines()[0] if rec["detail"] else ""
            lines.append(f"| `{short_id}` | **{rec['status']}** | {detail} |")
        REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return 0 if res.wasSuccessful() else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Run M2EX-Mod-Factory unit test suite")
    ap.add_argument("--report", action="store_true", help="Write TEST_REPORT.md and test_report.json")
    ap.add_argument("-q", "--quiet", action="store_true", help="Quiet output")
    args = ap.parse_args()
    os.chdir(REPO_ROOT)
    return run_suite(write_report=args.report, verbosity=1 if args.quiet else 2)


if __name__ == "__main__":
    raise SystemExit(main())
