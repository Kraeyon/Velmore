@echo off
cd /d "%~dp0"
echo ================================
echo Velmoda Arts - Start Server
echo ================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\python.exe" (
    echo ERROR: Virtual environment not found!
    echo.
    echo Please run setup.bat first to create the virtual environment.
    echo.
    pause
    exit /b 1
)

echo Starting Django development server...
echo Visit http://localhost:8000 in your browser
echo Press CTRL+C to stop the server
echo.
venv\Scripts\python.exe manage.py runserver