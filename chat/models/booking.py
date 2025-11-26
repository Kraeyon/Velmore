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
        managed = False
    
    def __str__(self):
        if self.firstname:
            return f"{self.firstname} {self.lastname}"
        return self.email


class Booking(models.Model):
    """Model for bookings/orders based on the database schema"""
    bookingid = models.AutoField(primary_key=True, db_column='bookingid')
    bookingdate = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=50, blank=True, null=True)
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
    
    class Meta:
        db_table = 'booking'
        managed = False
        ordering = ['-bookingdate']
    
    def __str__(self):
        return f"Booking #{self.bookingid}"
    
    @property
    def customer_name(self):
        if self.customerid:
            return f"{self.customerid.firstname} {self.customerid.lastname}"
        return "Unknown"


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
        managed = False
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"Log #{self.logid} - {self.actiontype}"
