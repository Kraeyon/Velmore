# 📖 Quick Reference Guide

## 🎯 Common Commands

### First Time Setup
```bash
setup.bat                    # Creates venv, installs packages, sets up database
setup_test_accounts.bat      # Creates admin and test user accounts
```

### Daily Development
```bash
start_server.bat             # Start the Django development server
```

### User Management
```bash
create_superuser.bat         # Create a new admin account
setup_test_accounts.bat      # Create default test accounts
```

### Database Operations
```bash
venv\Scripts\python.exe manage.py makemigrations   # Create migration files
venv\Scripts\python.exe manage.py migrate          # Apply migrations
```

### Database Switching
```bash
switch_to_postgresql.bat     # Switch to PostgreSQL
switch_to_mysql.bat          # Switch to MySQL
```

### Deployment
```bash
collect_static.bat           # Collect static files for production
```

---

## 🔑 Default Test Accounts

| Role | Username | Password | URL |
|------|----------|----------|-----|
| Admin | `admin` | `admin123` | http://localhost:8000/admin-dashboard/ |
| User | `testuser` | `user123` | http://localhost:8000/my-dashboard/ |

---

## 📍 Important URLs

| Page | URL | Notes |
|------|-----|-------|
| Home | http://localhost:8000/ | Auto-redirects based on user type |
| Login | http://localhost:8000/login/ | Public access |
| Register | http://localhost:8000/register/ | Public access |
| User Dashboard | http://localhost:8000/my-dashboard/ | Regular users only |
| Admin Dashboard | http://localhost:8000/admin-dashboard/ | Admins only |
| Chat | http://localhost:8000/chat/ | Logged in users |
| Rooms | http://localhost:8000/rooms/ | Logged in users |
| Django Admin | http://localhost:8000/admin/ | Superusers only |

---

## 🐛 Troubleshooting Quick Fixes

### Error: "python not recognized" or "No Python at..."
**Solution:** Run `setup.bat` to create the virtual environment

### Error: "Module not found"
**Solution:** Reinstall dependencies
```bash
venv\Scripts\pip.exe install -r requirements.txt
```

### Error: Database errors
**Solution:** Run migrations
```bash
venv\Scripts\python.exe manage.py migrate
```

### Scripts don't work
**Solution:** Recreate virtual environment
```bash
rmdir /s venv
setup.bat
```

---

## 📂 Project Structure

```
appdev/
├── chat/                   # Main app
│   ├── models/            # Database models
│   ├── views/             # View functions
│   ├── templates/         # HTML files
│   └── urls/              # URL routing
├── mysite/                # Django settings
├── static/                # CSS, JS, images
├── venv/                  # Virtual environment (not in Git)
├── db.sqlite3             # Database (not in Git)
├── requirements.txt       # Python packages
└── *.bat                  # Helper scripts
```

---

## 🔒 Files NOT in Git

These files are automatically ignored (in `.gitignore`):
- `venv/` - Virtual environment
- `db.sqlite3` - Development database
- `.env` - Environment variables
- `__pycache__/` - Python cache
- `staticfiles/` - Collected static files

**This is normal!** Everyone creates their own `venv` by running `setup.bat`.

---

## 🚀 Deployment Checklist

1. ✅ Set `DEBUG = False` in settings
2. ✅ Set strong `SECRET_KEY`
3. ✅ Update `ALLOWED_HOSTS`
4. ✅ Use PostgreSQL (not SQLite)
5. ✅ Run `collect_static.bat`
6. ✅ Set up environment variables
7. ✅ Run migrations on production DB

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed guide.

---

## 💡 Pro Tips

1. **Always activate venv** when running Django commands manually:
   ```bash
   venv\Scripts\activate
   python manage.py <command>
   ```

2. **Use helper scripts** instead of manual commands when available

3. **Never commit** `venv/`, `db.sqlite3`, or `.env` files

4. **Run `setup.bat`** whenever you clone or pull major changes

5. **Check documentation** in the `/docs` folder (README.md, SETUP_INSTRUCTIONS.md, etc.)

---

## 📚 Documentation Files

- **[README.md](README.md)** - Full project overview
- **[FIRST_TIME_SETUP.md](FIRST_TIME_SETUP.md)** - Troubleshooting setup issues
- **[SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md)** - Detailed setup guide
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Production deployment guide
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - This file!

---

## 🎨 Color Scheme

- Primary: `#F5B800` (Golden Yellow)
- Secondary: `#C69320` (Dark Gold)
- Accent: `#1a1a1a` (Almost Black)

---

**Happy coding! 🚀**
