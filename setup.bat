@echo off
echo ================================
echo Velmore Arts - First Time Setup
echo ================================
echo.
echo This will set up your development environment
echo.
pause
echo.
echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ❌ ERROR: Failed to create virtual environment
    echo Make sure Python is installed and added to PATH
    pause
    exit /b 1
)
echo ✓ Virtual environment created
echo.
echo Step 2: Upgrading pip...
venv\Scripts\python.exe -m pip install --upgrade pip
echo ✓ Pip upgraded
echo.
echo Step 3: Installing dependencies...
echo (This may take a few minutes...)
venv\Scripts\pip.exe install -r requirements.txt --trusted-host pypi.org --trusted-host files.pythonhosted.org
if errorlevel 1 (
    echo.
    echo ❌ WARNING: Some packages failed to install
    echo This might be due to SSL certificate issues
    echo The setup will continue, but you may need to install packages manually
    echo.
    pause
)
echo ✓ Dependencies installed
echo.
echo Step 4: Running database migrations...
venv\Scripts\python.exe manage.py migrate
if errorlevel 1 (
    echo ❌ ERROR: Database migration failed
    pause
    exit /b 1
)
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
