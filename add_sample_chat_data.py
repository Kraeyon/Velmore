import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.auth.models import User
from chat.models import Room, Message
from datetime import datetime, timedelta

def create_sample_chat_data():
    """Create sample chat conversations for testing"""
    
    # Get or create admin user
    admin_user = User.objects.filter(is_staff=True).first()
    if not admin_user:
        print("No admin user found. Please create an admin user first.")
        return
    
    # Get or create admin support room
    admin_room, created = Room.objects.get_or_create(
        name='Admin Support',
        defaults={
            'created_by': admin_user,
            'description': 'Customer support chat'
        }
    )
    
    if created:
        print(f"✓ Created Admin Support room")
    else:
        print(f"✓ Admin Support room already exists")
    
    # Create sample users if they don't exist
    sample_users = [
        {'username': 'juan_delacruz', 'first_name': 'Juan', 'last_name': 'Dela Cruz', 'email': 'juan@example.com'},
        {'username': 'maria_santos', 'first_name': 'Maria', 'last_name': 'Santos', 'email': 'maria@example.com'},
        {'username': 'pedro_reyes', 'first_name': 'Pedro', 'last_name': 'Reyes', 'email': 'pedro@example.com'},
        {'username': 'ana_garcia', 'first_name': 'Ana', 'last_name': 'Garcia', 'email': 'ana@example.com'},
    ]
    
    created_users = []
    for user_data in sample_users:
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'first_name': user_data['first_name'],
                'last_name': user_data['last_name'],
                'email': user_data['email']
            }
        )
        if created:
            user.set_password('password123')
            user.save()
            print(f"✓ Created user: {user.get_full_name()}")
        else:
            print(f"✓ User already exists: {user.get_full_name()}")
        created_users.append(user)
    
    # Create sample conversations
    conversations = [
        {
            'user': created_users[0],  # Juan
            'messages': [
                {'content': 'Hi! I need help with my order #2025-001', 'is_admin': False, 'minutes_ago': 120},
                {'content': 'I placed it yesterday but haven\'t received any confirmation yet', 'is_admin': False, 'minutes_ago': 119},
                {'content': 'Hello Juan! Let me check that for you right away', 'is_admin': True, 'minutes_ago': 118},
                {'content': 'I can see your order here. It\'s currently being processed and you should receive a confirmation email within the next hour.', 'is_admin': True, 'minutes_ago': 117},
                {'content': 'Great! Thank you so much for the quick response 😊', 'is_admin': False, 'minutes_ago': 115},
            ]
        },
        {
            'user': created_users[1],  # Maria
            'messages': [
                {'content': 'When will my sublimation order be ready?', 'is_admin': False, 'minutes_ago': 45},
                {'content': 'Hi Maria! Your sublimation order will be ready by tomorrow afternoon.', 'is_admin': True, 'minutes_ago': 40},
                {'content': 'Perfect! Can I pick it up after 3 PM?', 'is_admin': False, 'minutes_ago': 38},
                {'content': 'Yes, absolutely! We\'ll have it ready for pickup after 3 PM.', 'is_admin': True, 'minutes_ago': 35},
            ]
        },
        {
            'user': created_users[2],  # Pedro
            'messages': [
                {'content': 'Thank you for the great service!', 'is_admin': False, 'minutes_ago': 180},
                {'content': 'The tarpaulin looks amazing!', 'is_admin': False, 'minutes_ago': 179},
                {'content': 'Thank you so much Pedro! We\'re glad you\'re happy with it!', 'is_admin': True, 'minutes_ago': 175},
            ]
        },
        {
            'user': created_users[3],  # Ana
            'messages': [
                {'content': 'Can I get a quote for tarpaulin printing?', 'is_admin': False, 'minutes_ago': 240},
                {'content': 'I need a 3x5 feet tarpaulin', 'is_admin': False, 'minutes_ago': 239},
                {'content': 'Hi Ana! For a 3x5 feet tarpaulin, the price is ₱500. Would you like to proceed?', 'is_admin': True, 'minutes_ago': 235},
                {'content': 'Yes please! How long will it take?', 'is_admin': False, 'minutes_ago': 230},
                {'content': 'It will be ready in 2-3 business days. I\'ll create an order for you now.', 'is_admin': True, 'minutes_ago': 228},
            ]
        },
    ]
    
    # Create messages
    for conv in conversations:
        user = conv['user']
        for msg_data in conv['messages']:
            timestamp = datetime.now() - timedelta(minutes=msg_data['minutes_ago'])
            message_user = admin_user if msg_data['is_admin'] else user
            
            Message.objects.get_or_create(
                room=admin_room,
                user=message_user,
                content=msg_data['content'],
                defaults={
                    'timestamp': timestamp,
                    'is_ai_response': False
                }
            )
        
        print(f"✓ Created conversation with {user.get_full_name()}")
    
    print("\n✅ Sample chat data created successfully!")
    print(f"Total messages: {Message.objects.filter(room=admin_room).count()}")

if __name__ == '__main__':
    create_sample_chat_data()
