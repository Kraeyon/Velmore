# 🤝 Setup Guide for Your Teammates

## Yes! Your teammates can use Google Login too!

When they pull your code from Git, they need to do a quick setup.

---

## For Teammates - Quick Setup (5 minutes)

### Step 1: Clone the Repository
```bash
git clone <your-repo-url>
cd appdev
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Create .env File
Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

### Step 4: Update Database Settings
Open `.env` and update with their PostgreSQL credentials:
```env
DB_NAME=Velmore_APPDEV
DB_USER=postgres
DB_PASSWORD=their_password_here
DB_HOST=localhost
DB_PORT=5432
```

### Step 5: Add Google OAuth Credentials

**Option A: Use Your Credentials (Recommended for Team)**

You can share your Google OAuth credentials with your team:

1. **You** send them your credentials (from your `.env` file):
   - `GOOGLE_CLIENT_ID`
   - `GOOGLE_CLIENT_SECRET`

2. **They** add to their `.env` file:
```env
GOOGLE_CLIENT_ID=your_shared_client_id
GOOGLE_CLIENT_SECRET=your_shared_client_secret
```

**Option B: They Create Their Own (For Individual Testing)**

Each teammate can create their own:
1. Go to: https://console.cloud.google.com/apis/credentials
2. Follow the setup guide in `GET_GOOGLE_CREDENTIALS.md`
3. Add their own credentials to `.env`

### Step 6: Run Migrations
```bash
python manage.py migrate
```

### Step 7: Configure Google OAuth
```bash
python configure_google_oauth.py
```

When prompted, enter 'y' and it will use credentials from `.env`

### Step 8: Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### Step 9: Start Server
```bash
python manage.py runserver
```

### Step 10: Test Google Login
Go to: http://localhost:8000/login/
Click "Continue with Google"

---

## 🔐 Sharing Google OAuth Credentials

### For Development Team (Recommended):

**Share the same credentials** - This is the easiest approach:

1. **You** (project owner) create the OAuth credentials
2. **Share** the Client ID and Secret with your team via:
   - Secure team chat
   - Password manager (1Password, LastPass)
   - Environment variable sharing tool
3. **Everyone** uses the same credentials in their `.env` file

**Benefits:**
- ✅ One-time setup
- ✅ Everyone can test immediately
- ✅ No individual Google Console setup needed
- ✅ Consistent across team

**Security Note:**
- ⚠️ Don't commit `.env` to Git (already in `.gitignore`)
- ⚠️ Only share with trusted team members
- ⚠️ Use different credentials for production

### For Production:

When deploying to production:
1. Create **separate** OAuth credentials
2. Add production domain to authorized URIs
3. Use environment variables on server
4. Never share production credentials

---

## 📋 What's Already Configured

Your teammates get these automatically:

✅ **django-allauth** - Google OAuth package
✅ **Templates** - Styled login/register pages
✅ **URLs** - All routes configured
✅ **Settings** - OAuth settings ready
✅ **Adapter** - Auto-creates Customer records
✅ **Database models** - All migrations included

They just need to:
1. Install dependencies
2. Add credentials to `.env`
3. Run migrations
4. Start server

---

## 🚀 Quick Start Script for Teammates

Create a file `setup_teammate.bat`:

```batch
@echo off
echo ========================================
echo Velmore Arts - Teammate Setup
echo ========================================
echo.

echo Step 1: Installing dependencies...
pip install -r requirements.txt
echo.

echo Step 2: Setting up database...
python manage.py migrate
echo.

echo Step 3: Configuring Google OAuth...
python configure_google_oauth.py
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Update .env with your database password
echo 2. Add Google OAuth credentials to .env
echo 3. Run: python manage.py runserver
echo 4. Test at: http://localhost:8000/login/
echo.
pause
```

---

## 🔧 Troubleshooting for Teammates

### "No module named 'allauth'"
```bash
pip install -r requirements.txt
```

### "Access blocked: Authorization Error"
- Make sure they're using the correct credentials
- Check redirect URI in Google Console

### "Site matching query does not exist"
```bash
python configure_google_oauth.py
```

### Database connection error
- Update `.env` with their PostgreSQL credentials
- Make sure PostgreSQL is running

---

## 📝 What to Share with Your Team

**Share these files:**
1. Your code (via Git)
2. `.env.example` (template)
3. `SETUP_FOR_TEAMMATES.md` (this file)
4. `GET_GOOGLE_CREDENTIALS.md` (if they need their own)

**Share these credentials (securely):**
1. `GOOGLE_CLIENT_ID`
2. `GOOGLE_CLIENT_SECRET`

**Don't share:**
- ❌ Your `.env` file (has your DB password)
- ❌ Your database
- ❌ Your `db.sqlite3` file

---

## ✅ Checklist for Teammates

- [ ] Clone repository
- [ ] Install dependencies (`pip install -r requirements.txt`)
- [ ] Create `.env` file
- [ ] Add database credentials
- [ ] Add Google OAuth credentials
- [ ] Run migrations (`python manage.py migrate`)
- [ ] Configure OAuth (`python configure_google_oauth.py`)
- [ ] Start server (`python manage.py runserver`)
- [ ] Test Google login

---

## 🎯 Summary

**Yes, your teammates can use Google login!**

They just need:
1. Your code (from Git)
2. Your Google OAuth credentials (shared securely)
3. Their own database credentials
4. 5 minutes to set up

The Google login will work for everyone on the team using the same credentials.
