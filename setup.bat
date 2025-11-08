@echo off
echo ================================
echo Velmoda Arts - First Time Setup
echo ================================
echo.
echo This will set up your development environment
echo.
pause
echo.
echo Step 1: Creating virtual environment...
python -m venv venv
echo ✓ Virtual environment created
echo.
echo Step 2: Installing dependencies...
venv\Scripts\pip.exe install -r requirements.txt
echo ✓ Dependencies installed
echo.
echo Step 3: Running database migrations...
venv\Scripts\python.exe manage.py migrate
echo ✓ Database migrated
echo.
echo ================================
echo Setup Complete! 🎉
echo ================================
echo.
echo Next steps:
echo 1. Create admin account: setup_test_accounts.bat
echo 2. Start server: start_server.bat
echo.
echo Or manually create superuser:
echo   venv\Scripts\python.exe manage.py createsuperuser
echo.
pause
