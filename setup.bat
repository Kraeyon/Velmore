@echo off
echo ========================================
echo Velmore Arts - Complete Setup
echo ========================================
echo.

REM Check if venv exists, if yes, delete it for fresh install
if exist venv (
    echo Found existing venv folder - deleting for fresh install...
    rmdir /s /q venv
    echo.
)

REM Step 1: Create virtual environment
echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    echo Make sure Python is installed
    pause
    exit /b 1
)
echo + Virtual environment created
echo.

REM Step 2: Upgrade pip
echo Step 2: Upgrading pip...
venv\Scripts\python.exe -m pip install --upgrade pip --quiet
echo + Pip upgraded
echo.

REM Step 3: Install all packages
echo Step 3: Installing Python packages...
echo (This may take a minute...)
venv\Scripts\pip.exe install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt --quiet
if errorlevel 1 (
    echo.
    echo WARNING: Installation had issues, retrying with verbose output...
    venv\Scripts\pip.exe install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Package installation failed
        echo.
        echo Common fixes:
        echo 1. Check your internet connection
        echo 2. Run: fix_ssl.bat
        echo 3. Disable antivirus temporarily
        pause
        exit /b 1
    )
)
echo + All packages installed successfully
echo.

REM Step 4: Create .env file
echo Step 4: Setting up environment file...
if not exist .env (
    copy .env.example .env >nul
    echo + .env file created
    echo.
    echo IMPORTANT: Edit .env and set your PostgreSQL password!
    echo   Open .env in notepad and change:
    echo   DB_PASSWORD=your_actual_password
    echo.
    notepad .env
    echo.
) else (
    echo + .env file already exists
    echo.
)

REM Step 5: Database setup instructions
echo Step 5: PostgreSQL Database Setup
echo ========================================
echo.
echo Please complete these steps in pgAdmin:
echo.
echo 1. Open pgAdmin
echo 2. Right-click 'postgres' database -^> Query Tool
echo 3. Click 'Open File' button
echo 4. Select: Velmore_APPDEV.sql
echo 5. Click 'Execute' (F5)
echo 6. Wait for "Query returned successfully"
echo.
set /p ready="Press Enter when you've imported the SQL file..."
echo.

REM Step 6: Test database connection
echo Step 6: Testing database connection...
venv\Scripts\python.exe test_postgresql.py
if errorlevel 1 (
    echo.
    echo WARNING: Database connection failed!
    echo Please check:
    echo   1. PostgreSQL is running
    echo   2. Password in .env is correct
    echo   3. SQL file was imported
    echo.
    pause
    exit /b 1
)
echo.

REM Step 7: Run migrations
echo Step 7: Running Django migrations...
venv\Scripts\python.exe manage.py migrate --fake-initial
if errorlevel 1 (
    echo ERROR: Migration failed
    pause
    exit /b 1
)
echo + Migrations completed
echo.

REM Step 8: Create test accounts
echo Step 8: Creating test user accounts...
venv\Scripts\python.exe create_test_users.py
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo You can now start the server:
echo   start_server.bat
echo.
echo Or manually:
echo   venv\Scripts\python.exe manage.py runserver
echo.
echo Login at: http://localhost:8000/login/
echo   Admin: admin / admin123
echo   User: testuser / user123
echo.
pause
