from django.core.management.base import BaseCommand
from chat.models.inventory import InventoryProduct


class Command(BaseCommand):
    help = 'Load customized printable products into the database'

    def handle(self, *args, **options):
        products_data = [
            # Drinkware
            {"prod_name": "Mug", "price": 90.00, "prod_type": "Drinkware"},
            {"prod_name": "Digital Tumbler", "price": 250.00, "prod_type": "Drinkware"},
            {"prod_name": "Sports Jag", "price": 170.00, "prod_type": "Drinkware"},
            {"prod_name": "Sports Tumbler", "price": 300.00, "prod_type": "Drinkware"},
            {"prod_name": "Beer Mug", "price": 300.00, "prod_type": "Drinkware"},
            
            # Bags
            {"prod_name": "Canvas Bag - Large", "price": 130.00, "prod_type": "Bags"},
            {"prod_name": "Canvas Bag - Medium", "price": 120.00, "prod_type": "Bags"},
            
            # Accessories
            {"prod_name": "Lanyard", "price": 90.00, "prod_type": "Accessories"},
            {"prod_name": "PVC ID", "price": 90.00, "prod_type": "Accessories"},
            {"prod_name": "Bull Cap", "price": 150.00, "prod_type": "Accessories"},
            {"prod_name": "Keychain", "price": 25.00, "prod_type": "Accessories"},
            {"prod_name": "Button Pins", "price": 25.00, "prod_type": "Accessories"},
            {"prod_name": "Tube Mask", "price": 120.00, "prod_type": "Accessories"},
            
            # Stationery
            {"prod_name": "Planner", "price": 300.00, "prod_type": "Stationery"},
            {"prod_name": "Ballpen (3in1 Stylus Ballpen)", "price": 35.00, "prod_type": "Stationery"},
            
            # Umbrellas
            {"prod_name": "Folding Umbrella (Auto)", "price": 250.00, "prod_type": "Umbrellas"},
            {"prod_name": "Folding Umbrella (Manual)", "price": 230.00, "prod_type": "Umbrellas"},
            {"prod_name": "Golf Umbrella (Auto)", "price": 250.00, "prod_type": "Umbrellas"},
            {"prod_name": "Golf Umbrella (Manual)", "price": 230.00, "prod_type": "Umbrellas"},
            {"prod_name": "Golf Umbrella (Manual) w/ Silver Handle", "price": 400.00, "prod_type": "Umbrellas"},
            {"prod_name": "Golf Umbrella - Double Canopy (Auto)", "price": 500.00, "prod_type": "Umbrellas"},
            {"prod_name": "J-Handle Regular (Manual)", "price": 180.00, "prod_type": "Umbrellas"},
            {"prod_name": "J-Handle (Auto)", "price": 250.00, "prod_type": "Umbrellas"},
            {"prod_name": "J-Handle w/ Silver Lining (Auto)", "price": 250.00, "prod_type": "Umbrellas"},
            
            # Apparel - Polo
            {"prod_name": "Polo Shirt (Buttons)", "price": 420.00, "prod_type": "Apparel"},
            {"prod_name": "Polo Shirt (Zipper)", "price": 420.00, "prod_type": "Apparel"},
            
            # Apparel - Shirts
            {"prod_name": "T-Shirt", "price": 350.00, "prod_type": "Apparel"},
            {"prod_name": "Long Sleeve", "price": 450.00, "prod_type": "Apparel"},
            {"prod_name": "Hoodie", "price": 550.00, "prod_type": "Apparel"},
            {"prod_name": "Jacket", "price": 800.00, "prod_type": "Apparel"},
            {"prod_name": "Sleeveless - Normal Cut", "price": 350.00, "prod_type": "Apparel"},
            {"prod_name": "Sleeveless - NBA Cut", "price": 370.00, "prod_type": "Apparel"},
            
            # Apparel - Jersey
            {"prod_name": "Jersey Set - No Pocket", "price": 700.00, "prod_type": "Jersey"},
            {"prod_name": "Jersey Set - With Pocket", "price": 750.00, "prod_type": "Jersey"},
            
            # Drifit Shirts
            {"prod_name": "Drifit T-Shirt (White) Front Print Only (A4 Size)", "price": 150.00, "prod_type": "Drifit"},
            {"prod_name": "Drifit T-Shirt (White) Front and Back Print (A4 Size)", "price": 180.00, "prod_type": "Drifit"},
            {"prod_name": "Drifit T-Shirt (Colored) Front Print Only (A4 Size)", "price": 180.00, "prod_type": "Drifit"},
            {"prod_name": "Drifit T-Shirt (Colored) Front and Back Print (A4 Size)", "price": 220.00, "prod_type": "Drifit"},
            
            # Cotton Shirts - DTF
            {"prod_name": "Cotton T-Shirt (White) DTF Print - Front Print Only (A4 Size)", "price": 220.00, "prod_type": "DTF Print"},
            {"prod_name": "Cotton T-Shirt (White) DTF Print - Front and Back Print Only", "price": 250.00, "prod_type": "DTF Print"},
        ]

        created_count = 0
        updated_count = 0

        for product_data in products_data:
            obj, created = InventoryProduct.objects.update_or_create(
                prod_name=product_data['prod_name'],
                defaults={
                    'price': product_data['price'],
                    'prod_type': product_data['prod_type'],
                    'prod_description': f"Customized printable {product_data['prod_name'].lower()}",
                    'availability': True,
                    'stockquantity': 50,  # Default stock
                }
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully loaded products: {created_count} created, {updated_count} updated'
            )
        )
