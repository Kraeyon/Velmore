# chat/views/google_style_auth.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from chat.models import Customer
import re


def google_style_signup(request):
    """Google-style signup - just email and name"""
    if request.user.is_authenticated:
        return redirect('chat:homepage')
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        
        # Validate email
        if not email or not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            messages.error(request, 'Please enter a valid email address.')
            return render(request, 'chat/google_style_signup.html')
        
        # Check if user exists
        if User.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists. Please sign in.')
            return redirect('chat:google_style_login')
        
        # Create username from email
        username = email.split('@')[0]
        base_username = username
        counter = 1
        while User.objects.filter(username=username).exists():
            username = f"{base_username}{counter}"
            counter += 1
        
        # Create user (no password needed)
        user = User.objects.create_user(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name
        )
        user.set_unusable_password()  # No password login
        user.save()
        
        # Create customer record
        Customer.objects.create(
            firstname=first_name,
            lastname=last_name,
            email=email
        )
        
        # Log them in
        login(request, user, backend='django.contrib.auth.backends.ModelBackend')
        messages.success(request, f'Welcome {first_name}! Your account has been created.')
        return redirect('chat:homepage')
    
    return render(request, 'chat/google_style_signup.html')


def google_style_login(request):
    """Google-style login - just email, no password"""
    if request.user.is_authenticated:
        return redirect('chat:homepage')
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        
        # Validate email
        if not email:
            messages.error(request, 'Please enter your email address.')
            return render(request, 'chat/google_style_login.html')
        
        # Find user by email
        try:
            user = User.objects.get(email=email)
            # Log them in without password
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect('chat:homepage')
        except User.DoesNotExist:
            messages.error(request, 'No account found with this email. Please sign up first.')
            return redirect('chat:google_style_signup')
    
    return render(request, 'chat/google_style_login.html')
