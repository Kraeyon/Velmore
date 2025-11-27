from django.db import models
from django.utils import timezone


class InventoryProduct(models.Model):
    """Model for inventory products based on the database schema"""
    productid = models.AutoField(primary_key=True, db_column='productid')
    prod_name = models.CharField(max_length=150, blank=True, null=True)
    prod_description = models.TextField(blank=True, null=True)
    prod_type = models.CharField(max_length=50, blank=True, null=True)
    availability = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    stockquantity = models.IntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    
    class Meta:
        db_table = 'product'
        managed = True
    
    def __str__(self):
        return self.prod_name or f"Product {self.productid}"
    
    @property
    def category(self):
        """Use prod_type as category"""
        return self.prod_type
    
    @property
    def unit(self):
        """Default unit"""
        return 'pieces'
    
    @property
    def supplier(self):
        """Default supplier"""
        return 'N/A'
    
    @property
    def status(self):
        """Return stock status"""
        if self.stockquantity == 0:
            return 'out-of-stock'
        elif self.stockquantity < 20:
            return 'low-stock'
        return 'in-stock'
    
    @property
    def status_display(self):
        """Return human-readable status"""
        if self.stockquantity == 0:
            return 'Out of Stock'
        elif self.stockquantity < 20:
            return 'Low Stock'
        return 'In Stock'


class Service(models.Model):
    """Model for services based on the database schema"""
    serviceid = models.AutoField(primary_key=True, db_column='serviceid')
    serv_name = models.CharField(max_length=150, blank=True, null=True)
    serv_description = models.TextField(blank=True, null=True)
    baseprice = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    estimatedproductiontime = models.IntegerField(blank=True, null=True)
    isactive = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'service'
        managed = False
    
    def __str__(self):
        return self.serv_name or f"Service {self.serviceid}"
