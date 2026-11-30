@echo off
title VIBE Teacher Pro
echo ============================================
echo Starting VIBE Teacher Pro...
echo ============================================

start "" "%~dp0START_BACKEND.bat"

timeout /t 5 >nul

start "" "%~dp0START_FRONTEND.bat"

timeout /t 10 >nul

start "" "%~dp0OPEN_WEBSITE.bat"

echo.
echo Startup complete.
pause
