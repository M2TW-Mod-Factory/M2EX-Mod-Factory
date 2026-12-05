#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

echo "============================================================"
echo "  M2EX-Mod-Factory — Linux / Headless Server Setup"
echo "============================================================"

PYTHON_BIN="${PYTHON_BIN:-python3}"
"$PYTHON_BIN" -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)"

if [ ! -d ".venv" ]; then
  echo "[STEP 1/3] Creating .venv..."
  "$PYTHON_BIN" -m venv .venv
fi

echo "[STEP 2/3] Installing headless Web GUI & Imaging requirements..."
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements-server.txt

echo "[STEP 3/3] Initializing config/directories and running factory doctor..."
.venv/bin/python -m shells.cli doctor --fix

echo ""
echo "Ready! Start LAN Web GUI with:"
echo "  .venv/bin/python -m shells.cli gui --web --host 0.0.0.0 --port 8765"
