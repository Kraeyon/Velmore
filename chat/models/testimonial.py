from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator


class Testimonial(models.Model):
    id = models.AutoField(primary_key=True)
    customer_name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100, blank=True, null=True)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=5
    )
    feedback = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'testimonial'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.customer_name} - {self.rating} stars"

    def get_initial(self):
        """Get first letter of customer name for avatar"""
        return self.customer_name[0].upper() if self.customer_name else "?"

    def get_avatar_color(self):
        """Generate consistent color based on name"""
        colors = [
            'from-amber-400 to-amber-600',
            'from-green-400 to-green-600',
            'from-blue-400 to-blue-600',
            'from-purple-400 to-purple-600',
            'from-pink-400 to-pink-600',
            'from-red-400 to-red-600',
            'from-teal-400 to-teal-600',
        ]
        return colors[hash(self.customer_name) % len(colors)]
