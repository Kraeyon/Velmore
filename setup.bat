@echo off
echo ================================
echo Velmore Arts - PostgreSQL Setup
echo ================================
echo.

REM Step 1: Create venv if doesn't exist
if not exist venv (
    echo Step 1: Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✓ Virtual environment created
    echo.
)

REM Step 2: Install packages
echo Step 2: Installing Python packages...
venv\Scripts\pip.exe install -r requirements.txt --quiet
if errorlevel 1 (
    echo ❌ ERROR: Package installation failed
    pause
    exit /b 1
)
echo ✓ All packages installed
echo.

REM Step 3: Create .env file
echo Step 3: Setting up environment file...
if not exist .env (
    copy .env.example .env >nul
    echo ✓ .env file created
    echo.
    echo ⚠️  IMPORTANT: Edit .env and set your PostgreSQL password!
    echo    DB_PASSWORD=your_actual_password
    echo.
    pause
) else (
    echo ✓ .env file already exists
    echo.
)

REM Step 4: Database instructions
echo Step 4: PostgreSQL Database Setup
echo ================================
echo Please complete in pgAdmin:
echo.
echo 1. Open pgAdmin → Connect to PostgreSQL
echo 2. Right-click 'postgres' database → Query Tool
echo 3. Open File → Velmore_APPDEV.sql
echo 4. Click Execute (F5)
echo 5. Verify tables are created
echo.
pause

REM Step 5: Test connection
echo Step 5: Testing database connection...
venv\Scripts\python.exe test_postgresql.py
if errorlevel 1 (
    echo.
    echo ❌ Database connection failed!
    echo    Check .env file and PostgreSQL service
    pause
    exit /b 1
)
echo.

REM Step 6: Migrations
echo Step 6: Syncing Django migrations...
venv\Scripts\python.exe manage.py migrate --fake-initial
echo.

REM Step 7: Test users
echo Step 7: Creating test user accounts...
venv\Scripts\python.exe create_test_users.py
echo.

echo ================================
echo ✅ Setup Complete!
echo ================================
echo.
echo Start server: start_server.bat
echo.
echo Login at: http://localhost:8000/login/
echo   Admin: admin / admin123
echo   User: testuser / user123
echo.
pause
