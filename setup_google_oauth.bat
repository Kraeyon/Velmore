@echo off
echo ========================================
echo Google OAuth Setup Script
echo ========================================
echo.

echo Step 1: Installing dependencies...
pip install django-allauth requests PyJWT cryptography
echo.

echo Step 2: Running migrations...
python manage.py migrate
echo.

echo Step 3: Creating superuser (if needed)...
echo If you already have a superuser, press Ctrl+C to skip
python manage.py createsuperuser
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Add your Google OAuth credentials to .env file
echo 2. Start the server: python manage.py runserver
echo 3. Go to http://localhost:8000/admin/
echo 4. Update Site domain to 'localhost:8000'
echo 5. Add Social Application for Google
echo.
echo See GOOGLE_OAUTH_SETUP.md for detailed instructions
echo.
pause
