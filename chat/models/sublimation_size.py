from django.db import models
from .category import ProductCategory


class ProductSize(models.Model):
    """Model for product sizes linked to categories"""
    sizeid = models.AutoField(primary_key=True)
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.CASCADE,
        related_name='sizes',
        help_text="Category this size belongs to"
    )
    name = models.CharField(max_length=50, help_text="Size name (e.g., XS, S, M, L, XL)")
    description = models.CharField(max_length=200, blank=True, null=True, help_text="Optional description")
    display_order = models.IntegerField(default=0, help_text="Order in which sizes appear in dropdown")
    is_active = models.BooleanField(default=True, help_text="Whether this size is available for selection")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'product_size'
        managed = True
        ordering = ['display_order', 'name']
        unique_together = ['category', 'name']

    def __str__(self):
        return f"{self.name} ({self.category.name})"


# Keep SublimationSize as alias for backward compatibility
SublimationSize = ProductSize
