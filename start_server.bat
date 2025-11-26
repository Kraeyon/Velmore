@echo off
echo ================================
echo Velmoda Arts - Start Server
================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\python.exe" (
    echo ❌ ERROR: Virtual environment not found!
    echo.
    echo It looks like you haven't set up the project yet.
    echo Please run setup.bat first to create the virtual environment.
    echo.
    echo    setup.bat
    echo.
    pause
    exit /b 1
)

echo Creating superadmin if needed...
venv\Scripts\python.exe manage.py create_superadmin
echo.

echo Starting Django development server...
echo Visit http://localhost:8000 in your browser
echo Press CTRL+C to stop the server
echo.
venv\Scripts\python.exe manage.py runserver