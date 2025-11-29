from django.db import models


class ChatbotSettings(models.Model):
    """Settings for chatbot responses - prices and contact info"""
    
    # Pricing - Apparel & DTF
    sublimation_price = models.DecimalField(max_digits=10, decimal_places=2, default=150.00, help_text="Starting price for sublimation")
    dtf_a4_price = models.DecimalField(max_digits=10, decimal_places=2, default=50.00, help_text="DTF A4 size price")
    dtf_a3_price = models.DecimalField(max_digits=10, decimal_places=2, default=80.00, help_text="DTF A3 size price")
    
    # Pricing - Tarpaulin & Banners
    tarpaulin_price = models.DecimalField(max_digits=10, decimal_places=2, default=15.00, help_text="Tarpaulin price per sq.ft")
    
    # Pricing - Stickers & Vinyl
    sticker_price = models.DecimalField(max_digits=10, decimal_places=2, default=50.00, help_text="Starting price for stickers")
    vinyl_price = models.DecimalField(max_digits=10, decimal_places=2, default=100.00, help_text="Starting price for vinyl/decals")
    
    # Pricing - Promotional Items
    lanyard_price = models.DecimalField(max_digits=10, decimal_places=2, default=50.00, help_text="Starting price for lanyards")
    mug_price = models.DecimalField(max_digits=10, decimal_places=2, default=200.00, help_text="Starting price for mugs")
    tumbler_price = models.DecimalField(max_digits=10, decimal_places=2, default=350.00, help_text="Starting price for tumblers")
    keychain_price = models.DecimalField(max_digits=10, decimal_places=2, default=30.00, help_text="Starting price for keychains")
    
    # Pricing - ID & Cards
    id_printing_price = models.DecimalField(max_digits=10, decimal_places=2, default=50.00, help_text="Starting price for ID printing")
    
    # Pricing - Finishing Services
    lamination_price = models.DecimalField(max_digits=10, decimal_places=2, default=20.00, help_text="Lamination price per piece")
    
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
        default="Hello! Welcome to Velmore Arts & Printing Services. How can I help you today? We offer sublimation, tarpaulin printing, DTF printing, lanyards, and more.",
        help_text="Response when customer greets the chatbot"
    )
    default_message = models.TextField(
        default="Thank you for your message.\n\nI'm here to help with:\n• Product information\n• Pricing & Quotations\n• Order status\n• Delivery\n• Custom designs\n\nWhat would you like to know? Or contact our team directly at {contact_phone} for immediate assistance.",
        help_text="Default response when chatbot doesn't understand. Use {contact_phone} for phone number."
    )
    
    # Quotation Response
    quotation_message = models.TextField(
        default="To get a quotation, please provide:\n\nRequired Details:\n• Product type (shirt, tarpaulin, stickers, etc.)\n• Quantity needed\n• Sizes and materials\n• Design requirements\n• Deadline\n\nPricing is based on:\n• Printing method (DTF, sublimation, tarpaulin)\n• Material cost\n• Design complexity\n• Quantity (bulk discounts available)\n• Finishing work (cutting, laminating, heat pressing)\n\nSend your details via:\n• Facebook Messenger\n• Walk-in\n• Call/SMS: {contact_phone}\n• Email (for companies/bulk orders)\n\nWe'll send you a quote with total price, turnaround time, and payment terms.",
        help_text="Response for quotation inquiries. Use {contact_phone} for phone number."
    )
    
    # Order Status Response
    order_status_message = models.TextField(
        default="Order Status Tracking:\n\nYour order goes through these stages:\n\n1. Pending - Order received, awaiting confirmation\n2. Confirmed - Order confirmed, preparing for production\n3. Processing/Printing - Your order is being printed\n4. Completed - Ready for pickup or delivery\n\nTo check your order status:\n• Log in to your account and go to 'My Orders'\n• Or contact us at {contact_phone}\n\nWe update your order status as it progresses.",
        help_text="Response for order status inquiries. Use {contact_phone} for phone number."
    )
    
    # Payment Terms Response
    payment_terms_message = models.TextField(
        default="Payment Information:\n\nWe accept:\n• Cash\n• GCash\n• Bank Transfer\n• Credit/Debit Cards\n\nPayment Procedure:\n1. Downpayment (50%) - Required to confirm and start production\n2. Balance Payment - Due upon pickup or before delivery\n   (For courier deliveries, full payment may be required before dispatch)\n\nReceipts & Proof of Payment:\n• Acknowledgment Receipt for down payments\n• Service Invoice upon product release\n• Each receipt includes: date, customer name, order details, amount paid, and balance\n\nContact us at {contact_phone} for payment arrangements.",
        help_text="Response for payment inquiries. Use {contact_phone} for phone number."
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
