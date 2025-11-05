# Velmoda Arts & Printing Services - Django Web Application

A modern web application for managing printing services with built-in chat functionality and AI integration (coming soon).

## Features

- ✅ **User Authentication**: Login and registration with beautiful UI
- ✅ **Dashboard**: Professional yellow-themed dashboard with statistics
- ✅ **Chat System**: Message and room management (AI integration ready)
- ✅ **Admin Panel**: Django admin for managing users, messages, and rooms
- 🔜 **AI Chat Integration**: Planned for future implementation

## Project Structure

```
appdev/
├── chat/                   # Main application
│   ├── models/            # Database models (Message, Room)
│   ├── views/             # View functions
│   ├── templates/         # HTML templates
│   ├── urls/              # URL routing
│   └── admin.py           # Admin configuration
├── mysite/                # Django project settings
├── static/                # CSS, JS, images
└── manage.py              # Django management script
```

## Setup Instructions

### 1. Install Python Dependencies

Make sure you have Python 3.8+ installed, then run:

```bash
pip install django
```

### 2. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 4. Run the Development Server

```bash
python manage.py runserver
```

Visit http://localhost:8000 in your browser.

## URLs

- **Home/Dashboard**: http://localhost:8000/
- **Login**: http://localhost:8000/login/
- **Register**: http://localhost:8000/register/
- **Chat**: http://localhost:8000/chat/
- **Rooms**: http://localhost:8000/rooms/
- **Admin Panel**: http://localhost:8000/admin/

## Design

The application uses a professional yellow and black color scheme inspired by the Velmoda Arts branding:
- Primary Color: `#F5B800` (Golden Yellow)
- Secondary Color: `#C69320` (Dark Gold)
- Accent Color: `#1a1a1a` (Almost Black)

## Database Models

### Room
- `name`: Room name
- `description`: Room description
- `created_at`: Creation timestamp
- `created_by`: User who created the room

### Message
- `room`: Associated room (optional)
- `user`: Message author
- `content`: Message text
- `timestamp`: When message was sent
- `is_ai_response`: Flag for AI-generated messages (for future use)

## Future Enhancements

1. **AI Chat Integration**: Integrate with OpenAI or similar AI service
2. **Real-time Chat**: WebSocket support for live messaging
3. **File Uploads**: Support for images and documents
4. **Order Management**: Track printing orders
5. **Inventory System**: Manage printing supplies
6. **Sales Reports**: Generate business analytics

## Development Notes

- The chat AI integration placeholder is ready - just need to add AI service
- All models use proper relationships and are prepared for scaling
- Admin panel is configured for easy content management
- Responsive design works on mobile and desktop

## License

This project is for educational purposes.
