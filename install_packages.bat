@echo off
REM Quick package installer for team members
echo Installing required Python packages...
echo.
venv\Scripts\pip.exe install python-dotenv whitenoise psycopg2-binary Django
echo.
echo ✓ Installation complete!
echo.
echo Next steps:
echo 1. Copy .env.example to .env
echo 2. Edit .env with your PostgreSQL password
echo 3. Import Velmore_APPDEV.sql in pgAdmin
echo 4. Run: .\setup_postgresql.bat
echo.
pause
