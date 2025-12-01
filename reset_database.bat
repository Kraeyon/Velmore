@echo off
echo ================================
echo Velmore Arts - Reset Database
echo ================================
echo.
echo WARNING: This will DELETE ALL DATA in your database!
echo This includes all users, orders, products, and chat history.
echo.
set /p confirm="Are you sure you want to continue? (yes/no): "
if /i not "%confirm%"=="yes" (
    echo Operation cancelled.
    pause
    exit /b 0
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Resetting database (clearing all data)...
python manage.py reset_db

echo.
echo ================================
echo Database reset complete!
echo ================================
echo.
echo Superadmin credentials:
echo   Username: admin
echo   Email: admin@velmoda.com
echo   Password: admin123
echo.
echo You can now start the server with start_server.bat
echo.
pause
