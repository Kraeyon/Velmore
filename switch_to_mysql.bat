@echo off
echo ================================
echo Switch to MySQL
echo ================================
echo.
echo This script will help you switch to MySQL
echo.
echo BEFORE RUNNING:
echo 1. Install MySQL from https://dev.mysql.com/downloads/
echo 2. Create database: CREATE DATABASE velmoda_db;
echo 3. Update .env file with your MySQL credentials
echo.
pause
echo.
echo Installing MySQL driver...
"C:/Users/Kristofer Gerard/Desktop/School/appdev/venv/Scripts/pip.exe" install mysqlclient
echo.
echo Running migrations...
"C:/Users/Kristofer Gerard/Desktop/School/appdev/venv/Scripts/python.exe" manage.py migrate
echo.
echo ================================
echo MySQL setup complete!
echo ================================
echo.
echo Next steps:
echo 1. Create superuser: python manage.py createsuperuser
echo 2. Run server: python manage.py runserver
echo.
pause
