# Generated manually - add price field to ProductSizeStock

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0024_add_product_size_stock'),
    ]

    operations = [
        migrations.AddField(
            model_name='productsizestock',
            name='price',
            field=models.DecimalField(decimal_places=2, default=0, help_text='Price for this size', max_digits=10),
        ),
    ]
