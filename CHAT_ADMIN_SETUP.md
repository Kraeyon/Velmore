# Admin Chat Setup - Database Integration

## Overview
The admin chat system is now fully integrated with the Django database, allowing real-time messaging between admins and customers.

## Features Implemented

### Backend (Django)
- **Room Model**: Manages chat rooms (Admin Support room created automatically)
- **Message Model**: Stores all chat messages with timestamps
- **API Endpoints**:
  - `GET /api/chat/conversations/` - Get list of all conversations
  - `GET /api/chat/conversation/<user_id>/` - Get messages for specific user
  - `POST /api/chat/send/` - Send a new message

### Frontend (JavaScript)
- Real-time message loading from database
- AJAX-based message sending
- Auto-refresh every 10 seconds
- Search functionality for conversations
- Dark mode toggle with localStorage persistence

### Admin Views
- `admin_chat()` - Main chat interface with conversation list
- `get_conversation()` - API to fetch messages for a user
- `send_message()` - API to send messages
- `get_conversations_list()` - API to list all conversations

## Database Models Used

### Room
- name: Chat room name (e.g., "Admin Support")
- description: Room description
- created_by: Admin who created the room
- created_at: Timestamp

### Message
- room: Foreign key to Room
- user: Foreign key to User (sender)
- content: Message text
- timestamp: When message was sent
- is_ai_response: Boolean for future AI integration

## How to Use

1. **Access Admin Chat**:
   - Navigate to `/admin-dashboard/chat/`
   - Must be logged in as staff member

2. **View Conversations**:
   - All users with messages appear in left sidebar
   - Click on a conversation to view messages
   - Unread count shown as badge

3. **Send Messages**:
   - Type message in input field
   - Press Enter or click send button
   - Message saved to database immediately

4. **Search**:
   - Use search box to filter conversations by name or message content

## Sample Data

Run `python add_sample_chat_data.py` to create:
- 4 sample users (Juan, Maria, Pedro, Ana)
- Admin Support room
- 17 sample messages across 4 conversations

## API Response Format

### Get Conversation
```json
{
  "success": true,
  "messages": [
    {
      "id": 1,
      "content": "Hello!",
      "timestamp": "10:30 AM",
      "date": "November 26, 2025",
      "user": "juan_delacruz",
      "is_admin": false,
      "user_initials": "JD"
    }
  ],
  "user": {
    "id": 2,
    "username": "juan_delacruz",
    "full_name": "Juan Dela Cruz",
    "email": "juan@example.com",
    "initials": "JD"
  }
}
```

### Send Message
```json
{
  "success": true,
  "message": {
    "id": 18,
    "content": "Message text",
    "timestamp": "10:35 AM",
    "user": "admin",
    "is_admin": true,
    "user_initials": "AD"
  }
}
```

## Security
- All views protected with `@staff_member_required` decorator
- CSRF token validation on POST requests
- XSS prevention with HTML escaping
- SQL injection prevention via Django ORM

## Future Enhancements
- WebSocket support for real-time updates
- File attachment support
- Message read receipts
- Typing indicators
- Push notifications
- AI chatbot integration (is_ai_response field ready)
