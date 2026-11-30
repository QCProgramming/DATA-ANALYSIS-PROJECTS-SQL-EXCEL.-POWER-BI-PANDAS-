@echo off
title VIBE Teacher Pro - Frontend
cd /d C:\Users\qcbus\Documents\vibe-teacher\frontend
if exist package.json (
    call npm install
    call npm run dev
) else (
    python -m http.server 3000
)
pause
