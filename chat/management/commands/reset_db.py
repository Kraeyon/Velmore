from django.core.management.base import BaseCommand
from django.db import connection
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Completely resets the database by truncating all tables'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Resetting database...'))
        
        with connection.cursor() as cursor:
            # Get all table names
            cursor.execute("""
                SELECT tablename FROM pg_tables 
                WHERE schemaname = 'public'
            """)
            tables = cursor.fetchall()
            
            if tables:
                # Disable foreign key checks and truncate all tables
                table_names = ', '.join([f'"{t[0]}"' for t in tables])
                cursor.execute(f'TRUNCATE TABLE {table_names} RESTART IDENTITY CASCADE;')
                self.stdout.write(self.style.SUCCESS(f'Truncated {len(tables)} tables'))
            else:
                self.stdout.write(self.style.WARNING('No tables found'))
        
        self.stdout.write(self.style.SUCCESS('Database reset complete!'))
