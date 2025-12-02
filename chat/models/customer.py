from django.db import models
from django.utils import timezone


class Customer(models.Model):
    customerid = models.AutoField(primary_key=True)
    firstname = models.CharField(max_length=100, blank=True, null=True)
    lastname = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(max_length=150, blank=True, null=True, unique=True)
    phonenumber = models.CharField(max_length=50, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    accountcreated = models.DateTimeField(default=timezone.now)
    passwordhash = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'customer'
        managed = True
    
    def __str__(self):
        if self.firstname:
            return f"{self.firstname} {self.lastname}"
        return f"Customer {self.customerid}"
