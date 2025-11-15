@echo off
echo ================================
echo Deploy - Collect Static Files
echo ================================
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

echo This will collect all static files for production deployment
echo.
venv\Scripts\python.exe manage.py collectstatic --noinput
echo.
echo ================================
echo Static files collected!
echo ================================
echo Files are in the 'staticfiles' folder
echo.
pause
