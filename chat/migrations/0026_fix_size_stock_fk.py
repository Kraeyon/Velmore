# Fix foreign key constraint for product_size_stock

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0025_add_price_to_size_stock'),
    ]

    operations = [
        # Drop the old table and recreate with correct FK
        migrations.RunSQL(
            # Forward: Drop old constraint and add new one pointing to product_size
            sql="""
                ALTER TABLE product_size_stock 
                DROP CONSTRAINT IF EXISTS product_size_stock_sizeid_ef7bd959_fk_sublimation_size_sizeid;
                
                ALTER TABLE product_size_stock 
                ADD CONSTRAINT product_size_stock_sizeid_fk 
                FOREIGN KEY (sizeid) REFERENCES product_size(sizeid) ON DELETE CASCADE;
            """,
            # Reverse: Restore old constraint
            reverse_sql="""
                ALTER TABLE product_size_stock 
                DROP CONSTRAINT IF EXISTS product_size_stock_sizeid_fk;
                
                ALTER TABLE product_size_stock 
                ADD CONSTRAINT product_size_stock_sizeid_ef7bd959_fk_sublimation_size_sizeid 
                FOREIGN KEY (sizeid) REFERENCES sublimation_size(sizeid) ON DELETE CASCADE;
            """
        ),
    ]
