# 🚀 Setup Instructions for Team Members

## For Anyone Cloning This Repository

These instructions work for **any team member** on **any computer**. All paths are relative and portable!

---

## ⚡ Quick Setup (Windows)

### Step 1: Clone the Repository
```bash
git clone https://github.com/Kraeyon/appdev.git
cd appdev
```

### Step 2: Run Setup Script
```bash
setup.bat
```

This automatically:
- ✅ Creates virtual environment
- ✅ Installs all dependencies (Django, PostgreSQL driver, MySQL driver, etc.)
- ✅ Sets up SQLite database with migrations

### Step 3: Create Test Accounts (Optional)
```bash
setup_test_accounts.bat
```

Creates:
- Admin: `admin` / `admin123`
- User: `testuser` / `user123`

### Step 4: Start the Server
```bash
start_server.bat
```

Visit: **http://localhost:8000**

That's it! 🎉

---

## 🐧 Manual Setup (Mac/Linux)

### Step 1: Clone Repository
```bash
git clone https://github.com/Kraeyon/appdev.git
cd appdev
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run Migrations
```bash
python manage.py migrate
```

### Step 6: Create Admin Account
```bash
python manage.py createsuperuser
```

### Step 7: Start Server
```bash
python manage.py runserver
```

Visit: **http://localhost:8000**

---

## 📝 Important Notes

### ⚠️ Do NOT Commit These Files:
- `venv/` - Virtual environment (everyone creates their own)
- `db.sqlite3` - Database (local development only)
- `.env` - Environment variables (contains secrets)
- `__pycache__/` - Python cache files

**The `.gitignore` file handles this automatically!**

### ✅ Safe to Commit:
- `.env.example` - Template for environment variables
- All `.bat` files - Setup scripts (use relative paths)
- Source code files
- `requirements.txt` - Dependencies list
- Documentation

---

## 🔄 Common Commands

### Starting the Server
```bash
# Windows
start_server.bat

# Mac/Linux (after activating venv)
python manage.py runserver
```

### Creating Admin Account
```bash
# Windows
venv\Scripts\python.exe manage.py createsuperuser

# Mac/Linux
python manage.py createsuperuser
```

### Running Migrations
```bash
# Windows
venv\Scripts\python.exe manage.py migrate

# Mac/Linux
python manage.py migrate
```

### Collecting Static Files (for deployment)
```bash
# Windows
collect_static.bat

# Mac/Linux
python manage.py collectstatic
```

---

## 🗄️ Switching Databases

### To PostgreSQL
```bash
# Windows
switch_to_postgresql.bat

# Mac/Linux
pip install psycopg2-binary
# Update .env file with PostgreSQL credentials
python manage.py migrate
```

### To MySQL
```bash
# Windows
switch_to_mysql.bat

# Mac/Linux
pip install mysqlclient
# Update .env file with MySQL credentials
python manage.py migrate
```

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed database setup.

---

## 🆘 Troubleshooting

### Problem: "Module not found" error
**Solution:** Make sure you're using the virtual environment Python
```bash
# Windows
venv\Scripts\python.exe manage.py runserver

# Mac/Linux
source venv/bin/activate
python manage.py runserver
```

### Problem: "No module named 'whitenoise'" or similar
**Solution:** Reinstall dependencies
```bash
# Windows
venv\Scripts\pip.exe install -r requirements.txt

# Mac/Linux
pip install -r requirements.txt
```

### Problem: Database errors
**Solution:** Run migrations
```bash
# Windows
venv\Scripts\python.exe manage.py migrate

# Mac/Linux
python manage.py migrate
```

### Problem: Batch file doesn't work
**Solution:** Your virtual environment might be corrupted. Recreate it:
```bash
# Delete old venv
Remove-Item -Recurse -Force venv  # Windows
rm -rf venv  # Mac/Linux

# Run setup again
setup.bat  # Windows
# Or follow manual setup steps for Mac/Linux
```

---

## 📱 Test Accounts

After running `setup_test_accounts.bat`:

| Role | Username | Password | Dashboard |
|------|----------|----------|-----------|
| **Admin** | admin | admin123 | `/admin-dashboard/` |
| **User** | testuser | user123 | `/my-dashboard/` |

---

## 🎨 Project Features

- Yellow-themed UI matching Velmoda Arts branding
- Separate admin and user dashboards
- Chat system (AI-ready)
- User authentication
- Multi-database support (SQLite/PostgreSQL/MySQL)
- Production-ready deployment configuration

---

## 📞 Need Help?

1. Check [README.md](README.md) for feature overview
2. Check [DEPLOYMENT.md](DEPLOYMENT.md) for deployment guides
3. Ask team members on Discord/Slack
4. Create a GitHub issue

---

**Happy Coding! 🚀**
