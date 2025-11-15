@echo off
echo ================================
echo Creating Test Accounts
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

venv\Scripts\python.exe create_test_users.py
echo.
pause

