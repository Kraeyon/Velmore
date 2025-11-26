#!/usr/bin/env python
"""
Quick setup script to make Google OAuth usable with test credentials
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp

def setup_test_oauth():
    print("=" * 60)
    print("Setting up Google OAuth for Testing")
    print("=" * 60)
    print()
    
    # Update Site
    print("Configuring site...")
    site = Site.objects.get(id=1)
    site.domain = 'localhost:8000'
    site.name = 'Velmore Arts'
    site.save()
    print(f"✓ Site: {site.domain}")
    print()
    
    # Get credentials from user
    print("Enter your Google OAuth credentials:")
    print("(Get them from: https://console.cloud.google.com/apis/credentials)")
    print()
    
    client_id = input("Google Client ID: ").strip()
    client_secret = input("Google Client Secret: ").strip()
    
    if not client_id or not client_secret:
        print("\n❌ Error: Both Client ID and Secret are required!")
        return
    
    # Create or update Social App
    print("\nConfiguring Google OAuth...")
    social_app, created = SocialApp.objects.get_