# Google OAuth Setup Guide

This guide will help you set up Google Sign-In for your Django application.

## Step 1: Create Google OAuth Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google+ API:
   - Go to "APIs & Services" > "Library"
   - Search for "Google+ API"
   - Click "Enable"

4. Create OAuth 2.0 credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Choose "Web application"
   - Add authorized redirect URIs:
     - For development: `http://localhost:8000/accounts/google/login/callback/`
     - For development: `http://127.0.0.1:8000/accounts/google/login/callback/`
     - For production: `https://yourdomain.com/accounts/google/login/callback/`
   
5. Copy your Client ID and Client Secret

## Step 2: Update Environment Variables

Add these to your `.env` file:

```env
GOOGLE_CLIENT_ID=your_google_client_id_here
GOOGLE_CLIENT_SECRET=your_google_client_secret_here
```

## Step 3: Install Dependencies

```bash
pip install django-allauth
```

## Step 4: Run Migrations

```bash
python manage.py migrate
```

## Step 5: Configure Google OAuth in Django Admin

1. Start your development server:
   ```bash
   python manage.py runserver
   ```

2. Go to Django admin: `http://localhost:8000/admin/`

3. Navigate to "Sites" and update the domain:
   - Change `example.com` to `localhost:8000` (for development)
   - Or your actual domain (for production)

4. Navigate to "Social applications" and add a new application:
   - Provider: Google
   - Name: Google OAuth
   - Client ID: (paste your Google Client ID)
   - Secret key: (paste your Google Client Secret)
   - Sites: Select your site (localhost:8000)
   - Click "Save"

## Step 6: Test Google Sign-In

1. Go to the login page: `http://localhost:8000/login/`
2. Click "Continue with Google"
3. Sign in with your Google account
4. You should be redirected to your dashboard

## Troubleshooting

### Error: "redirect_uri_mismatch"
- Make sure the redirect URI in Google Console matches exactly: `http://localhost:8000/accounts/google/login/callback/`
- Check that the Site domain in Django admin is correct

### Error: "Social application not found"
- Make sure you've created a Social Application in Django admin
- Verify the Client ID and Secret are correct

### Error: "Site matching query does not exist"
- Run migrations: `python manage.py migrate`
- Update the Site domain in Django admin

## Production Deployment

When deploying to production:

1. Update `.env` with production values:
   ```env
   DEBUG=False
   ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
   ```

2. Add production redirect URI in Google Console:
   ```
   https://yourdomain.com/accounts/google/login/callback/
   ```

3. Update Site domain in Django admin to your production domain

4. Collect static files:
   ```bash
   python manage.py collectstatic
   ```

## Features

- ✅ Google Sign-In on login page
- ✅ Google Sign-Up on register page
- ✅ Automatic Customer record creation
- ✅ Email-based account linking
- ✅ Seamless integration with existing authentication

## Security Notes

- Never commit your `.env` file to version control
- Keep your Client Secret secure
- Use HTTPS in production
- Regularly rotate your credentials
