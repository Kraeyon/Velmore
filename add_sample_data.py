"""
Script to add sample data to the database for testing
Run with: python manage.py shell < add_sample_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from chat.models import InventoryProduct, SystemLog, Booking, Customer
from django.utils import timezone

print("Adding sample inventory products...")

# Sample products
products = [
    {
        'prod_name': 'A4 Glossy Sticker Paper',
        'prod_description': 'High-quality glossy sticker paper for printing',
        'prod_type': 'Paper Materials',
        'stockquantity': 120,
        'price': 50.00,
        'availability': True
    },
    {
        'prod_name': 'White Round Neck T-shirt',
        'prod_description': 'Cotton t-shirt for sublimation printing',
        'prod_type': 'Apparel',
        'stockquantity': 12,
        'price': 60.00,
        'availability': True
    },
    {
        'prod_name': 'CMYK Yellow Ink 500ml',
        'prod_description': 'Professional printing ink',
        'prod_type': 'Ink Cartridge',
        'stockquantity': 0,
        'price': 300.00,
        'availability': False
    },
    {
        'prod_name': 'Vinyl Sticker Roll',
        'prod_description': 'Waterproof vinyl sticker material',
        'prod_type': 'Paper Materials',
        'stockquantity': 45,
        'price': 150.00,
        'availability': True
    },
    {
        'prod_name': 'Black Polo Shirt',
        'prod_description': 'Premium polo shirt for printing',
        'prod_type': 'Apparel',
        'stockquantity': 8,
        'price': 120.00,
        'availability': True
    },
]

for product_data in products:
    product, created = InventoryProduct.objects.get_or_create(
        prod_name=product_data['prod_name'],
        defaults=product_data
    )
    if created:
        print(f"✓ Created: {product.prod_name}")
    else:
        print(f"- Already exists: {product.prod_name}")

print("\nAdding sample system logs...")

# Sample logs
logs = [
    {
        'actiontype': 'Created',
        'usertype': 'admin',
        'description': 'New product added: A4 Glossy Sticker Paper',
        'userid': 1
    },
    {
        'actiontype': 'Updated',
        'usertype': 'admin',
        'description': 'Product stock updated: White Round Neck T-shirt',
        'userid': 1
    },
    {
        'actiontype': 'Deleted',
        'usertype': 'admin',
        'description': 'Product removed from inventory',
        'userid': 1
    },
]

for log_data in logs:
    log = SystemLog.objects.create(**log_data)
    print(f"✓ Created log: {log.description}")

print("\nSample data added successfully!")
print(f"Total products: {InventoryProduct.objects.count()}")
print(f"Total logs: {SystemLog.objects.count()}")
