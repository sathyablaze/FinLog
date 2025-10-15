@echo off
REM FinLog - Budget Tracker Startup Script

echo Starting FinLog Budget Tracker...
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv .venv
    echo.
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Check if dependencies are installed
pip show Flask >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)

REM Start the server
echo Server starting on http://localhost:3000
echo Press Ctrl+C to stop the server
echo.
python app.py
