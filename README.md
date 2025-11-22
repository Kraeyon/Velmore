# Velmore Arts - Django Chat Application

A Django-based chat application with user authentication, admin/user dashboards, and room management.

---

## 🚀 Quick Start (After Cloning)

### PostgreSQL Setup (REQUIRED)

This project now uses **PostgreSQL** as the primary database. SQLite is disabled.

#### Step 1: Import Database Schema
1. Open **pgAdmin**
2. Create database: `postgres` or `Velmore_APPDEV`
3. Import: `Velmore_APPDEV.sql` using Query Tool
4. Verify tables are created

#### Step 2: Run Setup Script

```bash
setup_postgresql.bat
```

This will:
- Install PostgreSQL driver (psycopg2-binary)
- Create `.env` file for your credentials
- Test database connection
- Sync Django migrations
- Create test accounts

#### Step 3: Start Server

```bash
start_server.bat           # Start server at http://localhost:8000
```

**Manual Setup (Alternative):**

```bash
# 1. Copy environment file
copy .env.example .env

# 2. Edit .env with your PostgreSQL password
# DB_PASSWORD=your_password_here

# 3. Install dependencies
pip install -r requirements.txt

# 4. Migrate database
python manage.py migrate --fake-initial

# 5. Create test accounts
python create_test_users.py
```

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

**Current:** PostgreSQL (Required)

- Database script: `Velmore_APPDEV.sql`
- Import using pgAdmin Query Tool
- Configure credentials in `.env` file

**See:** [POSTGRESQL_SETUP.md](POSTGRESQL_SETUP.md) for detailed setup guide

Tables included:
- Customer & AdminStaff management
- Products & Orders
- Payments & Invoices
- AI Chat interactions
- Support tickets

---

## 🛠️ Useful Commands

```bash
# Create superuser manually
venv\Scripts\python.exe manage.py createsuperuser

# Run migrations
venv\Scripts\python.exe manage.py migrate

# Collect static files (for production)
venv\Scripts\python.exe manage.py collectstatic

# Run on different port
venv\Scripts\python.exe manage.py runserver 8080
```

---

## 🔧 Troubleshooting

**SSL Certificate Error during setup?**  
The `setup.bat` handles this automatically with `--trusted-host` flags.

**"Virtual environment not found"?**  
Run `setup.bat` first to create the venv folder.

**Port 8000 already in use?**  
```bash
venv\Scripts\python.exe manage.py runserver 8080
```

**Need to reset everything?**  
```bash
# Delete venv and db.sqlite3, then:
setup.bat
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

