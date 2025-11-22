# PostgreSQL Setup Guide for Velmore Arts Application

## Prerequisites
- PostgreSQL installed (version 17.4 or compatible)
- pgAdmin 4 installed and running
- Python 3.11+ with Django 5.2.7

## Step 1: Import Database Schema using pgAdmin

### Option A: Create Database First (Recommended)
1. Open **pgAdmin**
2. Connect to your PostgreSQL server
3. Right-click on **Databases** → **Create** → **Database**
4. Name it: `Velmore_APPDEV` or `postgres` (default)
5. Click **Save**

### Option B: Import the SQL Script
1. Right-click on your database → **Query Tool**
2. Click **Open File** icon
3. Select: `Velmore_APPDEV.sql`
4. Click **Execute** (F5)
5. Verify tables are created under **Schemas → public → Tables**

Expected tables:
- `adminstaff`
- `aichatinteraction`
- `customer`
- `customersupportticket`
- `designtemplate`
- `invoice`
- `order`
- `orderitem`
- `payment`
- `product`
- `productreview`

## Step 2: Configure Django Database Connection

### Create Environment File
1. Copy `.env.example` to `.env`:
   ```powershell
   Copy-Item .env.example .env
   ```

2. Edit `.env` file with your PostgreSQL credentials:
   ```
   DB_NAME=postgres
   DB_USER=postgres
   DB_PASSWORD=your_actual_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

### Alternative: Set in settings.py directly (not recommended for production)
Edit `mysite/settings.py` lines 78-86 with your credentials.

## Step 3: Install PostgreSQL Driver

Ensure `psycopg2-binary` is installed:
```powershell
pip install psycopg2-binary
```

Or install all requirements:
```powershell
pip install -r requirements.txt
```

## Step 4: Migrate Django Models

Since you imported the SQL script, you need to sync Django's migration history:

```powershell
# Option 1: Fake migrations (if tables already exist from SQL import)
python manage.py migrate --fake

# Option 2: Create fresh migrations (if starting clean)
python manage.py makemigrations
python manage.py migrate
```

## Step 5: Create Django Superuser

If not imported from SQL:
```powershell
python manage.py createsuperuser
```

Or use the test account script:
```powershell
python create_test_users.py
```

## Step 6: Verify Connection

Test the database connection:
```powershell
python manage.py dbshell
```

You should see PostgreSQL prompt:
```
postgres=#
```

Type `\dt` to list tables, then `\q` to quit.

## Step 7: Run Development Server

```powershell
python manage.py runserver
```

Visit: http://localhost:8000

## Troubleshooting

### Error: "FATAL: password authentication failed"
- Check your PostgreSQL password in `.env` or `settings.py`
- Verify user `postgres` has correct permissions in pgAdmin

### Error: "could not connect to server"
- Ensure PostgreSQL service is running
- Check Windows Services → postgresql-x64-17 (or your version)
- Verify `DB_HOST` and `DB_PORT` in settings

### Error: "database does not exist"
- Create database in pgAdmin first
- Update `DB_NAME` in `.env` to match your database name

### Error: "relation does not exist"
- Run migrations: `python manage.py migrate`
- Or import SQL script in pgAdmin Query Tool

### Error: "psycopg2 not installed"
- Install: `pip install psycopg2-binary`

## Database Structure Notes

Your PostgreSQL schema includes:
- **Customer Management**: `customer`, `adminstaff`
- **Products**: `product`, `designtemplate`
- **Orders**: `order`, `orderitem`, `invoice`
- **Payments**: `payment`
- **Support**: `customersupportticket`, `aichatinteraction`
- **Reviews**: `productreview`

## Important Security Notes

1. **Never commit `.env` file** to Git
2. **Change default passwords** in production
3. **Use strong SECRET_KEY** in production
4. **Enable SSL** for production PostgreSQL connections:
   ```python
   'OPTIONS': {
       'sslmode': 'require'
   }
   ```

## Switching Back to SQLite (Not Recommended)

If you need SQLite for testing only:
```powershell
$env:DATABASE_ENGINE='sqlite'
python manage.py runserver
```

However, SQLite is now disabled by default to ensure PostgreSQL is used.

## Useful PostgreSQL Commands

```sql
-- List all databases
\l

-- Connect to database
\c Velmore_APPDEV

-- List all tables
\dt

-- Describe table structure
\d adminstaff

-- Count records in table
SELECT COUNT(*) FROM customer;

-- Exit psql
\q
```

## Next Steps

1. ✅ Import `Velmore_APPDEV.sql` in pgAdmin
2. ✅ Configure `.env` with PostgreSQL credentials
3. ✅ Run migrations: `python manage.py migrate --fake`
4. ✅ Create superuser or run test accounts script
5. ✅ Start server: `python manage.py runserver`
6. ✅ Login and test application

## Need Help?

- Check PostgreSQL logs in pgAdmin
- Review Django errors: `python manage.py check`
- Test database connection: `python manage.py dbshell`
