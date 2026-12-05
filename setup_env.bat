@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"

echo ============================================================
echo   M2EX-Mod-Factory — Initial Development Environment Setup
echo ============================================================
echo.

REM 1. Locate Python 3.11+
where python >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not on PATH. Please install Python 3.11+ from https://www.python.org/
    pause
    exit /b 1
)

python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)"
if errorlevel 1 (
    echo [ERROR] Python 3.11+ is required. Current version:
    python --version
    pause
    exit /b 1
)
echo [OK] Python detected:
python --version

REM 2. Choose virtual environment (.venv) unless --system is passed
set "USE_SYSTEM=0"
if /i "%~1"=="--system" set "USE_SYSTEM=1"

if "%USE_SYSTEM%"=="0" (
    if not exist ".venv\Scripts\python.exe" (
        echo.
        echo [STEP 1/3] Creating isolated virtual environment in .venv ...
        python -m venv .venv
        if errorlevel 1 (
            echo [ERROR] Failed to create .venv
            pause
            exit /b 1
        )
    ) else (
        echo [OK] Existing .venv detected.
    )
    set "PY_EXE=%~dp0.venv\Scripts\python.exe"
) else (
    echo [INFO] Installing into active system/user Python (--system mode).
    set "PY_EXE=python"
)

REM 3. Install requirements.txt
echo.
echo [STEP 2/3] Installing Factory & GUI requirements from requirements.txt ...
"%PY_EXE%" -m pip install --upgrade pip
"%PY_EXE%" -m pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies from requirements.txt
    pause
    exit /b 1
)

REM 4. Bootstrap local config & directories + run factory doctor
echo.
echo [STEP 3/3] Initializing local config/directories and running `factory doctor` ...
"%PY_EXE%" -m shells.cli doctor --fix

echo.
echo ============================================================
echo   Setup complete!
echo   - Edit factory.config.local.json if your M2EX/Vault paths differ.
echo   - Launch the desktop GUI via: Launch_GUI.bat
echo   - Or run CLI commands via:    "%PY_EXE%" -m shells.cli --help
echo ============================================================
if /i not "%~2"=="--no-pause" pause
