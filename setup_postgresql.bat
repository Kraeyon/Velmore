@echo off
echo ========================================
echo PostgreSQL Setup for Velmore Arts
echo ========================================
echo.

echo Step 1: Checking PostgreSQL driver...
venv\Scripts\pip.exe show psycopg2-binary >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing psycopg2-binary...
    venv\Scripts\pip.exe install psycopg2-binary
) else (
    echo ✓ psycopg2-binary is already installed
)
echo.

echo Installing python-dotenv and whitenoise...
venv\Scripts\pip.exe install python-dotenv whitenoise --quiet
echo ✓ Required packages installed
echo.

echo Step 2: Setting up environment file...
if not exist .env (
    echo Creating .env file from .env.example...
    copy .env.example .env
    echo.
    echo ⚠️  IMPORTANT: Edit .env file and set your PostgreSQL password!
    echo    Open .env and update DB_PASSWORD=your_postgresql_password_here
    echo.
    pause
) else (
    echo ✓ .env file already exists
)
echo.

echo Step 3: Database Setup Instructions
echo ========================================
echo Please complete these steps in pgAdmin:
echo.
echo 1. Open pgAdmin and connect to PostgreSQL
echo 2. Create database (if not exists):
echo    - Right-click Databases ^> Create ^> Database
echo    - Name: postgres (or Velmore_APPDEV)
echo 3. Import schema:
echo    - Right-click database ^> Query Tool
echo    - Open File: Velmore_APPDEV.sql
echo    - Execute (F5)
echo.
echo Press any key after importing SQL in pgAdmin...
pause
echo.

echo Step 4: Testing database connection...
venv\Scripts\python.exe test_postgresql.py
if %errorlevel% neq 0 (
    echo.
    echo ❌ Database connection failed!
    echo    Check your .env file settings:
    echo    - DB_NAME=postgres (or your database name)
    echo    - DB_USER=postgres
    echo    - DB_PASSWORD=your_actual_password
    echo    - DB_HOST=localhost
    echo    - DB_PORT=5432
    echo.
    pause
    exit /b 1
)
echo ✓ Database connection successful!
echo.

echo Step 5: Syncing Django migrations...
echo (Using --fake since tables were imported from SQL)
venv\Scripts\python.exe manage.py migrate --fake-initial
echo.

echo Step 6: Creating test user accounts...
venv\Scripts\python.exe create_test_users.py
echo.

echo ========================================
echo ✓ PostgreSQL Setup Complete!
echo ========================================
echo.
echo You can now start the server with:
echo    python manage.py runserver
echo.
echo Or use: start_server.bat
echo.
echo Test accounts:
echo   Admin: admin / admin123
echo   User: testuser / user123
echo.
pause
