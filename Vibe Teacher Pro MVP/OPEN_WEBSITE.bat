@echo off
timeout /t 5 >nul
start http://127.0.0.1:8000
start http://127.0.0.1:3000
start http://127.0.0.1:5173
exit
