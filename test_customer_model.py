# Test script to verify Customer model
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from chat.models import Customer

print("Testing Customer model...")
customers = Customer.objects.all()
print(f"\nTotal customers in database: {customers.count()}")

for customer in customers:
    print(f"\nCustomer ID: {customer.customerid}")
    print(f"Name: {customer.firstname} {customer.lastname}")
    print(f"Email: {customer.email}")
    print(f"Created: {customer.accountcreated}")
