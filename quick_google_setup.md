# ⚡ 2-Minute Google Login Setup

## You MUST get credentials from Google - there's no way around it
Google requires OAuth credentials for security. But it's quick!

## Step 1: Get Credentials (90 seconds)

1. **Go to**: https://console.cloud.google.com/apis/credentials
2. **Click**: "Create Credentials" → "OAuth client ID"
3. **If first time**: Configure consent screen
   - User Type: External
   - App name: Velmore Arts
   - Your email
   - Click "Save and Continue" (skip everything else)
4. **Create OAuth client**:
   - Application type: Web application
   - Name: Velmore Arts
   - Authorized redirect URIs: `http://localhost:8000/accounts/google/login/callback/`
   - Click Create
5. **Copy** Client ID and Client Secret

## Step 2: Add to .env (10 seconds)

Open `.env` and replace:
```env
GOOGLE_CLIENT_ID=paste_your_client_id_here
GOOGLE_CLIENT_SECRET=paste_your_client_secret_here
```

## Step 3: Configure Django (20 seconds)

```bash
python configure_google_oauth.py
```

## Step 4: Test (10 seconds)

```bash
python manage.py runserver
```

Go to: http://localhost:8000/login/
Click "Continue with Google"

## Done! 🎉

---

## Why You Need Google Credentials:

❌ **No package can bypass this** - Google requires it for security
✅ **django-allauth** is already installed
✅ **Templates are already styled**
✅ **Everything is configured**
✅ **Just need your credentials**

## Alternative: Use the Passwordless System

If you don't want to deal with Google OAuth:
- Use `/signin/` and `/signup/` (already created)
- No Google credentials needed
- Styled like Google
- Works immediately

But for REAL Google login, you must get credentials from Google.
