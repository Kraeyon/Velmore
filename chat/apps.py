from django.apps import AppConfig


class ChatConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'chat'

    def ready(self):
        import os
        if os.environ.get('RUN_MAIN') == 'true':
            self.create_default_superuser()

    def create_default_superuser(self):
        from django.contrib.auth.models import User
        username = 'admin'
        email = 'admin@example.com'
        password = 'admin123'
        
        if not User.objects.filter(username=username).exists():
            User.objects.create_superuser(username, email, password)
            print(f'[Auto] Superuser "{username}" created.')
