# Velmoda Arts & Printing Services - Django Web Application

A modern, production-ready web application for managing printing services with built-in chat functionality and AI integration (coming soon).

---

## 🚨 JUST CLONED THIS REPO? START HERE!

If you just cloned or pulled this repository and scripts aren't working, you need to set up your environment first:

```bash
setup.bat
```

See **[FIRST_TIME_SETUP.md](FIRST_TIME_SETUP.md)** for troubleshooting.

---

## ✨ Features

- ✅ **User Authentication**: Beautiful login and registration UI with yellow-themed design
- ✅ **Dual Dashboards**: Separate interfaces for admins and regular users
- ✅ **Admin Console**: System-wide management with statistics and controls
- ✅ **User Dashboard**: Personalized dashboard for each user
- ✅ **Chat System**: Message and room management (AI integration ready)
- ✅ **Django Admin Panel**: Full-featured admin interface
- ✅ **Multi-Database Support**: SQLite, PostgreSQL, MySQL
- ✅ **Deployment Ready**: Configured for production deployment
- 🔜 **AI Chat Integration**: Prepared for future AI implementation

## 🗄️ Database Support

This application supports three database engines:

| Database | Best For | Setup Required |
|----------|----------|----------------|
| **SQLite** | Development, Testing | ✅ None (default) |
| **PostgreSQL** | Production, Deployment | Install PostgreSQL |
| **MySQL** | Alternative Production | Install MySQL |

**To switch databases:** Update `.env` file (see [DEPLOYMENT.md](DEPLOYMENT.md))

## 📁 Project Structure

```
appdev/
├── chat/                   # Main application
│   ├── models/            # Database models (Message, Room)
│   ├── views/             # View functions (admin/user dashboards)
│   ├── templates/         # HTML templates with yellow theme
│   ├── urls/              # URL routing
│   └── admin.py           # Admin configuration
├── mysite/                # Django project settings
│   └── settings.py        # Multi-database configuration
├── static/                # CSS, JS, images
├── .env.example           # Environment variables template
├── DEPLOYMENT.md          # Full deployment guide
└── manage.py              # Django management script
```

## 🚀 Quick Start

### For First-Time Setup (New Clone)

**Windows - Just run this:**
```bash
setup.bat
```

This will automatically:
- Create virtual environment
- Install all dependencies
- Set up the database

**Then create test accounts:**
```bash
setup_test_accounts.bat
```

**Start the server:**
```bash
start_server.bat
```

---

### Manual Setup (All Platforms)

### 1. Create Virtual Environment

```bash
# Windows
python -m venv venv

# Mac/Linux
python3 -m venv venv
```

### 2. Activate Virtual Environment

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment (Optional)

Copy `.env.example` to `.env` and customize if needed:
```bash
# Windows
copy .env.example .env

# Mac/Linux
cp .env.example .env
```

Default uses SQLite - no configuration needed!

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Test Accounts

**Option A:** Run the setup script (Windows):
```bash
setup_test_accounts.bat
```

**Option B:** Create your own admin:
```bash
python manage.py createsuperuser
```

### 7. Start Development Server

```bash
python manage.py runserver
```

**Or use the helper script:**
```bash
start_server.bat
```

Visit: **http://localhost:8000**

---

## 🔑 Test Accounts

After running `setup_test_accounts.bat`:

**Admin Account** (Admin Dashboard):
- Username: `admin`
- Password: `admin123`
- Access: `/admin-dashboard/`

**Regular User** (User Dashboard):
- Username: `testuser`
- Password: `user123`
- Access: `/my-dashboard/`

## 📍 URLs

| Page | URL | Access |
|------|-----|--------|
| **Home** | `/` | Auto-redirects based on user type |
| **Login** | `/login/` | Public |
| **Register** | `/register/` | Public |
| **User Dashboard** | `/my-dashboard/` | Regular users |
| **Admin Dashboard** | `/admin-dashboard/` | Admins only |
| **Chat** | `/chat/` | Logged in users |
| **Rooms** | `/rooms/` | Logged in users |
| **Django Admin** | `/admin/` | Admins only |

## 🎨 Design & Features

The application features a professional yellow and black color scheme:
- **Primary:** `#F5B800` (Golden Yellow)
- **Secondary:** `#C69320` (Dark Gold)
- **Accent:** `#1a1a1a` (Almost Black)

**Two distinct interfaces:**
- **Admin Console:** System-wide management and statistics
- **User Dashboard:** Personalized user experience

---

## � Future Enhancements

1. **AI Chat Integration**: OpenAI/Claude ready, `is_ai_response` field prepared
2. **Real-time Chat**: WebSocket support with Django Channels
3. **File Uploads**: Images and documents
4. **Order Management**: Track printing orders
5. **Inventory System**: Manage printing supplies
6. **Sales Reports**: Generate business analytics

---

## 📄 License

This project is for educational purposes.

---

**Built with ❤️ for Velmoda Arts & Printing Services**

### User (Django built-in)
- Handles authentication
- `is_staff` flag determines admin access

### Room
- `name`: Room name
- `description`: Room description
- `created_at`: Creation timestamp
- `created_by`: User who created the room (ForeignKey)

### Message
- `room`: Associated room (ForeignKey, optional)
- `user`: Message author (ForeignKey)
- `content`: Message text
- `timestamp`: When message was sent
- `is_ai_response`: Flag for AI-generated messages (for future use)

---

## 🔄 Switching Databases

### To PostgreSQL (Recommended for Production)

1. **Install PostgreSQL**
2. **Run helper script:**
   ```bash
   switch_to_postgresql.bat
   ```
3. **Or manually:**
   ```bash
   # Update .env file
   DATABASE_ENGINE=postgresql
   DB_NAME=velmoda_db
   DB_USER=postgres
   DB_PASSWORD=your_password
   
   # Install driver
   pip install psycopg2-binary
   
   # Migrate
   python manage.py migrate
   ```

### To MySQL

1. **Install MySQL**
2. **Run helper script:**
   ```bash
   switch_to_mysql.bat
   ```
3. **Or manually:**
   ```bash
   # Update .env file
   DATABASE_ENGINE=mysql
   DB_NAME=velmoda_db
   DB_USER=root
   DB_PASSWORD=your_password
   
   # Install driver
   pip install mysqlclient
   
   # Migrate
   python manage.py migrate
   ```

**See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed migration guide**

---

## ☁️ Deployment

This application is ready to deploy! See **[DEPLOYMENT.md](DEPLOYMENT.md)** for:

- Step-by-step deployment guides for popular platforms
- Database migration instructions
- Security best practices
- Platform comparisons and recommendations

**Supported Platforms:**
- Railway (Recommended for beginners)
- Heroku
- DigitalOcean
- Render
- PythonAnywhere

**Quick Deploy:**
```bash
# Collect static files
python manage.py collectstatic

# Check deployment readiness
python manage.py check --deploy
```

## Future Enhancements

1. **AI Chat Integration**: Integrate with OpenAI or similar AI service
2. **Real-time Chat**: WebSocket support for live messaging
3. **File Uploads**: Support for images and documents
4. **Order Management**: Track printing orders
5. **Inventory System**: Manage printing supplies
6. **Sales Reports**: Generate business analytics

## Development Notes

- The chat AI integration placeholder is ready - just need to add AI service
- All models use proper relationships and are prepared for scaling
- Admin panel is configured for easy content management
- Responsive design works on mobile and desktop

## License

This project is for educational purposes.
