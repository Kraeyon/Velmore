@echo off
echo ================================
echo Deploy - Collect Static Files
echo ================================
echo.
echo This will collect all static files for production deployment
echo.
"C:/Users/Kristofer Gerard/Desktop/School/appdev/venv/Scripts/python.exe" manage.py collectstatic --noinput
echo.
echo ================================
echo Static files collected!
echo ================================
echo Files are in the 'staticfiles' folder
echo.
pause
