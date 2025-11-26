from django.db import models


class ChatbotSettings(models.Model):
    """Settings for chatbot responses - prices and contact info"""
    
    # Pricing
    sublimation_price = models.DecimalField(max_digits=10, decimal_places=2, default=150.00, help_text="Starting price for sublimation")
    tarpaulin_price = models.DecimalField(max_digits=10, decimal_places=2, default=500.00, help_text="Starting price for tarpaulin")
    lanyard_price = models.DecimalField(max_digits=10, decimal_places=2, default=50.00, help_text="Starting price for lanyards")
    mug_price = models.DecimalField(max_digits=10, decimal_places=2, default=200.00, help_text="Starting price for mugs")
    
    # Contact Information
    contact_phone = models.CharField(max_length=50, default="(123) 456-7890", help_text="Contact phone number")
    contact_email = models.EmailField(blank=True, null=True, help_text="Contact email (optional)")
    
    # Delivery Info
    metro_delivery_days = models.CharField(max_length=50, default="1-2 days", help_text="Metro Manila delivery time")
    provincial_delivery_days = models.CharField(max_length=50, default="3-5 days", help_text="Provincial delivery time")
    
    # Turnaround Time
    standard_turnaround = models.CharField(max_length=100, default="3-5 business days", help_text="Standard turnaround time")
    rush_turnaround = models.CharField(max_length=100, default="1-2 business days (additional fee applies)", help_text="Rush order turnaround")
    
    # Custom Responses
    greeting_message = models.TextField(
        default="Hello! Welcome to Velmore Arts & Printing Services! 👋 How can I help you today? We offer sublimation, tarpaulin printing, lanyards, and more!",
        help_text="Response when customer greets the chatbot"
    )
    default_message = models.TextField(
        default="Thank you for your message! 😊\n\nI'm here to help with:\n• Product information\n• Pricing\n• Orders\n• Delivery\n• Custom designs\n\nWhat would you like to know? Or contact our team directly at {contact_phone} for immediate assistance!",
        help_text="Default response when chatbot doesn't understand. Use {contact_phone} for phone number."
    )
    
    # Business Information
    business_hours = models.CharField(max_length=100, default="Mon-Fri 9AM-6PM, Sat 9AM-3PM", help_text="Business operating hours")
    business_address = models.TextField(default="123 Main Street, Manila, Philippines", help_text="Physical business address")
    facebook_link = models.URLField(max_length=200, blank=True, default="", help_text="Facebook page URL (optional)")
    minimum_order_qty = models.IntegerField(default=50, help_text="Minimum order quantity for bulk orders")
    
    # Meta
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Chatbot Settings"
        verbose_name_plural = "Chatbot Settings"
    
    def __str__(self):
        return f"Chatbot Settings (Updated: {self.updated_at.strftime('%Y-%m-%d %H:%M')})"
    
    @classmethod
    def get_settings(cls):
        """Get or create settings instance"""
        settings, created = cls.objects.get_or_create(pk=1)
        return settings
