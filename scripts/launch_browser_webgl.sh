#!/usr/bin/env bash
# Launch Brave/Chrome with software WebGL (SwiftShader) for VMs / headless GPUs
# (e.g. VMware SVGA + Mesa llvmpipe where "BindToCurrentSequence failed" blocks WebGL).
# Uses an isolated profile so it works even if your normal browser is already running.
set -euo pipefail

URL="${1:-http://127.0.0.1:8765/composer}"
PROFILE_DIR="${M2EX_BROWSER_PROFILE:-$HOME/.cache/m2ex-webgl-profile}"

for bin in brave brave-browser google-chrome-stable google-chrome chromium; do
  if command -v "$bin" >/dev/null 2>&1; then
    BROWSER="$bin"
    break
  fi
done
: "${BROWSER:?No Brave/Chrome/Chromium found in PATH}"

exec "$BROWSER" \
  --user-data-dir="$PROFILE_DIR" \
  --use-angle=swiftshader \
  --enable-unsafe-swiftshader \
  --ignore-gpu-blocklist \
  --disable-gpu-sandbox \
  --enable-webgl \
  "$URL"
