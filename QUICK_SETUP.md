# 🚀 Quick Setup for Team Members

## Step-by-Step Setup (5 minutes)

### 1️⃣ Clone Repository
```powershell
git clone <repository-url>
cd appdev
```

### 2️⃣ Install Required Packages

**Using the virtual environment pip (recommended):**
```powershell
.\venv\Scripts\pip.exe install -r requirements.txt
```

**OR install key packages directly:**
```powershell
.\venv\Scripts\pip.exe install python-dotenv whitenoise psycopg2-binary
```

### 3️⃣ Create Your `.env` File
```powershell
Copy-Item .env.example .env
```

Then edit `.env` and set **YOUR** PostgreSQL password:
```
DB_PASSWORD=your_actual_password
```

### 4️⃣ Import Database in pgAdmin

1. Open **pgAdmin**
2. Right-click `postgres` database → **Query Tool**
3. Open File → Select `Velmore_APPDEV.sql`
4. Click **Execute** (F5)

### 5️⃣ Run Django Setup
```powershell
.\venv\Scripts\python.exe manage.py migrate --fake-initial
.\venv\Scripts\python.exe create_test_users.py
```

### 6️⃣ Start Server
```powershell
.\venv\Scripts\python.exe manage.py runserver
```

Visit: **http://localhost:8000**

---

## ⚡ Quick Commands Reference

### Daily Startup:
```powershell
# Pull latest code
git pull

# Update packages (if requirements.txt changed)
.\venv\Scripts\pip.exe install -r requirements.txt

# Start server
.\venv\Scripts\python.exe manage.py runserver
```

### Using Batch Scripts:
```powershell
# Start server (easiest)
.\start_server.bat

# Full PostgreSQL setup
.\setup_postgresql.bat
```

---

## 🔧 Fix Common Errors

### ❌ Error: "No module named 'dotenv'"
```powershell
.\venv\Scripts\pip.exe install python-dotenv
```

### ❌ Error: "No module named 'psycopg2'"
```powershell
.\venv\Scripts\pip.exe install psycopg2-binary
```

### ❌ Error: "Database connection failed"
```powershell
# Test your connection
.\venv\Scripts\python.exe test_postgresql.py
```

Fix checklist:
- [ ] PostgreSQL service is running (Windows Services)
- [ ] `.env` file exists with correct password
- [ ] Database imported in pgAdmin

### ❌ Error: "Table doesn't exist"
```powershell
.\venv\Scripts\python.exe manage.py migrate --fake-initial
```

---

## 🔑 Test Login Credentials

After running `create_test_users.py`:

**Admin:** `admin` / `admin123`  
**User:** `testuser` / `user123`

---

## 💡 Key Points

✅ Always use `.\venv\Scripts\pip.exe` or `.\venv\Scripts\python.exe`  
✅ Never commit your `.env` file (it's in .gitignore)  
✅ Each team member has their own `.env` with their own password  
✅ Pull before you code, test before you commit  

---

## 🆘 Nuclear Option (If Everything Breaks)

```powershell
# 1. Delete your .env file
Remove-Item .env

# 2. Recreate from template
Copy-Item .env.example .env

# 3. Edit .env with your password

# 4. Reinstall packages
.\venv\Scripts\pip.exe install -r requirements.txt

# 5. Test connection
.\venv\Scripts\python.exe test_postgresql.py

# 6. Re-run migrations
.\venv\Scripts\python.exe manage.py migrate --fake-initial

# 7. Start server
.\venv\Scripts\python.exe manage.py runserver
```

---

## 📚 Full Documentation

- **`README.md`** - Project overview
- **`POSTGRESQL_SETUP.md`** - Detailed database setup
- **`TEAM_SETUP.md`** - Complete team guide (this file's big brother)

---

**Need help? Check these files or ask your team lead!** 🎯
