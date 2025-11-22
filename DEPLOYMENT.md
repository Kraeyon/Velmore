# 🚀 Deployment Guide

## 📋 Quick Checklist

- [ ] Use PostgreSQL (not SQLite) for production
- [ ] Set `DEBUG=False` in `.env`
- [ ] Set strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Run `python manage.py collectstatic`
- [ ] Run `python manage.py migrate` on production DB

---

## 🗄️ Switch to PostgreSQL

### 1. Install PostgreSQL & Create Database
```sql
CREATE DATABASE velmore_arts_db;
```

### 2. Update `.env`
```env
DATABASE_ENGINE=postgresql
DB_NAME=velmore_arts_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 3. Install Driver & Migrate
```bash
venv\Scripts\pip.exe install psycopg2-binary
venv\Scripts\python.exe manage.py migrate
venv\Scripts\python.exe manage.py createsuperuser
```

---

## 🌐 Deploy to Railway (Recommended - Free Tier)

1. **Push to GitHub**
2. **Go to [Railway.app](https://railway.app)** → Sign up
3. **New Project** → Deploy from GitHub → Select your repo
4. **Add PostgreSQL** → New → Database → PostgreSQL
5. **Set Variables** (in Railway dashboard):
   ```
   DEBUG=False
   SECRET_KEY=your-secret-key-here
   ALLOWED_HOSTS=your-app.railway.app
   ```
6. **Deploy** - Railway auto-detects Django!

---

## 🔒 Security for Production

**Generate a secure SECRET_KEY:**
```python
import secrets
print(secrets.token_urlsafe(50))
```

**Update `.env`:**
```env
DEBUG=False
SECRET_KEY=your-generated-secret-key
ALLOWED_HOSTS=yourdomain.com
DATABASE_ENGINE=postgresql
```

---

## 📚 Other Platforms

- **Render**: Similar to Railway, free tier available
- **Heroku**: Popular, starts at $5/month
- **PythonAnywhere**: Beginner-friendly
- **DigitalOcean**: More control, requires setup

---

## 🆘 Common Issues

**Static files not loading?**
```bash
venv\Scripts\python.exe manage.py collectstatic
```

**Database connection error?**
- Check `.env` credentials
- Verify database is running
- Check firewall settings

**Need to check deployment readiness?**
```bash
venv\Scripts\python.exe manage.py check --deploy
```

---

**That's it!** Your app is ready to deploy 🎉
