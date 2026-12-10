@echo off

cd /d "%~dp0"

echo Starting Toolkit...
echo.

py -3.12 --version

echo.
echo Activating Environment...
echo.

if not exist ".venv" (

    py -3.12 -m venv .venv

)

call .venv\Scripts\activate.bat

echo.
echo Installing Requirements...
echo.

python -m pip install --upgrade pip

pip install -r requirements.txt

echo.
echo Starting GUI...
echo.

python gui.py

echo.
echo ===================================
echo PROGRAM FINISHED
echo ===================================
echo.

pause