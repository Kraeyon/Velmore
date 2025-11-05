import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.auth.models import User

# Create admin account
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@test.com', 'admin123')
    print('✅ Admin account created!')
    print('   Username: admin')
    print('   Password: admin123')
else:
    print('ℹ️  Admin account already exists')
    print('   Username: admin')
    print('   Password: admin123')

# Create regular user account
if not User.objects.filter(username='testuser').exists():
    User.objects.create_user('testuser', 'user@test.com', 'user123')
    print('✅ Regular user account created!')
    print('   Username: testuser')
    print('   Password: user123')
else:
    print('ℹ️  Regular user account already exists')
    print('   Username: testuser')
    print('   Password: user123')

print('\n' + '='*50)
print('🎯 TEST ACCOUNTS READY!')
print('='*50)
print('\n📋 Login Credentials:\n')
print('ADMIN (goes to Admin Dashboard):')
print('  Username: admin')
print('  Password: admin123')
print('\nREGULAR USER (goes to User Dashboard):')
print('  Username: testuser')
print('  Password: user123')
print('\n🌐 Login at: http://localhost:8000/login/')
print('='*50)
