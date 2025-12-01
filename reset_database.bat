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
echo Flushing database (clearing all data)...
venv\Scripts\python.exe manage.py flush --no-input

echo.
echo Running migrations...
venv\Scripts\python.exe manage.py migrate

echo.
echo Creating superadmin...
venv\Scripts\python.exe manage.py create_superadmin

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
