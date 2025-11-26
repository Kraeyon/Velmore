import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.sites.models import Site

# Get current site
site = Site.objects.get_current()
print(f"Current Site Domain: {site.domain}")
print(f"Site ID: {site.id}")

# The callback URL that Django/allauth uses
callback_url = f"http://{site.domain}/accounts/google/login/callback/"
print(f"\n{'='*70}")
print("DJANGO IS USING THIS REDIRECT URI:")
print(f"{'='*70}")
print(f"\n  {callback_url}")

print(f"\n{'='*70}")
print("FIX THE ERROR:")
print(f"{'='*70}")
print("\n1. Go to: https://console.cloud.google.com/apis/credentials")
print("\n2. Click on your OAuth 2.0 Client ID:")
print("   639049946042-gmo81ekqfsuocu26e3euk9dp04fcvq99.apps.googleusercontent.com")
print("\n3. Under 'Authorized redirect URIs', make sure you have:")
print(f"\n   {callback_url}")
print("\n4. Click 'SAVE'")
print("\n5. Wait 1-2 minutes for Google to update")
print("\n6. Try logging in again")
