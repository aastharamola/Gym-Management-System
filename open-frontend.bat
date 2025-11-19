@echo off
echo ================================================================
echo       FitFlow Gym Management System - Opening Frontend
echo ================================================================
echo.
echo Backend Server: http://127.0.0.1:5000
echo Frontend: Opening in default browser...
echo.
echo Press Ctrl+C to stop viewing, but keep the backend running!
echo ================================================================
echo.

start "" "http://127.0.0.1:5000/static/index.html"

echo Frontend opened! If it doesn't load, manually open:
echo static\index.html
echo.
pause
