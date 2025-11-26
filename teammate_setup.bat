@echo off
echo ========================================
echo Velmore Arts - Teammate Setup
echo ========================================
echo.
echo This script will set up the project for you.
echo Make sure you've already:
echo   1. Created .env file
echo   2. Added Google OAuth credentials
echo   3. Updated your database password
echo.
pause
echo.

echo Step 1: Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error installing dependencies!
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

echo Step 2: Running database migrations...
python manage.py migrate
if %errorlevel% neq 0 (
    echo Error running migrations!
    echo Make sure PostgreSQL is running and .env is configured
    pause
    exit /b 1
)
echo ✓ Migrations complete
echo.

echo Step 3: Configuring Google OAuth...
python configure_google_oauth.py
if %errorlevel% neq 0 (
    echo Error configuring OAuth!
    pause
    exit /b 1
)
echo ✓ Google OAuth configured
echo.

echo ========================================
echo Setup Complete! 🎉
echo ========================================
echo.
echo You can now start the server:
echo   python manage.py runserver
echo.
echo Then test Google login at:
echo   http://localhost:8000/login/
echo.
pause
