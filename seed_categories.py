"""
Script to seed categories and sizes into the database.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from chat.models.category import ProductCategory
from chat.models.sublimation_size import ProductSize

def seed_data():
    # Categories
    categories_data = [
        {'name': 'Sublimation', 'description': 'Sublimation printing on apparel and items'},
        {'name': 'DTF (Direct to Film)', 'description': 'Direct to Film printing transfers'},
        {'name': 'Tarpaulin', 'description': 'Large format tarpaulin printing'},
        {'name': 'Sticker Printing', 'description': 'Custom sticker printing services'},
    ]
    
    # Sizes per category
    sizes_data = {
        'Sublimation': [
            {'name': 'XS', 'display_order': 1},
            {'name': 'S', 'display_order': 2},
            {'name': 'M', 'display_order': 3},
            {'name': 'L', 'display_order': 4},
            {'name': 'XL', 'display_order': 5},
            {'name': '2XL', 'display_order': 6},
            {'name': '3XL', 'display_order': 7},
        ],
        'DTF (Direct to Film)': [
            {'name': 'A4', 'display_order': 1},
            {'name': 'A3', 'display_order': 2},
            {'name': 'Letter', 'display_order': 3},
            {'name': 'Legal', 'display_order': 4},
        ],
        'Tarpaulin': [
            {'name': '2x3 ft', 'display_order': 1},
            {'name': '3x4 ft', 'display_order': 2},
            {'name': '3x5 ft', 'display_order': 3},
            {'name': '4x6 ft', 'display_order': 4},
            {'name': '4x8 ft', 'display_order': 5},
            {'name': '5x10 ft', 'display_order': 6},
            {'name': 'Custom', 'display_order': 7},
        ],
        'Sticker Printing': [
            {'name': '2x2 inch', 'display_order': 1},
            {'name': '3x3 inch', 'display_order': 2},
            {'name': '4x4 inch', 'display_order': 3},
            {'name': 'A4 Sheet', 'display_order': 4},
            {'name': 'A3 Sheet', 'display_order': 5},
            {'name': 'Custom', 'display_order': 6},
        ],
    }
    
    print("Seeding categories...")
    for cat_data in categories_data:
        category, created = ProductCategory.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        status = "Created" if created else "Already exists"
        print(f"  {status}: {category.name}")
        
        # Add sizes for this category
        if cat_data['name'] in sizes_data:
            for size_data in sizes_data[cat_data['name']]:
                size, size_created = ProductSize.objects.get_or_create(
                    category=category,
                    name=size_data['name'],
                    defaults={'display_order': size_data['display_order']}
                )
                size_status = "Created" if size_created else "Already exists"
                print(f"    {size_status}: {size.name}")
    
    print("\nDone! Categories and sizes seeded.")

if __name__ == '__main__':
    seed_data()
