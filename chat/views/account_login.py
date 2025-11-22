# chat/account_login.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.contrib import messages
from chat.models import Message, Room
from chat.forms import CustomUserCreationForm

def landing_page(request):
    """Landing page for non-authenticated users"""
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('chat:admin_dashboard')
        return redirect('chat:user_dashboard')
    return render(request, 'chat/landing.html')

def user_login(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('chat:admin_dashboard')
        return redirect('chat:user_dashboard') 
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                if user.is_staff:
                    return redirect('chat:admin_dashboard')
                return redirect('chat:user_dashboard')
    else:
        form = AuthenticationForm()
    
    return render(request, 'chat/login.html', {'form': form})

def user_register(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('chat:admin_dashboard')
        return redirect('chat:user_dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome {user.first_name}! Your account has been created successfully.')
            return redirect('chat:user_dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'chat/register.html', {'form': form})

@login_required
def dashboard(request):
    # Redirect to appropriate dashboard based on user type
    if request.user.is_staff:
        return redirect('chat:admin_dashboard')
    return redirect('chat:user_dashboard')

@login_required
def user_dashboard(request):
    user_messages = Message.objects.filter(user=request.user).order_by('-timestamp')[:5]
    user_rooms = Room.objects.filter(created_by=request.user)
    context = {
        'recent_messages': user_messages,
        'my_rooms': user_rooms,
    }
    return render(request, 'chat/user_dashboard.html', context)

@staff_member_required
def admin_dashboard(request):
    total_users = User.objects.count()
    total_messages = Message.objects.count()
    total_rooms = Room.objects.count()
    recent_messages = Message.objects.all().order_by('-timestamp')[:10]
    
    context = {
        'total_users': total_users,
        'total_messages': total_messages,
        'total_rooms': total_rooms,
        'recent_messages': recent_messages,
    }
    return render(request, 'chat/admin_dashboard.html', context)

@login_required
def chat_home(request):
    messages = Message.objects.all()
    return render(request, 'chat/home.html', {'messages': messages})

@login_required
def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'chat/rooms.html', {'rooms': rooms})
