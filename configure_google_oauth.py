#!/usr/bin/env python
"""
Script to configure Google OAuth in Django Admin
Run this after setting up your Google OAuth credentials
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp
from django.contrib.auth.models import User

def configure_google_oauth():
    print("=" * 50)
    print("Google OAuth Configuration Script")
    print("=" * 50)
    print()
    
    # Step 1: Update Site
    print("Step 1: Configuring Site...")
    site = Site.objects.get(id=1)
    site.domain = 'localhost:8000'
    site.name = 'Velmore Arts'
    site.save()
    print(f"✓ Site configured: {site.domain}")
    print()
    
    # Step 2: Get Google credentials from environment
    print("Step 2: Checking Google OAuth credentials...")
    client_id = os.environ.get('GOOGLE_CLIENT_ID', '')
    client_secret = os.environ.get('GOOGLE_CLIENT_SECRET', '')
    
    if not client_id or not client_secret:
        print("⚠ WARNING: Google OAuth credentials not found in .env file")
        print()
        print("Please add these to your .env file:")
        print("GOOGLE_CLIENT_ID=your_google_client_id_here")
        print("GOOGLE_CLIENT_SECRET=your_google_client_secret_here")
        print()
        print("Get credentials from: https://console.cloud.google.com/")
        print()
        
        # Ask user if they want to enter manually
        response = input("Do you want to enter credentials now? (y/n): ")
        if response.lower() == 'y':
            client_id = input("Enter Google Client ID: ").strip()
            client_secret = input("Enter Google Client Secret: ").strip()
        else:
            print("Skipping Google OAuth setup. You can configure it later in Django Admin.")
            return
    
    # Step 3: Create or update Social App
    print("Step 3: Configuring Google Social Application...")
    social_app, created = SocialApp.objects.get_or_create(
        provider='google',
        defaults={
            'name': 'Google OAuth',
            'client_id': client_id,
            'secret': client_secret,
        }
    )
    
    if not created:
        social_app.client_id = client_id
        social_app.secret = client_secret
        social_app.save()
        print("✓ Google OAuth app updated")
    else:
        print("✓ Google OAuth app created")
    
    # Add site to social app
    if site not in social_app.sites.all():
        social_app.sites.add(site)
        print("✓ Site linked to Google OAuth app")
    
    print()
    print("=" * 50)
    print("Configuration Complete!")
    print("=" * 50)
    print()
    print("Next steps:")
    print("1. Make sure your Google OAuth redirect URI is set to:")
    print("   http://localhost:8000/accounts/google/login/callback/")
    print()
    print("2. Start your server: python manage.py runserver")
    print()
    print("3. Test Google Sign-In at: http://localhost:8000/login/")
    print()
    print("4. If you need to update settings, go to:")
    print("   http://localhost:8000/admin/socialaccount/socialapp/")
    print()

if __name__ == '__main__':
    try:
        configure_google_oauth()
    except Exception as e:
        print(f"Error: {e}")
        print()
        print("You can manually configure Google OAuth in Django Admin:")
        print("1. Go to http://localhost:8000/admin/")
        print("2. Navigate to Sites and update domain to 'localhost:8000'")
        print("3. Navigate to Social applications and add Google OAuth")
