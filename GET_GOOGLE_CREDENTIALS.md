# 🎯 Get Google OAuth Credentials - Step by Step

## Step 1: Go to Google Cloud Console
Open: https://console.cloud.google.com/apis/credentials

## Step 2: Create Project (if needed)
- Click the project dropdown at the top
- Click "New Project"
- Name: **Velmore Arts**
- Click "Create"

## Step 3: Configure OAuth Consent Screen (First Time Only)
- Click "OAuth consent screen" in the left menu
- User Type: **External**
- Click "Create"
- Fill in:
  - App name: **Velmore Arts**
  - User support email: **your email**
  - Developer contact: **your email**
- Click "Save and Continue"
- Click "Save and Continue" (skip scopes)
- Click "Save and Continue" (skip test users)
- Click "Back to Dashboard"

## Step 4: Create OAuth Client ID
- Click "Credentials" in the left menu
- Click "+ CREATE CREDENTIALS" at the top
- Select "OAuth client ID"
- Application type: **Web application**
- Name: **Velmore Arts Web Client**

## Step 5: Add URIs (IMPORTANT - Two Different Fields!)

### Field 1: Authorized JavaScript origins
Add this (NO slash at end):
```
http://localhost:8000
```

### Field 2: Authorized redirect URIs  
Add this (WITH path and slash):
```
http://localhost:8000/accounts/google/login/callback/
```

**Note:** These are TWO DIFFERENT fields! Add both!

## Step 6: Create and Copy Credentials
- Click "CREATE"
- A popup will show your credentials
- **Copy the Client ID** (looks like: 123456789-abc.apps.googleusercontent.com)
- **Copy the Client Secret** (looks like: GOCSPX-abc123)

## Step 7: Add to Your .env File
Open your `.env` file and replace:

```env
GOOGLE_CLIENT_ID=paste_your_client_id_here
GOOGLE_CLIENT_SECRET=paste_your_client_secret_here
```

## Step 8: Configure Django
Run this command:
```bash
python configure_google_oauth.py
```

When prompted, enter 'y' and paste your credentials.

## Step 9: Restart Server
```bash
python manage.py runserver
```

## Step 10: Test It!
1. Go to: http://localhost:8000/login/
2. Click "Continue with Google"
3. Sign in with your Google account
4. You should be redirected back and logged in!

## ✅ Done!

---

## Common Issues:

### "Invalid Origin" Error
- Make sure JavaScript origins has NO slash: `http://localhost:8000`
- Make sure redirect URI HAS slash: `http://localhost:8000/accounts/google/login/callback/`

### "redirect_uri_mismatch" Error
- Check the redirect URI is EXACTLY: `http://localhost:8000/accounts/google/login/callback/`
- Must include the `/callback/` at the end

### "Access blocked" Error
- Make sure OAuth consent screen is configured
- Add your email as a test user if needed

---

## Screenshot Guide:

When creating OAuth client, you should see:

```
Application type: Web application
Name: Velmore Arts Web Client

Authorized JavaScript origins
  URIs 1: http://localhost:8000          ← NO SLASH

Authorized redirect URIs
  URIs 1: http://localhost:8000/accounts/google/login/callback/  ← WITH SLASH
```

Both fields must be filled!
