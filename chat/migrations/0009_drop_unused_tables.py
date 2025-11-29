from django.db import migrations


def drop_tables(apps, schema_editor):
    """Drop unused tables from the database"""
    tables_to_drop = [
        'chat_product',
        'service',
        'chat_cart',
        'chat_cartitem',
        'account_emailaddress',
        'account_emailconfirmation',
        'socialaccount_socialtoken',
        'socialaccount_socialapp_sites',
        'socialaccount_socialapp',
        'socialaccount_socialaccount',
        'django_site',
        'aichatinteraction',
        'bookingitem',
    ]
    
    with schema_editor.connection.cursor() as cursor:
        for table in tables_to_drop:
            cursor.execute(f'DROP TABLE IF EXISTS "{table}" CASCADE')


def noop(apps, schema_editor):
    """No-op for reverse migration"""
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0008_message_read_by_admin'),
    ]

    operations = [
        migrations.RunPython(drop_tables, noop),
    ]
