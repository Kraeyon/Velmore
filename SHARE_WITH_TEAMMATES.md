# 📤 Share This With Your Teammates

## Google OAuth Credentials for Development

Hey team! Here are the Google OAuth credentials for our Velmore Arts project.

### 🔑 Credentials to Add to Your `.env` File:

```env
GOOGLE_CLIENT_ID=639049946042-gmo81ekqfsuocu26e3euk9dp04fcvq99.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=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
```

---

## 🚀 Quick Setup for Teammates

### Step 1: Clone the Repository
```bash
git clone <repo-url>
cd appdev
```

### Step 2: Create Your `.env` File
Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

### Step 3: Update Your `.env` File

Open `.env` and add:

```env
# Django Configuration
DEBUG=True
SECRET_KEY=django-insecure-b)^d1#bbrnr_=0psifx)y_a#muz!xgc0&z*_o75camvvkbfi&)
ALLOWED_HOSTS=localhost,127.0.0.1

# PostgreSQL Database Configuration
DB_NAME=Velmore_APPDEV
DB_USER=postgres
DB_PASSWORD=YOUR_POSTGRES_PASSWORD_HERE  ← Change this to your password
DB_HOST=localhost
DB_PORT=5432

# Google OAuth Configuration (Use these shared credentials)
GOOGLE_CLIENT_ID=639049946042-gmo81ekqfsuocu26e3euk9dp04fcvq99.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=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
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run Migrations
```bash
python manage.py migrate
```

### Step 6: Configure Google OAuth
```bash
python configure_google_oauth.py
```

Press Enter when prompted (it will use credentials from `.env`)

### Step 7: Start Server
```bash
python manage.py runserver
```

### Step 8: Test Google Login
1. Go to: http://localhost:8000/login/
2. Click "Continue with Google"
3. Sign in with your Google account
4. You're in! 🎉

---

## ✅ What Works

- ✅ Google Sign-In
- ✅ Google Sign-Up
- ✅ Auto-create user accounts
- ✅ Auto-create customer records
- ✅ Styled login/register pages
- ✅ Traditional username/password login (still works)

---

## 🔐 Security Notes

- ⚠️ These are **development credentials only**
- ⚠️ Don't share outside the team
- ⚠️ Don't commit your `.env` file to Git (already in `.gitignore`)
- ⚠️ We'll use different credentials for production

---

## 🆘 Troubleshooting

### "No module named 'allauth'"
```bash
pip install -r requirements.txt
```

### "Access blocked: Authorization Error"
Make sure you copied the credentials exactly (no extra spaces)

### Database connection error
Update `DB_PASSWORD` in your `.env` with your PostgreSQL password

### "Site matching query does not exist"
```bash
python configure_google_oauth.py
```

---

## 📞 Need Help?

If you run into issues, check:
1. `SETUP_FOR_TEAMMATES.md` - Full setup guide
2. `GET_GOOGLE_CREDENTIALS.md` - OAuth setup details
3. Ask in the team chat!

---

## 🎯 Quick Checklist

- [ ] Clone repository
- [ ] Create `.env` file
- [ ] Add Google credentials (from above)
- [ ] Update database password
- [ ] Install dependencies
- [ ] Run migrations
- [ ] Configure OAuth
- [ ] Start server
- [ ] Test Google login

**Total time: ~5 minutes**

---

Happy coding! 🚀
