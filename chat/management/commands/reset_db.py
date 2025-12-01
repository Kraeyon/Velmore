from django.core.management.base import BaseCommand
from django.db import connection
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Clears all data from the database but keeps tables'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Clearing all data...'))
        
        with connection.cursor() as cursor:
            # Get all table names
            cursor.execute("""
                SELECT tablename FROM pg_tables 
                WHERE schemaname = 'public'
            """)
            tables = cursor.fetchall()
            
            if tables:
                # Truncate all tables - keeps structure, deletes data
                for table in tables:
                    table_name = table[0]
                    try:
                        cursor.execute(f'TRUNCATE TABLE "{table_name}" RESTART IDENTITY CASCADE;')
                        self.stdout.write(f'  Cleared: {table_name}')
                    except Exception as e:
                        self.stdout.write(self.style.WARNING(f'  Skipped: {table_name} ({e})'))
                
                self.stdout.write(self.style.SUCCESS(f'Cleared {len(tables)} tables'))
            else:
                self.stdout.write(self.style.WARNING('No tables found'))
        
        self.stdout.write(self.style.WARNING('Creating superadmin...'))
        call_command('create_superadmin')
        
        self.stdout.write(self.style.SUCCESS('Database reset complete!'))
