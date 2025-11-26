import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp

print("=== SITES ===")
sites = Site.objects.all()
for site in sites:
    print(f"ID: {site.id}, Domain: {site.domain}, Name: {site.name}")

print("\n=== SOCIAL APPS ===")
apps = SocialApp.objects.all()
for app in apps:
    print(f"ID: {app.id}, Provider: {app.provider}, Name: '{app.name}'")
    print(f"  Sites: {[f'{s.id}:{s.domain}' for s in app.sites.all()]}")

print("\n=== CHECKING FOR DUPLICATES ===")
# Check if the app is associated with multiple sites
app = SocialApp.objects.get(id=1)
site_count = app.sites.count()
print(f"Google OAuth app is associated with {site_count} site(s)")

if site_count > 1:
    print("⚠️ The app is associated with multiple sites!")
    print("This might cause the MultipleObjectsReturned error")
    print("\nRemoving extra site associations...")
    # Keep only the first site
    sites_list = list(app.sites.all())
    for site in sites_list[1:]:
        app.sites.remove(site)
        print(f"  Removed site: {site.domain}")
    print("✅ Fixed!")
