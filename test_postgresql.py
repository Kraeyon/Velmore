"""
Quick PostgreSQL Connection Test
Run this to verify your database is configured correctly
"""

import os
import sys
import django

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.db import connection
from django.core.management import call_command

print("=" * 60)
print("PostgreSQL Connection Test")
print("=" * 60)
print()

# Test 1: Check database settings
print("✓ Database Configuration:")
db_settings = connection.settings_dict
print(f"  Engine: {db_settings['ENGINE']}")
print(f"  Name: {db_settings['NAME']}")
print(f"  User: {db_settings['USER']}")
print(f"  Host: {db_settings['HOST']}")
print(f"  Port: {db_settings['PORT']}")
print()

# Test 2: Try to connect
try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print("✓ Connection Successful!")
        print(f"  PostgreSQL Version: {version.split(',')[0]}")
        print()
except Exception as e:
    print("❌ Connection Failed!")
    print(f"  Error: {e}")
    print()
    print("Troubleshooting:")
    print("  1. Check your .env file exists with correct password")
    print("  2. Verify PostgreSQL service is running")
    print("  3. Confirm database exists in pgAdmin")
    print("  4. Check DB_NAME matches your database name")
    sys.exit(1)

# Test 3: List tables
try:
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            ORDER BY table_name;
        """)
        tables = cursor.fetchall()
        
        if tables:
            print("✓ Tables Found:")
            for table in tables:
                print(f"  - {table[0]}")
            print()
        else:
            print("⚠️  No tables found!")
            print("  Import Velmore_APPDEV.sql in pgAdmin Query Tool")
            print()
except Exception as e:
    print(f"⚠️  Could not list tables: {e}")
    print()

# Test 4: Check Django migrations
try:
    print("✓ Checking Django migrations...")
    call_command('showmigrations', '--list', verbosity=0)
    print("  Run: python manage.py migrate --fake-initial")
    print()
except Exception as e:
    print(f"⚠️  Migration check error: {e}")
    print()

print("=" * 60)
print("Test Complete!")
print("=" * 60)
print()
print("Next Steps:")
print("  1. Import Velmore_APPDEV.sql in pgAdmin (if not done)")
print("  2. Run: python manage.py migrate --fake-initial")
print("  3. Run: python create_test_users.py")
print("  4. Run: python manage.py runserver")
print()
