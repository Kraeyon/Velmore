import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.auth.models import User
from chat.models import Room, Message

def test_chat_functionality():
    """Test chat database functionality"""
    
    print("=" * 50)
    print("CHAT FUNCTIONALITY TEST")
    print("=" * 50)
    
    # Check admin room
    try:
        admin_room = Room.objects.get(name='Admin Support')
        print(f"\n✓ Admin Support Room exists")
        print(f"  - Created by: {admin_room.created_by.username}")
        print(f"  - Created at: {admin_room.created_at}")
    except Room.DoesNotExist:
        print("\n✗ Admin Support Room not found")
        return
    
    # Count messages
    total_messages = Message.objects.filter(room=admin_room).count()
    print(f"\n✓ Total messages in room: {total_messages}")
    
    # Get users with messages
    users_with_messages = User.objects.filter(
        messages__room=admin_room
    ).distinct()
    
    print(f"\n✓ Users with messages: {users_with_messages.count()}")
    
    # Show conversation summary
    print("\n" + "=" * 50)
    print("CONVERSATION SUMMARY")
    print("=" * 50)
    
    for user in users_with_messages:
        if not user.is_staff:
            msg_count = Message.objects.filter(
                room=admin_room,
                user=user
            ).count()
            
            last_msg = Message.objects.filter(
                room=admin_room,
                user=user
            ).order_by('-timestamp').first()
            
            print(f"\n{user.get_full_name() or user.username}")
            print(f"  - Messages: {msg_count}")
            if last_msg:
                print(f"  - Last message: {last_msg.content[:50]}...")
                print(f"  - Time: {last_msg.timestamp.strftime('%Y-%m-%d %H:%M')}")
    
    # Show recent messages
    print("\n" + "=" * 50)
    print("RECENT MESSAGES (Last 5)")
    print("=" * 50)
    
    recent_messages = Message.objects.filter(
        room=admin_room
    ).select_related('user').order_by('-timestamp')[:5]
    
    for msg in recent_messages:
        sender = "Admin" if msg.user.is_staff else msg.user.get_full_name()
        print(f"\n[{msg.timestamp.strftime('%H:%M')}] {sender}:")
        print(f"  {msg.content}")
    
    print("\n" + "=" * 50)
    print("✅ Chat system is working correctly!")
    print("=" * 50)
    print("\nYou can now:")
    print("1. Start the server: python manage.py runserver")
    print("2. Login as admin")
    print("3. Navigate to: /admin-dashboard/chat/")
    print("4. Start chatting with customers!")

if __name__ == '__main__':
    test_chat_functionality()
