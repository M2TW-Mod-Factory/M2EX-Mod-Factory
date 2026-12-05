"""Allow `python -m shells.cli` execution."""

from __future__ import annotations

from .main import main

if __name__ == "__main__":
    raise SystemExit(main())
