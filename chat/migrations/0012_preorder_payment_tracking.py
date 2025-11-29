# Generated migration for payment tracking fields

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('chat', '0011_update_payment_message'),
    ]

    operations = [
        # Add payment tracking fields
        migrations.AddField(
            model_name='preorder',
            name='amount_paid',
            field=models.DecimalField(decimal_places=2, default=0, help_text='Amount already paid', max_digits=10),
        ),
        migrations.AddField(
            model_name='preorder',
            name='payment_method',
            field=models.CharField(blank=True, choices=[('cash', 'Cash'), ('gcash', 'GCash'), ('bank_transfer', 'Bank Transfer'), ('other', 'Other')], max_length=20, null=True),
        ),
        migrations.AddField(
            model_name='preorder',
            name='payment_date',
            field=models.DateTimeField(blank=True, help_text='Date and time of last payment', null=True),
        ),
        migrations.AddField(
            model_name='preorder',
            name='payment_proof',
            field=models.ImageField(blank=True, help_text='Screenshot or photo of payment receipt', null=True, upload_to='payment_proofs/'),
        ),
        # Add design file field
        migrations.AddField(
            model_name='preorder',
            name='design_file',
            field=models.FileField(blank=True, help_text='Design file or artwork', null=True, upload_to='preorder_designs/'),
        ),
        # Add due date field
        migrations.AddField(
            model_name='preorder',
            name='due_date',
            field=models.DateField(blank=True, help_text='Expected completion date', null=True),
        ),
        # Update status choices to include 'for_pickup'
        migrations.AlterField(
            model_name='preorder',
            name='status',
            field=models.CharField(choices=[('pending', 'Pending'), ('confirmed', 'Confirmed'), ('processing', 'On-Process'), ('completed', 'Finished'), ('for_pickup', 'For Pickup'), ('cancelled', 'Cancelled')], default='pending', max_length=20),
        ),
    ]
