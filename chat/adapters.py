# chat/adapters.py
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from chat.models import Customer


class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    """Custom adapter to handle Google OAuth sign-in"""
    
    def pre_social_login(self, request, sociallogin):
        """
        Invoked just after a user successfully authenticates via a social provider,
        but before the login is actually processed.
        """
        # If user is already logged in, do nothing
        if sociallogin.is_existing:
            return
        
        # Check if user exists with this email
        if sociallogin.account.provider == 'google':
            email = sociallogin.account.extra_data.get('email')
            if email:
                from django.contrib.auth.models import User
                try:
                    user = User.objects.get(email=email)
                    # Connect this social account to the existing user
                    sociallogin.connect(request, user)
                except User.DoesNotExist:
                    pass
    
    def save_user(self, request, sociallogin, form=None):
        """
        Saves a newly signed up social login user.
        Also creates a Customer record.
        """
        user = super().save_user(request, sociallogin, form)
        
        # Create Customer record for Google sign-in users
        if sociallogin.account.provider == 'google':
            extra_data = sociallogin.account.extra_data
            
            # Get or create customer
            Customer.objects.get_or_create(
                email=user.email,
                defaults={
                    'firstname': user.first_name or extra_data.get('given_name', ''),
                    'lastname': user.last_name or extra_data.get('family_name', ''),
                }
            )
        
        return user
