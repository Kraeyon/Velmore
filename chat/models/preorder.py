from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from .inventory import InventoryProduct
from .sublimation_size import ProductSize


class PreOrder(models.Model):
    """Model for pre-orders from the product page
    
    Pre-Orders are created when users order from the product catalog.
    
    Status Flow:
    Pending → Confirmed → On-Process → For Pickup → Finished or Cancelled
    
    When a Pre-Order reaches "Finished" status, a Booking is automatically
    created and linked to track the final job.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'On-Process'),
        ('for_pickup', 'For Pickup'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('gcash', 'GCash'),
        ('bank_transfer', 'Bank Transfer'),
        ('other', 'Other'),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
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

    # Product specifications (sizes, colors, materials)
    product_size = models.ForeignKey(
        ProductSize,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='preorders',
        help_text="Selected product size"
    )
    variations = models.TextField(blank=True, null=True, help_text="Color, materials, or other variations")
    
    @property
    def sublimation_size(self):
        """Backward compatibility alias"""
        return self.product_size
    
    # Design file / artwork upload
    design_file = models.FileField(upload_to='preorder_designs/', blank=True, null=True, help_text="Design file or artwork")
    logo_file = models.ImageField(upload_to='preorder_logos/', blank=True, null=True)
    
    # Pickup date (set by admin only)
    pickup_date = models.DateField(blank=True, null=True, help_text="Pickup date set by admin")
    
    # Notes
    notes = models.TextField(blank=True, null=True)

    # Payment tracking
    payment_status = models.CharField(max_length=10, choices=PAYMENT_STATUS_CHOICES, default='unpaid')
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Amount already paid (legacy)")
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES, blank=True, null=True)
    payment_date = models.DateTimeField(blank=True, null=True, help_text="Date and time of last payment")
    payment_proof = models.ImageField(upload_to='payment_proofs/', blank=True, null=True, help_text="Screenshot or photo of payment receipt")
    
    @property
    def is_paid(self):
        """Check if order is paid"""
        return self.payment_status == 'paid'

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
