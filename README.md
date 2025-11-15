# Velmoda Arts - Django Chat Application

A Django-based chat application with user authentication, admin/user dashboards, and room management.

---

## 🚀 Quick Start (After Cloning)

### Just cloned this repo? Run this:

```bash
setup.bat
```

**That's it!** This creates your virtual environment, installs dependencies, and sets up the database.

Then:

```bash
setup_test_accounts.bat    # Creates admin and test user
start_server.bat           # Start server at http://localhost:8000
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

## 🗄️ Database Options

**Default:** SQLite (perfect for development)

**For production:** See [DEPLOYMENT.md](DEPLOYMENT.md) for PostgreSQL setup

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

**Built for Velmoda Arts & Printing Services**

