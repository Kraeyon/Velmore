from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from .inventory import InventoryProduct


class PreOrder(models.Model):
    """Model for pre-orders from the product page"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    orderid = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='preorders')
    product = models.ForeignKey(InventoryProduct, on_delete=models.CASCADE, related_name='preorders')

    # Customer details (auto-filled from user profile)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50)

    # Order details
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    # Optional fields
    variations = models.TextField(blank=True, null=True, help_text="Size, color, or other variations")
    delivery_date = models.DateField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    logo_file = models.ImageField(upload_to='preorder_logos/', blank=True, null=True)

    # Status and timestamps
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    # Admin notification
    admin_notified = models.BooleanField(default=False)
    admin_notes = models.TextField(blank=True, null=True)
    
    # Link to booking when completed
    booking = models.ForeignKey(
        'Booking',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='preorders'
    )
    
    # Source tracking
    SOURCE_CHOICES = [
        ('user', 'Customer'),
        ('admin', 'Admin'),
    ]
    source = models.CharField(max_length=10, choices=SOURCE_CHOICES, default='user')

    class Meta:
        db_table = 'preorder'
        managed = True
        ordering = ['-created_at']

    def __str__(self):
        return f"PreOrder #{self.orderid} - {self.product.prod_name}"

    def save(self, *args, **kwargs):
        # Auto-calculate total price
        if self.unit_price and self.quantity:
            self.total_price = self.unit_price * self.quantity
        super().save(*args, **kwargs)
