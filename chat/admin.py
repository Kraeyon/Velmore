from django.contrib import admin
from chat.models import (
    Room, Message, Product, Customer, 
    InventoryProduct, Service, AdminStaff, Booking, SystemLog
)

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'description']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['user', 'content_preview', 'room', 'is_ai_response', 'timestamp']
    list_filter = ['is_ai_response', 'timestamp']
    search_fields = ['content', 'user__username']
    
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'created_at', 'updated_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['customerid', 'firstname', 'lastname', 'email', 'phonenumber']
    search_fields = ['firstname', 'lastname', 'email']


@admin.register(InventoryProduct)
class InventoryProductAdmin(admin.ModelAdmin):
    list_display = ['productid', 'prod_name', 'prod_type', 'stockquantity', 'price', 'status_display']
    list_filter = ['prod_type', 'availability']
    search_fields = ['prod_name', 'prod_description']


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['serviceid', 'serv_name', 'baseprice', 'isactive']
    list_filter = ['isactive']
    search_fields = ['serv_name', 'serv_description']


@admin.register(AdminStaff)
class AdminStaffAdmin(admin.ModelAdmin):
    list_display = ['staffid', 'firstname', 'lastname', 'email', 'role']
    search_fields = ['firstname', 'lastname', 'email']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['bookingid', 'customer_name', 'bookingdate', 'status', 'price']
    list_filter = ['status', 'bookingdate']
    search_fields = ['bookingid']


@admin.register(SystemLog)
class SystemLogAdmin(admin.ModelAdmin):
    list_display = ['logid', 'actiontype', 'usertype', 'timestamp', 'userid']
    list_filter = ['actiontype', 'usertype', 'timestamp']
    search_fields = ['description']
