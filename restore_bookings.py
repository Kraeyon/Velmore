import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from chat.models import Booking, Customer
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal

# Get or create a test customer
customer, created = Customer.objects.get_or_create(
    email='test@example.com',
    defaults={'firstname': 'Test', 'lastname': 'Customer'}
)

# Add sample bookings
sample_data = [
    {'days_ago': 5, 'status': 'Completed', 'price': 2500},
    {'days_ago': 10, 'status': 'Completed', 'price': 1800},
    {'days_ago': 15, 'status': 'Pending', 'price': 3200},
    {'days_ago': 25, 'status': 'Completed', 'price': 4500},
    {'days_ago': 35, 'status': 'Completed', 'price': 2100},
    {'days_ago': 45, 'status': 'Completed', 'price': 3800},
    {'days_ago': 60, 'status': 'Completed', 'price': 5200},
    {'days_ago': 75, 'status': 'Completed', 'price': 2900},
    {'days_ago': 90, 'status': 'Completed', 'price': 4100},
]

for data in sample_data:
    Booking.objects.create(
        customerid=customer,
        bookingdate=timezone.now() - timedelta(days=data['days_ago']),
        status=data['status'],
        price=Decimal(str(data['price']))
    )

print(f"Restored {len(sample_data)} sample bookings")
print("Refresh dashboard to see sales chart")
