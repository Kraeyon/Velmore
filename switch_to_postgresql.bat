@echo off
echo ================================
echo Switch to PostgreSQL
echo ================================
echo.
echo This script will help you switch to PostgreSQL
echo.
echo BEFORE RUNNING:
echo 1. Install PostgreSQL from https://www.postgresql.org/download/
echo 2. Create database: CREATE DATABASE velmoda_db;
echo 3. Update .env file with your PostgreSQL credentials
echo.
pause
echo.
echo Installing PostgreSQL driver...
"C:/Users/Kristofer Gerard/Desktop/School/appdev/venv/Scripts/pip.exe" install psycopg2-binary
echo.
echo Running migrations...
"C:/Users/Kristofer Gerard/Desktop/School/appdev/venv/Scripts/python.exe" manage.py migrate
echo.
echo ================================
echo PostgreSQL setup complete!
echo ================================
echo.
echo Next steps:
echo 1. Create superuser: python manage.py createsuperuser
echo 2. Run server: python manage.py runserver
echo.
pause
