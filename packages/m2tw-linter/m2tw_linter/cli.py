"""Standalone CLI for `m2tw-linter check <mod_dir> [--json]`."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_PACKAGES_DIR = Path(__file__).resolve().parents[2]
for _p in (_PACKAGES_DIR / "m2tw-core", _PACKAGES_DIR / "m2tw-linter", _PACKAGES_DIR / "m2tw-modeldb"):
    if _p.is_dir() and str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from m2tw_linter.linter import lint_mod_dir  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="m2tw-linter", description="Standalone M2TW/M2EX static linter")
    sub = p.add_subparsers(dest="cmd", required=True)
    pc = sub.add_parser("check", help="Lint a mod directory without SQLite")
    pc.add_argument("mod_dir")
    pc.add_argument("--json", action="store_true", help="Emit JSON DiagnosticReport")
    args = p.parse_args(argv)

    rep = lint_mod_dir(args.mod_dir)
    if args.json:
        print(json.dumps(rep.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(f"=== m2tw-linter : {'PASS' if rep.is_valid else 'FAIL'} ({len(rep.issues)} issues) ===")
        for iss in rep.issues:
            loc = f"{iss.source_file}:{iss.line_number}" if iss.line_number else iss.source_file
            print(f"  [{iss.severity.upper()}] {iss.rule_id} | {loc} | {iss.message}")
    return 0 if rep.is_valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
