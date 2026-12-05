@echo off
setlocal
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    set "PY_EXE=%~dp0.venv\Scripts\python.exe"
) else (
    set "PY_EXE=python"
)

echo Starting M2EX-Mod-Factory LAN Web GUI on port 8765...
echo Open on your tablet/phone browser via: http://192.168.31.31:8765/
"%PY_EXE%" -m shells.cli gui --web --host 0.0.0.0 --port 8765
pause
