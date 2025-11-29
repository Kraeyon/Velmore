# Velmore Arts - Django Web Application

A comprehensive Django-based web application for Velmore Arts & Printing Services with PostgreSQL database, user authentication, admin dashboard, chat system, and inventory management.

---

## 🚀 Quick Start (3 Steps)

### 1. Clone & Setup
```powershell
git clone <repository-url>
cd appdev
.\setup.bat
```

The setup script will:
- ✅ Create virtual environment
- ✅ Install all packages
- ✅ Create `.env` file
- ✅ Guide you through database setup
- ✅ Run migrations
- ✅ Create test accounts

### 2. Configure Database

**Option A: Neon Cloud Database (Recommended)**

1. Go to [console.neon.tech](https://console.neon.tech)
2. Create a new project (or use existing)
3. Copy the connection string from the dashboard
4. Edit `.env` and set:
```
DATABASE_URL=postgresql://username:password@ep-xxx.region.aws.neon.tech/neondb?sslmode=require
```

**Option B: Local PostgreSQL**

Edit `.env` file with your PostgreSQL password:
```
DB_PASSWORD=your_actual_postgresql_password
```

In pgAdmin:
1. Open **pgAdmin**
2. Right-click `postgres` database → **Query Tool**
3. Open File → Select `Velmore_APPDEV.sql`
4. Click **Execute** (F5)

### 3. Start Server
```powershell
.\start_server.bat
```

Visit: **http://localhost:8000**

---

## 🔑 Test Accounts

**Admin:**
- Username: `admin`
- Password: `admin123`
- Access: http://localhost:8000/admin-dashboard/

**User:**
- Username: `testuser`
- Password: `user123`
- Access: http://localhost:8000/

---

## ✨ Features

### User Features
- 🔐 User Registration & Login
- 📱 Responsive Homepage
- 🛍️ Product Catalog
- 📞 Contact Form
- 💬 Customer Support Chat

### Admin Features
- 📊 Real-time Dashboard with Statistics
- 📦 Order Management
- 📋 Inventory Management
- 💬 Admin Chat System
- 📈 Sales Analytics
- 📝 Activity Logs
- 👥 Customer Management

### Technical Features
- 🗄️ PostgreSQL Database
- 🔒 Secure Authentication
- 📱 Responsive Design
- 🎨 Modern UI (Golden Yellow Theme)
- 🚀 Production Ready

---

## 📁 Project Structure

```
appdev/
├── chat/                  # Main application
│   ├── models/           # Database models
│   ├── views/            # View logic
│   ├── templates/        # HTML templates
│   ├── urls/             # URL routing
│   └── forms.py          # Form definitions
├── mysite/               # Django settings
├── static/               # CSS, JS, images
├── venv/                 # Virtual environment
├── manage.py             # Django CLI
├── requirements.txt      # Python dependencies
├── .env                  # Environment config (not in Git)
├── .env.example          # Config template
├── setup.bat             # Setup script
└── start_server.bat      # Start server script
```

---

## 🗄️ Database

**PostgreSQL Tables:**
- `adminstaff` - Admin accounts
- `customer` - Customer records
- `booking` - Order bookings
- `inventoryproduct` - Inventory items
- `service` - Available services
- `systemlog` - Activity logs
- `chat_room` - Chat rooms
- `chat_message` - Chat messages
- `chat_product` - Product catalog

---

## 📝 Daily Workflow

```powershell
# Pull latest changes
git pull

# Update packages (if requirements changed)
.\venv\Scripts\pip.exe install -r requirements.txt

# Start server
.\start_server.bat
```

---

## 🔧 Troubleshooting

### ❌ "No module named 'dotenv'"

**Cause:** Packages installed globally instead of in virtual environment

**Fix:**
```powershell
.\venv\Scripts\pip.exe install -r requirements.txt
```

**Remember:** Always use `.\venv\Scripts\pip.exe`, never just `pip`!

### ❌ "Database connection failed"

**Check:**
1. PostgreSQL service is running (Windows Services)
2. Password in `.env` is correct
3. Database was imported in pgAdmin

**Test:**
```powershell
.\venv\Scripts\python.exe test_postgresql.py
```

### ❌ "Table doesn't exist"

```powershell
.\venv\Scripts\python.exe manage.py migrate --fake-initial
```

### ❌ Port 8000 already in use

```powershell
.\venv\Scripts\python.exe manage.py runserver 8080
```

---

## 🎨 Design Theme

- Primary: `#F5B800` (Golden Yellow)
- Secondary: `#C69320` (Dark Gold)
- Accent: `#1a1a1a` (Almost Black)
- Professional, modern, and accessible design

---

## 🚀 Tech Stack

- **Backend:** Django 5.1.3
- **Database:** PostgreSQL (Neon Cloud or Local)
- **Frontend:** HTML5, CSS3, JavaScript
- **Styling:** Custom CSS with Tailwind utilities
- **Authentication:** Django Auth System
- **Deployment:** Railway/Heroku/Render ready

---

## 📦 Key Dependencies

- Django 5.2.7
- psycopg2-binary (PostgreSQL adapter)
- dj-database-url (Neon/DATABASE_URL support)
- python-dotenv (Environment variables)
- whitenoise (Static file serving)
- Pillow (Image handling)

---

## 🔒 Security

- Environment variables for sensitive data
- CSRF protection enabled
- SQL injection prevention via Django ORM
- Password hashing with Django's built-in system
- Staff-only access for admin features

---

## 📄 Important Files

| File | Purpose |
|------|---------|
| `setup.bat` | First-time setup |
| `start_server.bat` | Start dev server |
| `.env` | Your config (NOT in Git) |
| `.env.example` | Config template (in Git) |
| `Velmore_APPDEV.sql` | Database schema |
| `requirements.txt` | Python packages |

---

## 🤝 Contributing

1. Pull latest changes: `git pull`
2. Create feature branch: `git checkout -b feature-name`
3. Make changes and test locally
4. Commit: `git commit -m "Description"`
5. Push: `git push origin feature-name`

---

## 📞 Support

For issues or questions:
1. Check this README
2. Review error messages carefully
3. Check `.env` configuration
4. Verify PostgreSQL is running
5. Contact team lead

---

**Built for Velmore Arts & Printing Services** 🎨
