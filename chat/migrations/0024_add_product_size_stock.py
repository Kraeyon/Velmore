# Generated manually for adding ProductSizeStock

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0023_add_sample_testimonials'),
    ]

    operations = [
        migrations.CreateModel(
            name='ProductSizeStock',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('stock', models.IntegerField(default=0, help_text='Stock quantity for this size')),
                ('product', models.ForeignKey(db_column='productid', on_delete=django.db.models.deletion.CASCADE, related_name='size_stocks', to='chat.inventoryproduct')),
                ('size', models.ForeignKey(db_column='sizeid', on_delete=django.db.models.deletion.CASCADE, related_name='product_stocks', to='chat.sublimationsize')),
            ],
            options={
                'db_table': 'product_size_stock',
                'ordering': ['size__display_order', 'size__name'],
                'managed': True,
                'unique_together': {('product', 'size')},
            },
        ),
    ]
