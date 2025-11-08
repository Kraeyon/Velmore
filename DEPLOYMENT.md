# 🚀 Deployment Guide - Velmoda Arts

## 📋 Pre-Deployment Checklist

- [ ] Choose hosting platform
- [ ] Choose database (PostgreSQL recommended)
- [ ] Set up environment variables
- [ ] Test application locally with production settings
- [ ] Set up domain name (optional)
- [ ] Configure email settings (for password resets)

---

## 🗄️ Database Migration Guide

### Switching from SQLite to PostgreSQL

#### 1. **Install PostgreSQL locally (for testing)**

**Windows:**
- Download from: https://www.postgresql.org/download/windows/
- Install PostgreSQL
- Remember your password!

**Create Database:**
```sql
CREATE DATABASE velmoda_db;
CREATE USER velmoda_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE velmoda_db TO velmoda_user;
```

#### 2. **Update Environment Variables**

Create/update `.env` file:
```env
DATABASE_ENGINE=postgresql
DB_NAME=velmoda_db
DB_USER=velmoda_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

#### 3. **Install PostgreSQL Driver**

```bash
pip install psycopg2-binary
```

#### 4. **Run Migrations**

```bash
python manage.py migrate
python manage.py createsuperuser
```

#### 5. **Optional: Transfer Data from SQLite**

```bash
# Export data from SQLite
python manage.py dumpdata --natural-foreign --natural-primary -e contenttypes -e auth.Permission --indent 2 > data.json

# Switch to PostgreSQL in .env
# Import data to PostgreSQL
python manage.py loaddata data.json
```

---

### Switching to MySQL

#### 1. **Install MySQL**

**Windows:**
- Download from: https://dev.mysql.com/downloads/installer/
- Install MySQL Server
- Use MySQL Workbench for management

**Create Database:**
```sql
CREATE DATABASE velmoda_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'velmoda_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON velmoda_db.* TO 'velmoda_user'@'localhost';
FLUSH PRIVILEGES;
```

#### 2. **Update Environment Variables**

```env
DATABASE_ENGINE=mysql
DB_NAME=velmoda_db
DB_USER=velmoda_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
```

#### 3. **Install MySQL Driver**

```bash
pip install mysqlclient
```

#### 4. **Run Migrations**

```bash
python manage.py migrate
python manage.py createsuperuser
```

---

## ☁️ Deployment Platforms

### **Option 1: Railway (Recommended for Beginners)**

**Pros:** Easy setup, free tier, PostgreSQL included
**Steps:**
1. Create account at https://railway.app
2. Click "New Project" → "Deploy from GitHub repo"
3. Connect your GitHub repository
4. Add PostgreSQL database from Railway dashboard
5. Set environment variables in Railway dashboard:
   ```
   DEBUG=False
   SECRET_KEY=<generate-new-key>
   ALLOWED_HOSTS=your-app.railway.app
   DATABASE_ENGINE=postgresql
   ```
6. Railway auto-configures database connection
7. Deploy!

**Cost:** Free tier includes 500 hours/month

---

### **Option 2: Heroku**

**Pros:** Popular, well-documented, PostgreSQL included
**Steps:**
1. Create account at https://heroku.com
2. Install Heroku CLI
3. Create new app:
   ```bash
   heroku create velmoda-arts
   heroku addons:create heroku-postgresql:mini
   ```
4. Set environment variables:
   ```bash
   heroku config:set DEBUG=False
   heroku config:set SECRET_KEY=<your-secret-key>
   ```
5. Add `Procfile`:
   ```
   web: gunicorn mysite.wsgi --log-file -
   ```
6. Deploy:
   ```bash
   git push heroku main
   heroku run python manage.py migrate
   heroku run python manage.py createsuperuser
   ```

**Cost:** Starting at $5/month

---

### **Option 3: DigitalOcean App Platform**

**Pros:** Good performance, scalable
**Steps:**
1. Create account at https://digitalocean.com
2. Create new App → Choose GitHub repository
3. Add PostgreSQL database
4. Set environment variables
5. Deploy

**Cost:** Starting at $5/month (app) + $15/month (database)

---

### **Option 4: PythonAnywhere**

**Pros:** Beginner-friendly, MySQL included in free tier
**Steps:**
1. Create account at https://pythonanywhere.com
2. Upload code via Git or web interface
3. Configure web app in dashboard
4. Set up MySQL database (included in free tier)
5. Configure WSGI file

**Cost:** Free tier available, paid plans from $5/month

---

### **Option 5: Render**

**Pros:** Free tier, PostgreSQL included, auto-deploy
**Steps:**
1. Create account at https://render.com
2. New Web Service → Connect GitHub
3. Add PostgreSQL database
4. Set environment variables
5. Auto-deploys on Git push

**Cost:** Free tier available (with limitations)

---

## 🔧 Production Configuration

### 1. **Generate New Secret Key**

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### 2. **Collect Static Files**

```bash
python manage.py collectstatic
```

### 3. **Test Production Settings Locally**

```bash
# Set environment variables
set DEBUG=False
set SECRET_KEY=your-production-key

# Test
python manage.py check --deploy
```

---

## 🔒 Security Best Practices

1. **Never commit `.env` file** to Git
2. **Use strong SECRET_KEY** in production
3. **Set DEBUG=False** in production
4. **Configure ALLOWED_HOSTS** with your domain
5. **Use HTTPS** (SSL certificate)
6. **Set up regular database backups**
7. **Keep dependencies updated:** `pip list --outdated`

---

## 📊 Recommended Setup by Use Case

| Use Case | Database | Hosting | Cost |
|----------|----------|---------|------|
| **School Project** | SQLite | Free tier (Railway/Render) | $0 |
| **Portfolio/Demo** | PostgreSQL | Railway/Render | $0-5/mo |
| **Small Business** | PostgreSQL | Heroku/DigitalOcean | $20-30/mo |
| **Production App** | PostgreSQL | DigitalOcean/AWS | $50+/mo |

---

## 🆘 Troubleshooting

**Database connection errors:**
- Check credentials in `.env`
- Verify database is running
- Check firewall settings
- Verify host/port are correct

**Static files not loading:**
```bash
python manage.py collectstatic
```
Make sure `whitenoise` is installed

**Migration errors:**
```bash
python manage.py migrate --run-syncdb
```

---

## 📞 Next Steps

1. Choose your database (PostgreSQL recommended)
2. Test database connection locally
3. Choose hosting platform
4. Follow deployment guide for chosen platform
5. Set up custom domain (optional)
6. Configure email for password resets
7. Set up monitoring and backups

Your app is deployment-ready! 🎉
