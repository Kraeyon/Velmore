# chat/views.py
from django.shortcuts import render
from ..models import Message, Room

def chat_home(request):
    messages = Message.objects.all()
    return render(request, 'chat/home.html', {'messages': messages})

def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'chat/rooms.html', {'rooms': rooms})
