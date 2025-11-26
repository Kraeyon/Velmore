#!/usr/bin/env python
"""
Interactive Google Sign-In Setup Script
This will guide you through setting up Google OAuth for your Django app
"""
import os
import sys
import webbrowser
from pathlib import Path

def print_header(text):
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")

def print_step(number, text):
    print(f"\n📍 STEP {number}: {text}")
    print("-" * 60)

def main():
    print_header("Google Sign-In Setup Wizard")
    print("This wizard will help you set up Google OAuth authentication")
    print("for your Velmore Arts application.\n")
    
    input("Press Enter to begin...")
    
    # Step 1: Open Google Cloud Console
    print_step(1, "Create Google OAuth Credentials")
    print("\nI will open Google Cloud Console in your browser.")
    print("Follow these steps:\n")
    print("1. Sign in with your Google account")
    print("2. Create a new project (or select existing)")
    print("3. Click 'Create Credentials' → 'OAuth client ID'")
    print("4. If prompted, configure OAuth consent screen:")
    print("   - User Type: External")
    print("   - App name: Velmore Arts")
    print("   - Add your email as support and developer contact")
    print("   - Click Save and Continue through all steps")
    
    response = input("\nOpen Google Cloud Console now? (y/n): ")
    if response.lower() == 'y':
        webbrowser.open('https://console.cloud.google.com/apis/credentials')
    
    input("\nPress Enter once you've created a project and are ready to create OAuth credentials...")
    
    # Step 2: Configure OAuth Client
    print_step(2, "Configure OAuth Client ID")
    print("\nNow create the OAuth client ID:\n")
    print("1. Click 'Create Credentials' → 'OAuth client ID'")
    print("2. Application type: Web application")
    print("3. Name: Velmore Arts Web Client")
    print("4. Authorized redirect URIs - ADD BOTH:")
    print("   http://localhost:8000/accounts/google/login/callback/")
    print("   http://127.0.0.1:8000/accounts/google/login/callback/")
    print("\n5. Click 'Create'")
    print("6. Copy your Client ID and Client Secret")
    
    input("\nPress Enter once you have your Client ID and Client Secret...")
    
    # Step 3: Get credentials from user
    print_step(3, "Enter Your Credentials")
    print("\nPaste your credentials below:\n")
    
    client_id = input("Google Client ID: ").strip()
    client_secret = input("Google Client Secret: ").strip()
    
    if not client_id or not client_secret:
        print("\n❌ Error: Both Client ID and Secret are required!")
        sys.exit(1)
    
    # Step 4: Update .env file
    print_step(4, "Updating Configuration Files")
    
    env_path = Path('.env')
    if env_path.exists():
        with open(env_path, 'r') as f:
            env_content = f.read()
        
        # Replace placeholder values
        env_content = env_content.replace(
            'GOOGLE_CLIENT_ID=your_google_client_id_here',
            f'GOOGLE_CLIENT_ID={client_id}'
        )
        env_content = env_content.replace(
            'GOOGLE_CLIENT_SECRET=your_google_client_secret_here',
            f'GOOGLE_CLIENT_SECRET={client_secret}'
        )
        
        with open(env_path, 'w') as f:
            f.write(env_content)
        
        print("✅ Updated .env file with your credentials")
    else:
        print("❌ Error: .env file not found!")
        sys.exit(1)
    
    # Step 5: Configure Django
    print_step(5, "Configuring Django")
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
    
    try:
        import django
        django.setup()
        
        from django.contrib.sites.models import Site
        from allauth.socialaccount.models import SocialApp
        
        # Update Site
        site = Site.objects.get(id=1)
        site.domain = 'localhost:8000'
        site.name = 'Velmore Arts'
        site.save()
        print("✅ Configured Site settings")
        
        # Create or update Social App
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
        
        # Add site to social app
        if site not in social_app.sites.all():
            social_app.sites.add(site)
        
        print("✅ Configured Google OAuth in Django")
        
    except Exception as e:
        print(f"❌ Error configuring Django: {e}")
        print("\nYou can manually configure in Django Admin:")
        print("1. Go to http://localhost:8000/admin/")
        print("2. Sites → Update domain to 'localhost:8000'")
        print("3. Social applications → Add Google OAuth")
    
    # Step 6: Success!
    print_header("Setup Complete! 🎉")
    print("Google Sign-In is now configured for your application.\n")
    print("Next steps:")
    print("1. Start your server: python manage.py runserver")
    print("2. Go to: http://localhost:8000/login/")
    print("3. Click 'Continue with Google'")
    print("4. Sign in with your Google account\n")
    print("Your users can now sign in with Google! ✨")
    print("\nNote: Make sure your Django server is running.")
    
    response = input("\nWould you like to start the server now? (y/n): ")
    if response.lower() == 'y':
        print("\nStarting Django server...")
        os.system('python manage.py runserver')

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
