from django.contrib import admin
from chat.models import Room, Message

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
