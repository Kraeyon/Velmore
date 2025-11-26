# Google Sign-In Quick Start Guide

## 🚀 Quick Setup (5 Minutes)

### Option 1: Automated Setup (Recommended)

Run this command and follow the prompts:

```bash
python setup_google_signin.py
```

The script will:
- Open Google Cloud Console for you
- Guide you through creating OAuth credentials
- Automatically configure your Django app
- Test the setup

### Option 2: Manual Setup

#### Step 1: Get Google OAuth Credentials (2 minutes)

1. Go to: https://console.cloud.google.com/apis/credentials
2. Create a new project (or select existing)
3. Click **"Create Credentials"** → **"OAuth client ID"**
4. If prompted, configure OAuth consent screen:
   - User Type: **External**
   - App name: **Velmore Arts**
   - Add your email
   - Click through all steps
5. Create OAuth client ID:
   - Application type: **Web application**
   - Name: **Velmore Arts**
   - Authorized redirect URIs (add both):
     ```
     http://localhost:8000/accounts/google/login/callback/
     http://127.0.0.1:8000/accounts/google/login/callback/
     ```
6. Click **Create** and copy your credentials

#### Step 2: Add Credentials to .env (30 seconds)

Open `.env` file and replace:

```env
GOOGLE_CLIENT_ID=your_actual_client_id_here
GOOGLE_CLIENT_SECRET=your_actual_client_secret_here
```

#### Step 3: Configure Django (1 minute)

```bash
python configure_google_oauth.py
```

Or manually in Django Admin:
1. Go to http://localhost:8000/admin/
2. **Sites** → Change domain to `localhost:8000`
3. **Social applications** → Add new:
   - Provider: Google
   - Name: Google OAuth
   - Client ID: (paste yours)
   - Secret: (paste yours)
   - Sites: Select localhost:8000

#### Step 4: Test It! (30 seconds)

```bash
python manage.py runserver
```

Go to: http://localhost:8000/login/
Click **"Continue with Google"**

## ✅ What You Get

- 🔐 Secure Google Sign-In
- 📧 Automatic email verification
- 👤 Auto-create user accounts
- 🎨 Styled to match your site
- 📱 Works on mobile too

## 🎯 Features

Users can:
- Sign in with Google (one click)
- Sign up with Google (no password needed)
- Link Google account to existing account
- Manage connected accounts in profile

## 🔧 Troubleshooting

### "Access blocked: Authorization Error"
- Check redirect URI matches exactly in Google Console
- Make sure it ends with `/callback/`

### "Social application not found"
- Run: `python configure_google_oauth.py`
- Or add manually in Django Admin

### "Invalid client"
- Check Client ID and Secret in `.env` file
- Make sure no extra spaces

### Still not working?
- Restart Django server
- Clear browser cache
- Check Django Admin → Social applications

## 📝 Important URLs

- Google Console: https://console.cloud.google.com/apis/credentials
- Django Admin: http://localhost:8000/admin/
- Login Page: http://localhost:8000/login/
- Test OAuth: http://localhost:8000/accounts/google/login/

## 🚀 Production Deployment

When deploying to production:

1. Add production redirect URI in Google Console:
   ```
   https://yourdomain.com/accounts/google/login/callback/
   ```

2. Update `.env`:
   ```env
   DEBUG=False
   ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
   ```

3. Update Site domain in Django Admin to your production domain

4. Use HTTPS (required by Google)

## 💡 Tips

- Test with multiple Google accounts
- Users can sign in with any Google account
- No email verification needed (Google handles it)
- Existing users can link their Google account
- Works with Google Workspace accounts too

---

Need help? Check the detailed guide in `GOOGLE_OAUTH_SETUP.md`
