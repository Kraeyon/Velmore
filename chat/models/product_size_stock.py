from django.db import models
from .inventory import InventoryProduct
from .sublimation_size import SublimationSize


class ProductSizeStock(models.Model):
    """Model for tracking stock per product size"""
    product = models.ForeignKey(
        InventoryProduct,
        on_delete=models.CASCADE,
        related_name='size_stocks',
        db_column='productid'
    )
    size = models.ForeignKey(
        SublimationSize,
        on_delete=models.CASCADE,
        related_name='product_stocks',
        db_column='sizeid'
    )
    stock = models.IntegerField(default=0, help_text="Stock quantity for this size")
    
    class Meta:
        db_table = 'product_size_stock'
        managed = True
        unique_together = ['product', 'size']
        ordering = ['size__display_order', 'size__name']
    
    def __str__(self):
        return f"{self.product.prod_name} - {self.size.name}: {self.stock}"
