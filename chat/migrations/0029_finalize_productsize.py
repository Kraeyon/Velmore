# Migration to finalize ProductSize model
# Syncs Django state with existing database tables

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0028_add_notification_dismissal'),
    ]

    operations = [
        # Step 1: Create ProductSize model in Django state (table already exists)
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
            database_operations=[],  # Table already exists
        ),
        
        # Step 2: Add product_size field to PreOrder (column may already exist)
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
            database_operations=[
                migrations.RunSQL(
                    sql="""
                        DO $$ 
                        BEGIN
                            IF NOT EXISTS (
                                SELECT 1 FROM information_schema.columns 
                                WHERE table_name = 'preorder' AND column_name = 'product_size_id'
                            ) THEN
                                ALTER TABLE preorder ADD COLUMN product_size_id INTEGER REFERENCES product_size(sizeid) ON DELETE SET NULL;
                            END IF;
                        END $$;
                    """,
                    reverse_sql="ALTER TABLE preorder DROP COLUMN IF EXISTS product_size_id;",
                ),
            ],
        ),
        
        # Step 3: Update ProductSizeStock to reference ProductSize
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
            database_operations=[],  # FK already points to product_size from migration 0026
        ),
        
        # Step 4: Remove sublimation_size field from PreOrder state
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.RemoveField(
                    model_name='preorder',
                    name='sublimation_size',
                ),
            ],
            database_operations=[
                migrations.RunSQL(
                    sql="ALTER TABLE preorder DROP COLUMN IF EXISTS sublimation_size_id;",
                    reverse_sql="SELECT 1;",
                ),
            ],
        ),
        
        # Step 5: Delete SublimationSize model from Django state
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.DeleteModel(
                    name='SublimationSize',
                ),
            ],
            database_operations=[
                # Drop old table if it exists
                migrations.RunSQL(
                    sql="DROP TABLE IF EXISTS sublimation_size CASCADE;",
                    reverse_sql="SELECT 1;",
                ),
            ],
        ),
    ]
