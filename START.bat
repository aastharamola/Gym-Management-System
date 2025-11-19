@echo off
cls
color 0A
echo ================================================================
echo            FitFlow Gym Management System
echo                   QUICK START
echo ================================================================
echo.
echo Checking dependencies...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed!
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Install dependencies if needed
echo Installing/Updating dependencies...
pip install -r requirements.txt --quiet

echo.
echo ================================================================
echo                 SERVER STARTING...
echo ================================================================
echo.
echo Backend API: http://127.0.0.1:5000/api/health
echo Frontend:    http://127.0.0.1:5000
echo.
echo ================================================================
echo           PRESS CTRL+C TO STOP THE SERVER
echo ================================================================
echo.

REM Start the server
python app.py

pause
