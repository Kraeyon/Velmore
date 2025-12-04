from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class AdminNotificationDismissal(models.Model):
    """
    Tracks which notification types have been dismissed by admin users.
    When an admin clicks to dismiss a notification category, we store the 
    count at that time. If new items appear (count increases), the notification shows again.
    """
    NOTIFICATION_TYPES = [
        ('chat', 'Chat Messages'),
        ('live_agent', 'Live Agent Requests'),
        ('new_orders', 'New Orders'),
        ('low_stock', 'Low Stock'),
        ('out_of_stock', 'Out of Stock'),
    ]
    
    admin = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notification_dismissals')
    notification_type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES)
    dismissed_count = models.IntegerField(default=0)  # Count when dismissed
    dismissed_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['admin', 'notification_type']
        verbose_name = 'Admin Notification Dismissal'
        verbose_name_plural = 'Admin Notification Dismissals'
    
    def __str__(self):
        return f"{self.admin.username} - {self.notification_type} (dismissed: {self.dismissed_count})"
