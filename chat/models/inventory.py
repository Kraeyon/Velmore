from django.db import models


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

    @property
    def image_url(self):
        """Return image URL - handles both uploaded files and external URLs"""
        if self.image and str(self.image).strip():
            try:
                # Check if it's an external URL (starts with http)
                image_str = str(self.image)
                if image_str.startswith('http://') or image_str.startswith('https://'):
                    return image_str
                # Otherwise return the media URL
                return self.image.url
            except Exception:
                return None
        return None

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

    @property
    def size_stocks_json(self):
        """Return size stocks and prices as JSON string for template use"""
        import json
        try:
            stocks = {}
            for ss in self.size_stocks.all():
                stocks[str(ss.size.sizeid)] = {
                    'stock': str(ss.stock),
                    'price': str(ss.price)
                }
            return json.dumps(stocks)
        except Exception:
            return '{}'

    @property
    def total_size_stock(self):
        """Return total stock across all sizes"""
        try:
            return sum(ss.stock for ss in self.size_stocks.all())
        except Exception:
            return 0

    @property
    def min_price(self):
        """Return minimum price across all sizes"""
        try:
            prices = [ss.price for ss in self.size_stocks.all() if ss.price > 0]
            return min(prices) if prices else 0
        except Exception:
            return 0

    @property
    def max_price(self):
        """Return maximum price across all sizes"""
        try:
            prices = [ss.price for ss in self.size_stocks.all() if ss.price > 0]
            return max(prices) if prices else 0
        except Exception:
            return 0
