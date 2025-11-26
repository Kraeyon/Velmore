# chat/account_login.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.contrib import messages
from decimal import Decimal, InvalidOperation
from chat.models import Message, Room, Product
from chat.forms import CustomUserCreationForm, ProductForm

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
            
            # Create Customer record with phone and address
            from chat.models import Customer
            phone_number = form.cleaned_data.get('phone_number')
            address = form.cleaned_data.get('address')
            
            if phone_number or address:
                try:
                    Customer.objects.create(
                        firstname=user.first_name,
                        lastname=user.last_name,
                        email=user.email,
                        phonenumber=phone_number,
                        address=address
                    )
                except Exception as e:
                    # If Customer creation fails, just log it but don't block registration
                    print(f"Could not create Customer record: {e}")
            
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


@staff_member_required
def admin_products(request):
    products = Product.objects.all()
    form = ProductForm()
    return render(request, 'chat/admin_products.html', {'products': products, 'form': form})


@staff_member_required
def admin_products_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product added successfully.')
            return redirect('chat:admin_products')
        else:
            # Re-render list with errors and show modal
            products = Product.objects.all()
            return render(request, 'chat/admin_products.html', {'products': products, 'form': form, 'show_modal': 'add'})

    return redirect('chat:admin_products')


@staff_member_required
def admin_products_edit(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully.')
            return redirect('chat:admin_products')
        else:
            products = Product.objects.all()
            # indicate which product had errors so the modal can open for that product
            return render(request, 'chat/admin_products.html', {'products': products, 'form': form, 'show_modal': 'edit', 'edit_product_id': product.id})

    return redirect('chat:admin_products')


@staff_member_required
def admin_products_delete(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted.')
    return redirect('chat:admin_products')
