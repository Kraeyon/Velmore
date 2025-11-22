# Velmore Arts - Django Chat Application

A Django-based chat application with user authentication, admin/user dashboards, and room management.

---

# Velmore Arts - Django Chat Application

A Django-based chat application with PostgreSQL database, user authentication, and admin/user dashboards.

---

## 🚀 Quick Start (5 Minutes)

### For Team Members Cloning This Repo:

**1. Clone and Navigate**
```powershell
git clone <repository-url>
cd appdev
```

**2. Run Setup Script**
```powershell
.\setup.bat
```

This will:
- Create virtual environment
- Install all packages (Django, psycopg2, python-dotenv, etc.)
- Create `.env` file (you'll need to add your PostgreSQL password)
- Guide you through database import
- Test connection
- Run migrations
- Create test accounts

**3. Start Server**
```powershell
.\start_server.bat
```

Visit: **http://localhost:8000/login/**

---

## 🔑 Test Accounts

**Admin:** `admin` / `admin123` → Admin Dashboard  
**User:** `testuser` / `user123` → User Dashboard

---

## 🗄️ Database Setup Details

### Prerequisites
- PostgreSQL 17+ installed
- pgAdmin running

### Import Database Schema
1. Open **pgAdmin**
2. Right-click `postgres` database → **Query Tool**
3. Open File → Select **`Velmore_APPDEV.sql`**
4. Click **Execute** (F5)
5. Verify tables created under **Schemas → public → Tables**

### Configure Environment
Edit **`.env`** file with your PostgreSQL credentials:
```
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_actual_password_here
DB_HOST=localhost
DB_PORT=5432
```

⚠️ **Never commit the `.env` file** - it's in `.gitignore`

---

## 📋 What You Get

✅ User Authentication (Login/Register)  
✅ Admin Dashboard (system management)  
✅ User Dashboard (personalized)  
✅ Chat System with rooms  
✅ Multi-database support (SQLite, PostgreSQL, MySQL)  
✅ Deployment ready  

---

## 🔑 Test Accounts

After running `setup_test_accounts.bat`:

**Admin:**
- Username: `admin`
- Password: `admin123`
- Dashboard: http://localhost:8000/admin-dashboard/

**Test User:**
- Username: `testuser`
- Password: `user123`
- Dashboard: http://localhost:8000/my-dashboard/

---

## 📁 Project Structure

```
appdev/
├── chat/              # Main application
│   ├── models/        # Database models
│   ├── views/         # View logic
│   ├── templates/     # HTML templates
│   └── urls/          # URL routing
├── mysite/            # Django settings
├── static/            # CSS, JS, images
├── venv/              # Virtual environment (created by setup.bat)
└── manage.py          # Django CLI
```

---

## 🗄️ Database

**PostgreSQL Database** (Required)

Tables included in `Velmore_APPDEV.sql`:
- `adminstaff` - Admin accounts
- `customer` - Customer accounts  
- `product` - Product catalog
- `order` & `orderitem` - Order management
- `invoice` & `payment` - Financial records
- `aichatinteraction` - AI chat history
- `customersupportticket` - Support system
- `designtemplate` - Design files
- `productreview` - Reviews

---

## 🔧 Troubleshooting

### ❌ "No module named 'dotenv'" or "No module named 'whitenoise'"

**Solution: Install packages in virtual environment**

```powershell
# Make sure you're in the project folder
cd appdev

# Install all required packages
.\venv\Scripts\pip.exe install -r requirements.txt
```

**Or install individually:**
```powershell
.\venv\Scripts\pip.exe install python-dotenv whitenoise psycopg2-binary
```

**Important:** Always use `.\venv\Scripts\pip.exe` not just `pip`!

### ❌ "Database connection failed"
1. Check PostgreSQL service is running (Windows Services)
2. Verify password in `.env` file
3. Test: `.\venv\Scripts\python.exe test_postgresql.py`

### ❌ "Table doesn't exist"
```powershell
.\venv\Scripts\python.exe manage.py migrate --fake-initial
```

### ❌ Port 8000 already in use
```powershell
.\venv\Scripts\python.exe manage.py runserver 8080
```

---

## � Daily Development Workflow

```powershell
# Pull latest changes
git pull

# Update packages (if requirements changed)
.\venv\Scripts\pip.exe install -r requirements.txt

# Start server
.\start_server.bat
```

---

## 🗂️ Project Structure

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

