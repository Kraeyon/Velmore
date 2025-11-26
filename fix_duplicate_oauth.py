#!/usr/bin/env python
"""
Fix duplicate Google OAuth apps in database
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from allauth.socialaccount.models import SocialApp

print("=" * 60)
print("Fixing Duplicate Google OAuth Apps")
print("=" * 60)
print()

# Get all Google apps
google_apps = SocialApp.objects.filter(provider='google')
print(f"Found {google_apps.count()} Google OAuth apps")
print()

if google_apps.count() > 1:
    print("Removing duplicates...")
    # Keep the first one with credentials, delete the rest
    kept_app = None
    for app in google_apps:
        if app.client_id and app.client_id != 'your_google_client_id_here':
            kept_app = app
            print(f"✓ Keeping: {app.name} (ID: {app.id})")
            break
    
    # Delete all others
    for app in google_apps:
        if app != kept_app:
            print(f"✗ Deleting: {app.name or 'Unnamed'} (ID: {app.id})")
            app.delete()
    
    print()
    print("=" * 60)
    print("✓ Fixed! Only one Google OAuth app remains")
    print("=" * 60)
else:
    print("✓ No duplicates found")

print()
print("Current Google OAuth apps:")
for app in SocialApp.objects.filter(provider='google'):
    print(f"  - {app.name}: {app.client_id}")
