import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Creates a superadmin user if it does not exist'

    def handle(self, *args, **options):
        username = os.getenv('SUPERADMIN_USERNAME', 'admin')
        email = os.getenv('SUPERADMIN_EMAIL', 'admin@velmoda.com')
        password = os.getenv('SUPERADMIN_PASSWORD', 'admin123')

        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f'Superadmin "{username}" already exists.'))
        else:
            User.objects.create_superuser(username=username, email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f'✓ Superadmin "{username}" created successfully!'))
            self.stdout.write(self.style.SUCCESS(f'  Username: {username}'))
            self.stdout.write(self.style.SUCCESS(f'  Email: {email}'))
            self.stdout.write(self.style.SUCCESS(f'  Password: {password}'))
