"""
Script to clear all data from Neon database except categories and sizes tables.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.db import connection

def clear_data():
    # Tables to KEEP (won't be truncated)
    keep_tables = ['categories', 'sizes', 'category', 'size']
    
    # Django system tables to skip
    system_tables = [
        'django_migrations',
        'django_content_type', 
        'auth_permission',
        'django_session',
    ]
    
    with connection.cursor() as cursor:
        # Get all table names
        cursor.execute("""
            SELECT tablename FROM pg_tables 
            WHERE schemaname = 'public'
        """)
        all_tables = [row[0] for row in cursor.fetchall()]
        
        print(f"Found {len(all_tables)} tables in database")
        print(f"Tables: {all_tables}\n")
        
        # Filter tables to truncate
        tables_to_clear = []
        for table in all_tables:
            table_lower = table.lower()
            if table_lower not in [t.lower() for t in keep_tables + system_tables]:
                tables_to_clear.append(table)
        
        print(f"Tables to KEEP: {keep_tables}")
        print(f"Tables to CLEAR: {tables_to_clear}\n")
        
        confirm = input("Proceed with clearing data? (yes/no): ")
        if confirm.lower() != 'yes':
            print("Aborted.")
            return
        
        # Disable foreign key checks and truncate
        for table in tables_to_clear:
            try:
                cursor.execute(f'TRUNCATE TABLE "{table}" RESTART IDENTITY CASCADE')
                print(f"✓ Cleared: {table}")
            except Exception as e:
                print(f"✗ Error clearing {table}: {e}")
        
        print("\nDone! Data cleared except categories and sizes.")

if __name__ == '__main__':
    clear_data()
