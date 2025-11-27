# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0007_inventoryproduct_image'),
    ]

    operations = [
        migrations.AddField(
            model_name='message',
            name='read_by_admin',
            field=models.BooleanField(default=False),
        ),
    ]
