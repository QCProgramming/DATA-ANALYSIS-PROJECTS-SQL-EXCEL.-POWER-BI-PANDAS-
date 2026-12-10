@echo off
title Data Quality & Analytics Toolkit Installer

color 0A

echo ==================================================
echo DATA QUALITY ^& ANALYTICS TOOLKIT INSTALLER
echo ==================================================
echo.

REM Move to project directory
cd /d "%~dp0"

REM Verify Python
python --version >nul 2>&1

if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed.
    echo.
    echo Please install Python from:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit
)

echo Python Detected.
echo.

echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing Required Packages...
echo.

python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Installation Failed.
    echo.
    pause
    exit
)

echo.
echo ==================================================
echo INSTALLATION COMPLETED SUCCESSFULLY
echo ==================================================
echo.

echo Creating Project Folders...

if not exist charts mkdir charts
if not exist exports mkdir exports
if not exist reports mkdir reports
if not exist data mkdir data
if not exist documentation mkdir documentation

echo.
echo Folders Verified.
echo.

echo ==================================================
echo READY TO USE
echo ==================================================
echo.

echo You can now run:
echo.
echo Launch_Data_Toolkit.bat
echo.

pause