@echo off
echo ================================================
echo FIX: No module named 'dotenv' Error
echo ================================================
echo.
echo Installing packages in the CORRECT location...
echo (This installs to venv folder, not globally)
echo.

.\venv\Scripts\pip.exe install python-dotenv whitenoise psycopg2-binary Django

if %errorlevel% equ 0 (
    echo.
    echo ================================================
    echo SUCCESS! Packages installed correctly
    echo ================================================
    echo.
    echo Now you can run: start_server.bat
    echo.
) else (
    echo.
    echo ================================================
    echo ERROR! Installation failed
    echo ================================================
    echo.
    echo Try this instead:
    echo 1. Delete venv folder
    echo 2. Run: python -m venv venv
    echo 3. Run: .\venv\Scripts\pip.exe install -r requirements.txt
    echo.
)

pause
