@echo off
setlocal
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    set "PY_EXE=%~dp0.venv\Scripts\python.exe"
) else (
    set "PY_EXE=python"
)

"%PY_EXE%" -c "import fastapi, uvicorn, webview, PIL" >nul 2>&1
if errorlevel 1 (
    echo [ERROR] GUI dependencies are missing.
    echo Please run setup_env.bat first to install requirements.txt and initialize the environment.
    pause
    exit /b 1
)

"%PY_EXE%" -m shells.cli gui %*
if errorlevel 1 pause
