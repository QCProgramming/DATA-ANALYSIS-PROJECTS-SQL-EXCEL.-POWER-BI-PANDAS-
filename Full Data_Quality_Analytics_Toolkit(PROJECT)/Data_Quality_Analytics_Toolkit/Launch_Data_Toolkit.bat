@echo off
title Data Quality & Analytics Automation Toolkit

echo ==================================================
echo Data Quality ^& Analytics Automation Toolkit
echo ==================================================
echo.

REM Change to project directory
cd /d "%~dp0"

REM Check Python
python --version >nul 2>&1

if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo.
    echo Download Python:
    echo https://www.python.org/downloads/
    pause
    exit
)

echo Python Found.
echo.

echo Installing / Verifying Dependencies...
echo.

python -m pip install --upgrade pip

python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Dependency installation failed.
    pause
    exit
)

echo.
echo Dependencies Ready.
echo.

echo Launching Application...
echo.

python main.py

echo.
echo ==================================================
echo Session Complete
echo ==================================================
echo.

pause