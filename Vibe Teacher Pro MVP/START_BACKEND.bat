@echo off
title VIBE Teacher Pro - Backend
cd /d C:\Users\qcbus\Documents\vibe-teacher
python -m uvicorn backend.main:app --reload
pause
