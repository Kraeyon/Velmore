from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


class Room(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rooms')
    
    # Admin takeover fields
    admin_active = models.BooleanField(default=False)
    admin_active_until = models.DateTimeField(null=True, blank=True)
    active_admin = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='active_chats'
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
    
    def is_admin_active(self):
        """Check if an admin is currently active in this chat"""
        if not self.admin_active:
            return False
        if self.admin_active_until and timezone.now() > self.admin_active_until:
            # Admin session expired, reset
            self.admin_active = False
            self.active_admin = None
            self.admin_active_until = None
            self.save()
            return False
        return True
    
    def set_admin_active(self, admin_user, duration_minutes=30):
        """Set admin as active in this chat"""
        self.admin_active = True
        self.active_admin = admin_user
        self.admin_active_until = timezone.now() + timedelta(minutes=duration_minutes)
        self.save()
    
    def end_admin_session(self):
        """End the admin session and return to AI responses"""
        self.admin_active = False
        self.active_admin = None
        self.admin_active_until = None
        self.save()


class Message(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='messages', null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='messages')
    content = models.TextField(blank=True)
    attachment = models.FileField(upload_to='chat_attachments/', null=True, blank=True)
    attachment_type = models.CharField(max_length=20, blank=True, null=True)  # 'image', 'file'
    timestamp = models.DateTimeField(auto_now_add=True)
    is_ai_response = models.BooleanField(default=False)
    read_by_admin = models.BooleanField(default=False)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.user.username}: {self.content[:50] if self.content else '[Attachment]'}"
    
    @property
    def attachment_url(self):
        if self.attachment:
            return self.attachment.url
        return None
    
    @property
    def is_image(self):
        return self.attachment_type == 'image'
