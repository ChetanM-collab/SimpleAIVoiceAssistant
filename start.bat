@echo off
echo =======================================
echo   Voice AI Assistant
echo =======================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.9+
    echo Download from https://www.python.org/downloads/
    pause
    exit /b
)

:: Install dependencies
echo Installing dependencies...
pip install -r requirements.txt --quiet

echo.
echo Starting Voice AI Assistant...
echo Browser will open automatically at http://127.0.0.1:5000
echo Press Ctrl+C to stop the app.
echo.

python app.py
pause
