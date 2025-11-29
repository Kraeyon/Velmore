import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from chat.models import Booking

# Store current bookings count
count = Booking.objects.count()
print(f"Current bookings: {count}")

# Delete all bookings temporarily
Booking.objects.all().delete()
print("Deleted all bookings - refresh dashboard to see 'No sales data' message")
print("\nRun 'python restore_bookings.py' to restore the sample data")
