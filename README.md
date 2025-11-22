# Velmore Arts - Django Chat Application# Velmore Arts - Django Chat Application# Velmore Arts - Django Chat Application



Django-based chat application with PostgreSQL, user authentication, and admin/user dashboards.



---A Django-based chat application with PostgreSQL database, user authentication, and admin/user dashboards.A Django-based chat application with user authentication, admin/user dashboards, and room management.



## 🚀 Quick Setup (3 Steps)



### 1. Clone & Setup------

```powershell

git clone <repository-url>

cd appdev

.\setup.bat## ⚠️ COMMON ERROR FIX# Velmore Arts - Django Chat Application

```



The setup script will:

- ✅ Delete old venv (if exists) for fresh install### "ModuleNotFoundError: No module named 'dotenv'"A Django-based chat application with PostgreSQL database, user authentication, and admin/user dashboards.

- ✅ Create new virtual environment

- ✅ Install ALL packages correctly

- ✅ Create `.env` file (you'll set your password)

- ✅ Guide you through PostgreSQL import**This means you used `pip install` instead of `.\venv\Scripts\pip.exe install`!**---

- ✅ Test database connection

- ✅ Run migrations

- ✅ Create test accounts

**Quick Fix (Run this ONE command):**## 🚀 Quick Start (5 Minutes)

### 2. In pgAdmin (when prompted)

1. Open **pgAdmin**```powershell

2. Right-click `postgres` → **Query Tool**

3. Open File → `Velmore_APPDEV.sql`.\venv\Scripts\pip.exe install python-dotenv whitenoise psycopg2-binary### For Team Members Cloning This Repo:

4. Execute (F5)

```

### 3. Start Server

```powershell**1. Clone and Navigate**

.\start_server.bat

```**Or use the fix script:**```powershell



Visit: **http://localhost:8000**```powershellgit clone <repository-url>



---.\fix_modules.batcd appdev



## 🔑 Login``````



**Admin:** `admin` / `admin123`  

**User:** `testuser` / `user123`

**Then start the server:****2. Run Setup Script**

---

```powershell```powershell

## 🔧 If You Get Errors

.\start_server.bat.\setup.bat

### "No module named 'dotenv'" 

``````

You probably ran `pip install` instead of using `setup.bat`.



**Fix:**

```powershell---This will:

.\setup.bat

```- Create virtual environment



This deletes venv and reinstalls everything fresh.## 🚀 Quick Start Guide- Install all packages (Django, psycopg2, python-dotenv, etc.)



---- Create `.env` file (you'll need to add your PostgreSQL password)



### "Database connection failed"### 1. Clone Repository- Guide you through database import



1. Check PostgreSQL is running (Windows Services)```powershell- Test connection

2. Check password in `.env`

3. Run: `.\venv\Scripts\python.exe test_postgresql.py`git clone <repository-url>- Run migrations



---cd appdev- Create test accounts



### "Table doesn't exist"```



```powershell**3. Start Server**

.\venv\Scripts\python.exe manage.py migrate --fake-initial

```### 2. Run Setup```powershell



---```powershell.\start_server.bat



## 📝 Daily Workflow.\setup.bat```



```powershell```

git pull

.\start_server.batVisit: **http://localhost:8000/login/**

```

This will:

If `requirements.txt` changed:

```powershell- Create virtual environment---

.\setup.bat

```- Install all packages CORRECTLY



---- Create `.env` file## 🔑 Test Accounts



## 📂 Files- Guide you through database setup



| File | Purpose |**Admin:** `admin` / `admin123` → Admin Dashboard  

|------|---------|

| `setup.bat` | Complete fresh setup |### 3. Edit `.env` File**User:** `testuser` / `user123` → User Dashboard

| `start_server.bat` | Start server |

| `.env` | Your config (NOT in Git) |```powershell

| `.env.example` | Template (in Git) |

| `Velmore_APPDEV.sql` | Database schema |notepad .env---



---```



## 🗄️ Database## 🗄️ Database Setup Details



PostgreSQL with these tables:Change this line:

- adminstaff, customer

- product, order, orderitem```### Prerequisites

- invoice, payment

- aichatinteractionDB_PASSWORD=your_actual_postgresql_password- PostgreSQL 17+ installed

- customersupportticket

- designtemplate, productreview```- pgAdmin running



---



**Built for Velmore Arts & Printing Services**### 4. Import Database in pgAdmin### Import Database Schema


1. Open **pgAdmin**1. Open **pgAdmin**

2. Right-click `postgres` database → **Query Tool**2. Right-click `postgres` database → **Query Tool**

3. Open File → `Velmore_APPDEV.sql`3. Open File → Select **`Velmore_APPDEV.sql`**

4. Click **Execute** (F5)4. Click **Execute** (F5)

5. Verify tables created under **Schemas → public → Tables**

### 5. Start Server

```powershell### Configure Environment

.\start_server.batEdit **`.env`** file with your PostgreSQL credentials:

``````

DB_NAME=postgres

Visit: **http://localhost:8000**DB_USER=postgres

DB_PASSWORD=your_actual_password_here

---DB_HOST=localhost

DB_PORT=5432

## 🔑 Login Credentials```



**Admin Account:**⚠️ **Never commit the `.env` file** - it's in `.gitignore`

- Username: `admin`

- Password: `admin123`---



**Test User:**## 📋 What You Get

- Username: `testuser`

- Password: `user123`✅ User Authentication (Login/Register)  

✅ Admin Dashboard (system management)  

---✅ User Dashboard (personalized)  

✅ Chat System with rooms  

## 📝 Daily Workflow✅ Multi-database support (SQLite, PostgreSQL, MySQL)  

✅ Deployment ready  

```powershell

# Pull latest code---

git pull

## 🔑 Test Accounts

# If requirements.txt changed, reinstall packages

.\venv\Scripts\pip.exe install -r requirements.txtAfter running `setup_test_accounts.bat`:



# Start server**Admin:**

.\start_server.bat- Username: `admin`

```- Password: `admin123`

- Dashboard: http://localhost:8000/admin-dashboard/

---

**Test User:**

## 🔧 Troubleshooting- Username: `testuser`

- Password: `user123`

### ❌ "No module named 'dotenv'" or "No module named 'whitenoise'"- Dashboard: http://localhost:8000/my-dashboard/



**Cause:** You used `pip install` which installs globally, NOT in venv!---



**Fix:**## 📁 Project Structure

```powershell

.\venv\Scripts\pip.exe install python-dotenv whitenoise psycopg2-binary```

```appdev/

├── chat/              # Main application

**Or run:**│   ├── models/        # Database models

```powershell│   ├── views/         # View logic

.\fix_modules.bat│   ├── templates/     # HTML templates

```│   └── urls/          # URL routing

├── mysite/            # Django settings

**Remember:** Always use `.\venv\Scripts\pip.exe`, never just `pip`!├── static/            # CSS, JS, images

├── venv/              # Virtual environment (created by setup.bat)

---└── manage.py          # Django CLI

```

### ❌ "Database connection failed"

---

**Check:**

1. PostgreSQL service is running (Windows Services)## 🗄️ Database

2. Password in `.env` is correct

3. Database was imported in pgAdmin**PostgreSQL Database** (Required)



**Test:**Tables included in `Velmore_APPDEV.sql`:

```powershell- `adminstaff` - Admin accounts

.\venv\Scripts\python.exe test_postgresql.py- `customer` - Customer accounts  

```- `product` - Product catalog

- `order` & `orderitem` - Order management

---- `invoice` & `payment` - Financial records

- `aichatinteraction` - AI chat history

### ❌ "Table doesn't exist" errors- `customersupportticket` - Support system

- `designtemplate` - Design files

```powershell- `productreview` - Reviews

.\venv\Scripts\python.exe manage.py migrate --fake-initial

```---



---## 🔧 Troubleshooting



### ❌ Port 8000 already in use### ❌ "No module named 'dotenv'" or "No module named 'whitenoise'"



```powershell**Solution: Install packages in virtual environment**

.\venv\Scripts\python.exe manage.py runserver 8080

``````powershell

# Make sure you're in the project folder

---cd appdev



## 🗄️ Database Schema# Install all required packages

.\venv\Scripts\pip.exe install -r requirements.txt

PostgreSQL tables in `Velmore_APPDEV.sql`:```

- `adminstaff` - Admin accounts

- `customer` - Customer accounts**Or install individually:**

- `product` - Product catalog```powershell

- `order` & `orderitem` - Orders.\venv\Scripts\pip.exe install python-dotenv whitenoise psycopg2-binary

- `invoice` & `payment` - Billing```

- `aichatinteraction` - AI chat logs

- `customersupportticket` - Support tickets**Important:** Always use `.\venv\Scripts\pip.exe` not just `pip`!

- `designtemplate` - Design files

- `productreview` - Reviews### ❌ "Database connection failed"

1. Check PostgreSQL service is running (Windows Services)

---2. Verify password in `.env` file

3. Test: `.\venv\Scripts\python.exe test_postgresql.py`

## 📂 Important Files

### ❌ "Table doesn't exist"

| File | Purpose |```powershell

|------|---------|.\venv\Scripts\python.exe manage.py migrate --fake-initial

| `setup.bat` | First-time setup |```

| `start_server.bat` | Start dev server |

| `fix_modules.bat` | Fix missing module errors |### ❌ Port 8000 already in use

| `.env.example` | Config template (committed to Git) |```powershell

| `.env` | Your actual config (NOT in Git) |.\venv\Scripts\python.exe manage.py runserver 8080

| `Velmore_APPDEV.sql` | Database schema |```

| `requirements.txt` | Python packages |

---

---

## � Daily Development Workflow

## 🚀 Deployment

```powershell

See [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment.# Pull latest changes

git pull

---

# Update packages (if requirements changed)

## 🎨 Design Theme.\venv\Scripts\pip.exe install -r requirements.txt



- Primary: `#F5B800` (Golden Yellow)# Start server

- Secondary: `#C69320` (Dark Gold).\start_server.bat

- Accent: `#1a1a1a` (Almost Black)```



------



**Built for Velmore Arts & Printing Services**## 🗂️ Project Structure


```
appdev/
├── setup.bat              # One-time setup script
├── start_server.bat       # Start development server
├── Velmore_APPDEV.sql     # PostgreSQL database schema
├── .env.example           # Environment template
├── .env                   # Your local config (not in Git)
├── requirements.txt       # Python dependencies
├── manage.py              # Django CLI
├── mysite/                # Django settings
├── chat/                  # Main app (models, views, templates)
└── static/                # CSS, JS, images
```

---

## 🚀 Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment guide.

Quick summary:
1. Switch to PostgreSQL
2. Set `DEBUG=False`
3. Configure environment variables
4. Deploy to Railway/Heroku/Render

---

## 📄 Files in This Project

- `README.md` - This file
- `DEPLOYMENT.md` - Production deployment guide
- `.env.example` - Environment variables template
- `setup.bat` - Initial setup script
- `setup_test_accounts.bat` - Create test accounts
- `start_server.bat` - Start development server
- `requirements.txt` - Python dependencies

---

## 🎨 Design

Professional yellow/black theme:
- Primary: `#F5B800` (Golden Yellow)
- Secondary: `#C69320` (Dark Gold)
- Accent: `#1a1a1a` (Almost Black)

---

**Built for Velmore Arts & Printing Services**

