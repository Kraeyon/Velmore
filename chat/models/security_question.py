from django.db import models
from django.contrib.auth.models import User


class UserSecurityQuestion(models.Model):
    SECURITY_QUESTIONS = [
        ('pet', "What is your pet's name?"),
        ('school', "What was the name of your first school?"),
        ('city', "In what city were you born?"),
        ('mother', "What is your mother's maiden name?"),
        ('friend', "What is the name of your childhood best friend?"),
        ('food', "What is your favorite food?"),
        ('movie', "What is your favorite movie?"),
        ('teacher', "What was the name of your favorite teacher?"),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='security_question')
    question = models.CharField(max_length=20, choices=SECURITY_QUESTIONS)
    answer = models.CharField(max_length=255)  # Stored as lowercase for comparison
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_security_question'
    
    def check_answer(self, answer):
        """Check if the provided answer matches (case-insensitive)"""
        return self.answer.lower().strip() == answer.lower().strip()
    
    def __str__(self):
        return f"{self.user.username}'s security question"
