# Fix foreign key constraint for product_size_stock
# Made conditional for fresh database deployments

from django.db import migrations


def fix_fk_if_needed(apps, schema_editor):
    """Only run FK fix if product_size table exists (existing database)"""
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = 'product_size'
            );
        """)
        product_size_exists = cursor.fetchone()[0]
        
        if product_size_exists:
            cursor.execute("""
                ALTER TABLE product_size_stock 
                DROP CONSTRAINT IF EXISTS product_size_stock_sizeid_ef7bd959_fk_sublimation_size_sizeid;
            """)
            cursor.execute("""
                DO $$ 
                BEGIN
                    IF NOT EXISTS (
                        SELECT 1 FROM information_schema.table_constraints 
                        WHERE constraint_name = 'product_size_stock_sizeid_fk'
                    ) THEN
                        ALTER TABLE product_size_stock 
                        ADD CONSTRAINT product_size_stock_sizeid_fk 
                        FOREIGN KEY (sizeid) REFERENCES product_size(sizeid) ON DELETE CASCADE;
                    END IF;
                END $$;
            """)


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0025_add_price_to_size_stock'),
    ]

    operations = [
        migrations.RunPython(fix_fk_if_needed, migrations.RunPython.noop),
    ]
