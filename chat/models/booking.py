from django.db import models
from django.utils import timezone
from .customer import Customer


class AdminStaff(models.Model):
    """Model for admin staff based on the database schema"""
    staffid = models.AutoField(primary_key=True, db_column='staffid')
    firstname = models.CharField(max_length=100, blank=True, null=True)
    lastname = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(max_length=150, unique=True)
    phonenumber = models.CharField(max_length=50, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    accountcreated = models.DateTimeField(default=timezone.now)
    passwordhash = models.TextField(blank=True, null=True)
    role = models.CharField(max_length=50, blank=True, null=True)
    lastlogin = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'adminstaff'
        managed = True
    
    def __str__(self):
        if self.firstname:
            return f"{self.firstname} {self.lastname}"
        return self.email


class Booking(models.Model):
    """Model for bookings/orders based on the database schema
    
    Bookings represent Final Jobs in the printing workflow.
    They can be created from:
    1. Contact Form (Custom Orders) - source='custom'
    2. Converted from finished Pre-Orders - source='preorder'
    
    Status Flow:
    Pending → For Layout → For Approval → For Printing → QC → Completed
    """
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('For Layout', 'For Layout'),
        ('For Approval', 'For Approval'),
        ('For Printing', 'For Printing'),
        ('QC', 'Quality Check'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    
    SOURCE_CHOICES = [
        ('custom', 'Custom Order'),
        ('preorder', 'Converted from Pre-Order'),
    ]
    
    bookingid = models.AutoField(primary_key=True, db_column='bookingid')
    bookingdate = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending')
    total_items = models.IntegerField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    customerid = models.ForeignKey(
        Customer, 
        on_delete=models.SET_NULL, 
        blank=True, 
        null=True,
        db_column='customerid'
    )
    adminid = models.ForeignKey(
        AdminStaff,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        db_column='adminid'
    )
    
    # Source tracking
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='custom')
    
    # Description/details for custom orders
    description = models.TextField(blank=True, null=True, help_text="Order details, products requested, etc.")
    
    # Deadline
    deadline = models.DateField(blank=True, null=True)
    
    # Attachment/Logo uploaded by customer (from contact form)
    attachment = models.FileField(upload_to='booking_attachments/', blank=True, null=True, help_text="Logo or design file uploaded by customer")
    
    class Meta:
        db_table = 'booking'
        managed = True
        ordering = ['-bookingdate']
    
    def __str__(self):
        return f"Booking #{self.bookingid}"
    
    @property
    def customer_name(self):
        if self.customerid:
            return f"{self.customerid.firstname} {self.customerid.lastname}"
        return "Unknown"
    
    @property
    def is_from_preorder(self):
        """Check if this booking was converted from a pre-order"""
        return self.source == 'preorder'
    
    @property
    def linked_preorder(self):
        """Get the linked pre-order if this booking was converted from one"""
        if self.source == 'preorder':
            return self.preorders.first()
        return None
    
    @property
    def attachment_url(self):
        """Get the URL of the attachment if it exists"""
        if self.attachment:
            return self.attachment.url
        return None


class SystemLog(models.Model):
    """Model for system logs/history based on the database schema"""
    logid = models.AutoField(primary_key=True, db_column='logid')
    actiontype = models.CharField(max_length=100, blank=True, null=True)
    usertype = models.CharField(max_length=50, blank=True, null=True)
    timestamp = models.DateTimeField(default=timezone.now)
    description = models.TextField(blank=True, null=True)
    userid = models.IntegerField(blank=True, null=True)
    
    class Meta:
        db_table = 'systemlog'
        managed = True
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"Log #{self.logid} - {self.actiontype}"
