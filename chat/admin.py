from django.contrib import admin
from chat.models import (
    Room, Message, Product, Customer, 
    InventoryProduct, Service, AdminStaff, Booking, SystemLog, ChatbotSettings
)

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by', 'created_at', 'message_count']
    list_filter = ['created_at', 'created_by']
    search_fields = ['name', 'description', 'created_by__username']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    
    def message_count(self, obj):
        return obj.messages.count()
    message_count.short_description = 'Messages'

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['user', 'content_preview', 'room', 'is_ai_response', 'timestamp']
    list_filter = ['is_ai_response', 'timestamp', 'room', 'user']
    search_fields = ['content', 'user__username', 'room__name']
    readonly_fields = ['timestamp']
    date_hierarchy = 'timestamp'
    list_per_page = 50
    
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('user', 'room')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'created_at', 'updated_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at', 'updated_at']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['customerid', 'firstname', 'lastname', 'email', 'phonenumber']
    search_fields = ['firstname', 'lastname', 'email', 'phonenumber']
    list_per_page = 50


@admin.register(InventoryProduct)
class InventoryProductAdmin(admin.ModelAdmin):
    list_display = ['productid', 'prod_name', 'prod_type', 'stockquantity', 'price', 'status_display']
    list_filter = ['prod_type', 'availability']
    search_fields = ['prod_name', 'prod_description']
    list_editable = ['stockquantity', 'price']
    list_per_page = 50


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['serviceid', 'serv_name', 'baseprice', 'isactive']
    list_filter = ['isactive']
    search_fields = ['serv_name', 'serv_description']
    list_editable = ['baseprice', 'isactive']


@admin.register(AdminStaff)
class AdminStaffAdmin(admin.ModelAdmin):
    list_display = ['staffid', 'firstname', 'lastname', 'email', 'role']
    search_fields = ['firstname', 'lastname', 'email']
    list_filter = ['role']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['bookingid', 'customer_name', 'bookingdate', 'status', 'price']
    list_filter = ['status', 'bookingdate']
    search_fields = ['bookingid']
    date_hierarchy = 'bookingdate'
    list_editable = ['status']
    list_per_page = 50


@admin.register(SystemLog)
class SystemLogAdmin(admin.ModelAdmin):
    list_display = ['logid', 'actiontype', 'usertype', 'timestamp', 'userid']
    list_filter = ['actiontype', 'usertype', 'timestamp']
    search_fields = ['description', 'userid']
    readonly_fields = ['timestamp']
    date_hierarchy = 'timestamp'
    list_per_page = 100


@admin.register(ChatbotSettings)
class ChatbotSettingsAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'sublimation_price', 'tarpaulin_price', 'lanyard_price', 'mug_price', 'contact_phone']
    readonly_fields = ['updated_at']
    
    fieldsets = (
        ('Pricing Information', {
            'fields': ('sublimation_price', 'tarpaulin_price', 'lanyard_price', 'mug_price'),
            'description': 'Set starting prices for products shown in chatbot responses'
        }),
        ('Contact Information', {
            'fields': ('contact_phone', 'contact_email'),
            'description': 'Contact details shown to customers'
        }),
        ('Delivery Times', {
            'fields': ('metro_delivery_days', 'provincial_delivery_days'),
            'description': 'Estimated delivery timeframes'
        }),
        ('Turnaround Times', {
            'fields': ('standard_turnaround', 'rush_turnaround'),
            'description': 'Production timeframes for orders'
        }),
        ('System', {
            'fields': ('updated_at',),
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one settings instance
        return not ChatbotSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Don't allow deletion of settings
        return False
