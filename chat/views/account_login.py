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

def homepage(request):
    """Homepage - now accessible for all users"""
    # No redirect - show homepage with personalized nav for logged-in users
    return render(request, 'chat/homepage.html')

def about_page(request):
    """About page - accessible for all users"""
    return render(request, 'chat/about.html')

def products_page(request):
    """Products page - accessible for all users"""
    return render(request, 'chat/products.html')

def contact_page(request):
    """Contact page with form - accessible for all users"""
    if request.method == 'POST':
        # Get form data
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        quantity = request.POST.get('quantity')
        products = request.POST.getlist('products')
        message = request.POST.get('message')
        referral = request.POST.get('referral')
        
        # Here you can process the form data (save to database, send email, etc.)
        # For now, just show a success message
        messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
        return redirect('chat:contact')
    
    return render(request, 'chat/contact.html')

def user_login(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('chat:admin_dashboard')
        return redirect('chat:homepage')
    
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
                return redirect('chat:homepage')
    else:
        form = AuthenticationForm()
    
    return render(request, 'chat/login.html', {'form': form})

def user_register(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('chat:admin_dashboard')
        return redirect('chat:homepage')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome {user.first_name}! Your account has been created successfully.')
            return redirect('chat:homepage')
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
    return redirect('chat:homepage')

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

@staff_member_required
def admin_orders(request):
    # Add your orders logic here
    context = {}
    return render(request, 'chat/admin_orders.html', context)

@staff_member_required
def admin_inventory(request):
    # Add your inventory logic here
    context = {}
    return render(request, 'chat/admin_inventory.html', context)

@staff_member_required
def admin_chat(request):
    # Add your chat logic here
    context = {}
    return render(request, 'chat/admin_chat.html', context)
