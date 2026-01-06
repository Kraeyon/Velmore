# Migration to finalize ProductSize model
# Handles both fresh databases and existing databases

from django.db import migrations, models
import django.db.models.deletion


def create_product_size_table_if_needed(apps, schema_editor):
    """Create product_size table if it doesn't exist (fresh database)"""
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = 'product_size'
            );
        """)
        exists = cursor.fetchone()[0]
        
        if not exists:
            cursor.execute("""
                CREATE TABLE product_size (
                    sizeid SERIAL PRIMARY KEY,
                    name VARCHAR(50) NOT NULL,
                    description VARCHAR(200),
                    display_order INTEGER DEFAULT 0,
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    category_id INTEGER REFERENCES product_category(categoryid) ON DELETE CASCADE
                );
                CREATE UNIQUE INDEX product_size_category_name ON product_size(category_id, name);
            """)


def add_product_size_to_preorder(apps, schema_editor):
    """Add product_size_id column to preorder if it doesn't exist"""
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT EXISTS (
                SELECT 1 FROM information_schema.columns 
                WHERE table_name = 'preorder' AND column_name = 'product_size_id'
            );
        """)
        exists = cursor.fetchone()[0]
        
        if not exists:
            # Check if product_size table exists first
            cursor.execute("""
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_name = 'product_size'
                );
            """)
            product_size_exists = cursor.fetchone()[0]
            
            if product_size_exists:
                cursor.execute("""
                    ALTER TABLE preorder 
                    ADD COLUMN product_size_id INTEGER REFERENCES product_size(sizeid) ON DELETE SET NULL;
                """)


def cleanup_old_tables(apps, schema_editor):
    """Remove old sublimation_size references"""
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("ALTER TABLE preorder DROP COLUMN IF EXISTS sublimation_size_id;")
        cursor.execute("DROP TABLE IF EXISTS sublimation_size CASCADE;")


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0028_add_notification_dismissal'),
    ]

    operations = [
        # Step 1: Create ProductSize table if needed (fresh database)
        migrations.RunPython(create_product_size_table_if_needed, migrations.RunPython.noop),
        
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
        
        # Step 3: Add product_size field to PreOrder
        migrations.RunPython(add_product_size_to_preorder, migrations.RunPython.noop),
        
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
        
        # Step 4: Update ProductSizeStock to reference ProductSize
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
        
        # Step 5: Cleanup old tables and remove sublimation_size from PreOrder
        migrations.RunPython(cleanup_old_tables, migrations.RunPython.noop),
        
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
