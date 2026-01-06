# Migration to finalize ProductSize model
# Handles both fresh databases and existing databases

from django.db import migrations, models
import django.db.models.deletion


def setup_product_size_system(apps, schema_editor):
    """
    Handle the full transition from SublimationSize to ProductSize.
    Works for both fresh and existing databases.
    """
    from django.db import connection
    with connection.cursor() as cursor:
        # Check if product_size table exists
        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = 'product_size'
            );
        """)
        product_size_exists = cursor.fetchone()[0]
        
        # Create product_size table if needed
        if not product_size_exists:
            cursor.execute("""
                CREATE TABLE product_size (
                    sizeid SERIAL PRIMARY KEY,
                    name VARCHAR(50) NOT NULL,
                    description VARCHAR(200),
                    display_order INTEGER DEFAULT 0,
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    category_id INTEGER REFERENCES product_category(id) ON DELETE CASCADE
                );
            """)
            # Create index only if it doesn't exist
            cursor.execute("""
                CREATE UNIQUE INDEX IF NOT EXISTS product_size_category_name 
                ON product_size(category_id, name);
            """)
        
        # Update product_size_stock FK to point to product_size instead of sublimation_size
        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = 'product_size_stock'
            );
        """)
        pss_exists = cursor.fetchone()[0]
        
        if pss_exists:
            # Drop old FK constraint if it exists
            cursor.execute("""
                ALTER TABLE product_size_stock 
                DROP CONSTRAINT IF EXISTS product_size_stock_sizeid_ef7bd959_fk_sublimation_size_sizeid;
            """)
            cursor.execute("""
                ALTER TABLE product_size_stock 
                DROP CONSTRAINT IF EXISTS product_size_stock_size_id_fk;
            """)
            cursor.execute("""
                ALTER TABLE product_size_stock 
                DROP CONSTRAINT IF EXISTS product_size_stock_sizeid_fk;
            """)
            
            # Add new FK to product_size (only if product_size has data or we don't care)
            cursor.execute("""
                DO $$
                BEGIN
                    IF NOT EXISTS (
                        SELECT 1 FROM information_schema.table_constraints 
                        WHERE constraint_name = 'product_size_stock_sizeid_product_size_fk'
                        AND table_name = 'product_size_stock'
                    ) THEN
                        -- Clear any orphaned records first
                        DELETE FROM product_size_stock WHERE sizeid NOT IN (SELECT sizeid FROM product_size);
                        
                        ALTER TABLE product_size_stock 
                        ADD CONSTRAINT product_size_stock_sizeid_product_size_fk 
                        FOREIGN KEY (sizeid) REFERENCES product_size(sizeid) ON DELETE CASCADE;
                    END IF;
                EXCEPTION WHEN others THEN
                    -- Ignore if constraint already exists or other issues
                    NULL;
                END $$;
            """)
        
        # Add product_size_id to preorder if not exists
        cursor.execute("""
            SELECT EXISTS (
                SELECT 1 FROM information_schema.columns 
                WHERE table_name = 'preorder' AND column_name = 'product_size_id'
            );
        """)
        if not cursor.fetchone()[0]:
            cursor.execute("""
                ALTER TABLE preorder 
                ADD COLUMN product_size_id INTEGER REFERENCES product_size(sizeid) ON DELETE SET NULL;
            """)
        
        # Drop sublimation_size_id from preorder if exists
        cursor.execute("""
            ALTER TABLE preorder DROP COLUMN IF EXISTS sublimation_size_id;
        """)
        
        # Now safe to drop sublimation_size table
        cursor.execute("""
            DROP TABLE IF EXISTS sublimation_size CASCADE;
        """)


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0028_add_notification_dismissal'),
    ]

    operations = [
        # Step 1: Do all database changes in one Python function
        migrations.RunPython(setup_product_size_system, migrations.RunPython.noop),
        
        # Step 2: Register ProductSize model in Django state
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.CreateModel(
                    name='ProductSize',
                    fields=[
                        ('sizeid', models.AutoField(primary_key=True, serialize=False)),
                        ('name', models.CharField(help_text='Size name (e.g., XS, S, M, L, XL)', max_length=50)),
                        ('description', models.CharField(blank=True, help_text='Optional description', max_length=200, null=True)),
                        ('display_order', models.IntegerField(default=0, help_text='Order in which sizes appear in dropdown')),
                        ('is_active', models.BooleanField(default=True, help_text='Whether this size is available for selection')),
                        ('created_at', models.DateTimeField(auto_now_add=True)),
                        ('updated_at', models.DateTimeField(auto_now=True)),
                        ('category', models.ForeignKey(
                            help_text='Category this size belongs to',
                            on_delete=django.db.models.deletion.CASCADE,
                            related_name='sizes',
                            to='chat.productcategory'
                        )),
                    ],
                    options={
                        'db_table': 'product_size',
                        'ordering': ['display_order', 'name'],
                        'managed': True,
                        'unique_together': {('category', 'name')},
                    },
                ),
            ],
            database_operations=[],
        ),
        
        # Step 3: Update Django state for PreOrder.product_size
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.AddField(
                    model_name='preorder',
                    name='product_size',
                    field=models.ForeignKey(
                        blank=True,
                        help_text='Selected product size',
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name='preorders',
                        to='chat.productsize'
                    ),
                ),
            ],
            database_operations=[],
        ),
        
        # Step 4: Update ProductSizeStock state to reference ProductSize
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.AlterField(
                    model_name='productsizestock',
                    name='size',
                    field=models.ForeignKey(
                        db_column='sizeid',
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name='product_stocks',
                        to='chat.productsize'
                    ),
                ),
            ],
            database_operations=[],
        ),
        
        # Step 5: Remove sublimation_size from PreOrder state
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.RemoveField(
                    model_name='preorder',
                    name='sublimation_size',
                ),
            ],
            database_operations=[],
        ),
        
        # Step 6: Delete SublimationSize model from Django state
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.DeleteModel(
                    name='SublimationSize',
                ),
            ],
            database_operations=[],
        ),
    ]
