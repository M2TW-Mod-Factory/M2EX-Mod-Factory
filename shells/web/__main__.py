"""Allow `python -m shells.web` execution."""

from __future__ import annotations

import sys

from .app import launch_gui

if __name__ == "__main__":
    args = sys.argv[1:]
    web_server = "--web" in args
    browser_only = "--browser" in args
    raise SystemExit(launch_gui(browser_only=browser_only, web_server=web_server))
