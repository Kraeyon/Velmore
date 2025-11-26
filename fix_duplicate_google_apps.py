import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from allauth.socialaccount.models import SocialApp
from django.contrib.sites.models import Site

# Get all social apps
all_apps = SocialApp.objects.all()
print(f"Total SocialApps: {all_apps.count()}")

for app in all_apps:
    print(f"\nApp ID: {app.id}")
    print(f"  Provider: {app.provider}")
    print(f"  Name: '{app.name}'")
    print(f"  Client ID: {app.client_id}")
    print(f"  Sites: {list(app.sites.all())}")

# Check for Google apps specifically
google_apps = SocialApp.objects.filter(provider='google')
print(f"\n\nGoogle apps found: {google_apps.count()}")

# Try to get the app the way allauth does
try:
    from allauth.socialaccount.models import SocialApp
    from django.contrib.sites.models import Site
    
    site = Site.objects.get_current()
    print(f"\nCurrent site: {site}")
    
    # This is how allauth queries
    apps = SocialApp.objects.filter(provider='google', sites=site)
    print(f"Apps for current site: {apps.count()}")
    for app in apps:
        print(f"  - ID: {app.id}, Name: '{app.name}'")
    
    if apps.count() > 1:
        print("\n⚠️ FOUND DUPLICATES! Removing extras...")
        # Keep the first one, delete the rest
        to_keep = apps.first()
        to_delete = apps.exclude(id=to_keep.id)
        print(f"Keeping: ID {to_keep.id} - {to_keep.name}")
        for app in to_delete:
            print(f"Deleting: ID {app.id} - '{app.name}'")
            app.delete()
        print("✅ Duplicates removed!")
    else:
        print("✅ No duplicates found")
        
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
