# chat/account_login.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.contrib import messages
from decimal import Decimal, InvalidOperation
from chat.models import Message, Room
from chat.forms import CustomUserCreationForm

def homepage(request):
    """Homepage - shows landing page for guests, dashboard for logged-in customers"""
    # Get active testimonials for homepage (with fallback if table doesn't exist)
    testimonials = []
    try:
        from chat.models import Testimonial
        testimonials = list(Testimonial.objects.filter(is_active=True).order_by('-rating', '-created_at'))
    except Exception:
        pass  # Table doesn't exist yet, use fallback in template
    
    if request.user.is_authenticated:
        # If admin, redirect to admin dashboard
        if request.user.is_staff:
            return redirect('chat:admin_dashboard')
        
        # For regular users, show customer dashboard
        from chat.models import Customer, Booking
        
        # Try to find customer by email
        customer = None
        try:
            customer = Customer.objects.get(email=request.user.email)
        except Customer.DoesNotExist:
            # Create customer record if doesn't exist
            customer = Customer.objects.create(
                firstname=request.user.first_name,
                lastname=request.user.last_name,
                email=request.user.email
            )
        
        # Get customer's bookings
        bookings = Booking.objects.filter(customerid=customer).order_by('-bookingdate')
        
        # Calculate statistics
        total_orders = bookings.count()
        pending_orders = bookings.filter(status='Pending').count()
        completed_orders = bookings.filter(status='Completed').count()
        
        context = {
            'customer': customer,
            'bookings': bookings,
            'total_orders': total_orders,
            'pending_orders': pending_orders,
            'completed_orders': completed_orders,
            'show_dashboard': True,
            'testimonials': testimonials,
        }
        return render(request, 'chat/homepage.html', context)
    
    # For guests, show landing page
    return render(request, 'chat/homepage.html', {'show_dashboard': False, 'testimonials': testimonials})

def about_page(request):
    """About page - accessible for all users"""
    return render(request, 'chat/about.html')

def products_page(request):
    """Products page - accessible for all users with search and pagination"""
    from chat.models import InventoryProduct, ProductCategory
    from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
    from django.db.models import Q
    
    # Get query params
    search_query = request.GET.get('search', '').strip()
    selected_category = request.GET.get('category', '')
    
    # Get all available products from inventory with size stocks
    products = InventoryProduct.objects.prefetch_related('size_stocks__size').filter(
        availability=True
    )
    
    # Get categories from ProductCategory model
    categories = ProductCategory.objects.filter(is_active=True).values_list('name', flat=True).order_by('name')
    
    # Also get unique prod_type values from products as fallback
    prod_types = InventoryProduct.objects.filter(
        availability=True
    ).values_list('prod_type', flat=True).distinct().order_by('prod_type')
    prod_types = [c for c in prod_types if c]  # Remove None/empty values
    
    # Combine both sources (ProductCategory + prod_type) and remove duplicates
    all_categories = list(set(list(categories) + prod_types))
    all_categories.sort()
    
    # Apply search filter
    if search_query:
        products = products.filter(
            Q(prod_name__icontains=search_query) |
            Q(prod_type__icontains=search_query) |
            Q(prod_description__icontains=search_query)
        )
    
    # Filter by category if selected
    if selected_category:
        products = products.filter(prod_type=selected_category)
    
    products = products.order_by('prod_name')
    
    # Pagination - 9 items per page (3x3 grid)
    paginator = Paginator(products, 9)
    page = request.GET.get('page', 1)
    
    try:
        products_page = paginator.page(page)
    except PageNotAnInteger:
        products_page = paginator.page(1)
    except EmptyPage:
        products_page = paginator.page(paginator.num_pages)
    
    context = {
        'products': products_page,
        'categories': all_categories,
        'selected_category': selected_category,
        'search_query': search_query,
        'page_obj': products_page,
        'paginator': paginator,
    }
    return render(request, 'chat/products.html', context)

def contact_page(request):
    """Contact page - viewable by all, form submission requires authentication
    
    Contact Form creates a Booking (Custom Order) immediately.
    This is one of the two entry points for orders:
    1. Pre-Orders - from product catalog
    2. Bookings - from Contact Form (custom orders)
    
    Booking Status Flow:
    Pending → For Layout → For Approval → For Printing → QC → Completed
    """
    if request.method == 'POST':
        # Check if user is authenticated for form submission
        if not request.user.is_authenticated:
            messages.error(request, 'Please sign in to submit the contact form.')
            return redirect('chat:login')
        from chat.models import Customer, Booking, AdminStaff, SystemLog
        from decimal import Decimal
        from django.utils import timezone
        from datetime import datetime
        
        # Get form data
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        quantity = request.POST.get('quantity', '1')
        deadline = request.POST.get('deadline', '')
        products = request.POST.getlist('products')
        size = request.POST.get('size', '')
        order_details = request.POST.get('order_details', '')
        
        try:
            
            # Get or create customer
            customer, created = Customer.objects.get_or_create(
                email=email,
                defaults={
                    'firstname': first_name,
                    'lastname': last_name,
                    'phonenumber': phone
                }
            )
            
            # Get first admin staff for assignment
            admin_staff = AdminStaff.objects.first()
            if not admin_staff:
                # Create default admin if none exists
                admin_staff = AdminStaff.objects.create(
                    firstname='Admin',
                    lastname='User',
                    email='admin@velmore.com',
                    role='Manager'
                )
            
            # Build description for the booking
            products_str = ', '.join(products) if products else 'General Inquiry'
            description = f"Category: {products_str}\n"
            if size:
                description += f"Size: {size}\n"
            description += f"Quantity: {quantity}\n"
            if deadline:
                description += f"Deadline: {deadline}\n"
            if order_details:
                description += f"Details: {order_details}"
            
            # Parse deadline date if provided
            deadline_date = None
            if deadline:
                try:
                    deadline_date = datetime.strptime(deadline, '%Y-%m-%d').date()
                except ValueError:
                    pass
            
            # Handle logo/attachment upload
            logo_file = request.FILES.get('logo')
            
            # Create booking as Custom Order (source='custom')
            booking = Booking.objects.create(
                customerid=customer,
                adminid=admin_staff,
                bookingdate=timezone.now(),
                status='Pending',
                price=Decimal('0.00'),  # Will be updated by admin
                source='custom',  # Custom order from contact form
                description=description,
                deadline=deadline_date,
                total_items=int(quantity) if quantity.isdigit() else 1,
                attachment=logo_file  # Save the uploaded logo/attachment
            )
            
            # Create system log
            SystemLog.objects.create(
                actiontype='Booking Created',
                usertype='customer',
                description=f'New custom order from {first_name} {last_name} - Booking #{booking.bookingid}',
                userid=customer.customerid
            )
            
            messages.success(request, f'Thank you for your inquiry! Your customization request #{booking.bookingid} has been received. We will contact you soon.')
            return redirect('chat:contact')
            
        except Exception as e:
            messages.error(request, f'An error occurred. Please try again or contact us directly.')
            print(f"Contact form error: {e}")
    
    # Get categories with their sizes for dropdown
    from chat.models import ProductCategory, ProductSize
    import json
    
    categories = list(ProductCategory.objects.filter(is_active=True).values_list('name', flat=True))
    
    # Build category-sizes mapping for JavaScript
    category_sizes = {}
    for cat in ProductCategory.objects.filter(is_active=True).prefetch_related('sizes'):
        category_sizes[cat.name] = [
            {'id': size.sizeid, 'name': size.name, 'description': size.description or ''}
            for size in cat.sizes.filter(is_active=True).order_by('display_order', 'name')
        ]
    
    # Get user info if authenticated
    user_info = {}
    if request.user.is_authenticated:
        user_info = {
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
            'phone': '',
        }
        # Try to get phone from Customer model
        from chat.models import Customer
        try:
            customer = Customer.objects.get(email=request.user.email)
            user_info['phone'] = customer.phonenumber or ''
        except Customer.DoesNotExist:
            pass
    
    return render(request, 'chat/contact.html', {
        'categories': categories,
        'category_sizes_json': json.dumps(category_sizes),
        'user_info': user_info,
    })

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
                
                # Handle "Remember Me" checkbox
                remember_me = request.POST.get('remember_me')
                if remember_me:
                    # Session expires in 30 days
                    request.session.set_expiry(60 * 60 * 24 * 30)
                else:
                    # Session expires when browser closes
                    request.session.set_expiry(0)
                
                # Redirect to next parameter if provided
                next_url = request.GET.get('next') or request.POST.get('next')
                if next_url:
                    return redirect(next_url)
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
            
            # Create security question
            from chat.models import UserSecurityQuestion
            security_question = form.cleaned_data.get('security_question')
            security_answer = form.cleaned_data.get('security_answer')
            
            if security_question and security_answer:
                UserSecurityQuestion.objects.create(
                    user=user,
                    question=security_question,
                    answer=security_answer.lower().strip()
                )
            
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
            # Redirect to next parameter if provided
            next_url = request.GET.get('next') or request.POST.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('chat:homepage')
        else:
            # Show specific error messages
            for field, errors in form.errors.items():
                for error in errors:
                    if field == '__all__':
                        messages.error(request, error)
                    else:
                        field_obj = form.fields.get(field)
                        field_name = field_obj.label if field_obj and field_obj.label else field.replace('_', ' ').title()
                        messages.error(request, f'{field_name}: {error}')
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
    from chat.models import InventoryProduct, ProductCategory, ProductSize, ProductSizeStock
    from chat.forms import InventoryProductForm
    products = InventoryProduct.objects.prefetch_related('size_stocks__size').all()
    form = InventoryProductForm()
    
    # Get categories with their sizes for the size stock section
    categories = ProductCategory.objects.filter(is_active=True).prefetch_related('sizes')
    
    # Build category-sizes mapping for JavaScript
    import json
    category_sizes = {}
    for cat in categories:
        category_sizes[cat.name] = [
            {'id': size.sizeid, 'name': size.name}
            for size in cat.sizes.filter(is_active=True).order_by('display_order', 'name')
        ]
    
    return render(request, 'chat/admin_products.html', {
        'products': products,
        'form': form,
        'categories': categories,
        'category_sizes_json': json.dumps(category_sizes),
    })


@staff_member_required
def admin_products_add(request):
    from chat.models import InventoryProduct, ProductCategory, ProductSize, ProductSizeStock
    from chat.forms import InventoryProductForm
    import json
    
    if request.method == 'POST':
        form = InventoryProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            
            # Save size stocks
            size_stocks_json = request.POST.get('size_stocks', '{}')
            try:
                size_stocks = json.loads(size_stocks_json)
                for size_id, stock in size_stocks.items():
                    if stock and int(stock) > 0:
                        size = ProductSize.objects.filter(sizeid=int(size_id)).first()
                        if size:
                            ProductSizeStock.objects.create(
                                product=product,
                                size=size,
                                stock=int(stock)
                            )
            except (json.JSONDecodeError, ValueError):
                pass
            
            messages.success(request, 'Product added successfully.')
            return redirect('chat:admin_products')
        else:
            products = InventoryProduct.objects.all()
            categories = ProductCategory.objects.filter(is_active=True).prefetch_related('sizes')
            category_sizes = {}
            for cat in categories:
                category_sizes[cat.name] = [
                    {'id': size.sizeid, 'name': size.name}
                    for size in cat.sizes.filter(is_active=True).order_by('display_order', 'name')
                ]
            return render(request, 'chat/admin_products.html', {
                'products': products,
                'form': form,
                'show_modal': 'add',
                'categories': categories,
                'category_sizes_json': json.dumps(category_sizes),
            })

    return redirect('chat:admin_products')


@staff_member_required
def admin_products_edit(request, product_id):
    from chat.models import InventoryProduct, ProductCategory, ProductSize, ProductSizeStock
    from chat.forms import InventoryProductForm
    import json
    
    product = get_object_or_404(InventoryProduct, pk=product_id)
    if request.method == 'POST':
        form = InventoryProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            
            # Update size stocks
            size_stocks_json = request.POST.get('size_stocks', '{}')
            try:
                size_stocks = json.loads(size_stocks_json)
                # Delete existing size stocks for this product
                ProductSizeStock.objects.filter(product=product).delete()
                # Create new ones
                for size_id, stock in size_stocks.items():
                    if stock and int(stock) > 0:
                        size = ProductSize.objects.filter(sizeid=int(size_id)).first()
                        if size:
                            ProductSizeStock.objects.create(
                                product=product,
                                size=size,
                                stock=int(stock)
                            )
            except (json.JSONDecodeError, ValueError):
                pass
            
            messages.success(request, 'Product updated successfully.')
            return redirect('chat:admin_products')
        else:
            products = InventoryProduct.objects.all()
            categories = ProductCategory.objects.filter(is_active=True).prefetch_related('sizes')
            category_sizes = {}
            for cat in categories:
                category_sizes[cat.name] = [
                    {'id': size.sizeid, 'name': size.name}
                    for size in cat.sizes.filter(is_active=True).order_by('display_order', 'name')
                ]
            return render(request, 'chat/admin_products.html', {
                'products': products,
                'form': form,
                'show_modal': 'edit',
                'edit_product_id': product.productid,
                'categories': categories,
                'category_sizes_json': json.dumps(category_sizes),
            })

    return redirect('chat:admin_products')


@staff_member_required
def admin_products_delete(request, product_id):
    from chat.models import InventoryProduct
    product = get_object_or_404(InventoryProduct, pk=product_id)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted.')
    return redirect('chat:admin_products')



@login_required
def customer_profile(request):
    """Customer profile settings"""
    from chat.models import Customer
    
    # Get or create customer
    customer, created = Customer.objects.get_or_create(
        email=request.user.email,
        defaults={
            'firstname': request.user.first_name,
            'lastname': request.user.last_name
        }
    )
    
    if request.method == 'POST':
        # Update user info
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        
        # Update customer info
        customer.firstname = request.POST.get('first_name', '')
        customer.lastname = request.POST.get('last_name', '')
        customer.email = request.POST.get('email', '')
        customer.phonenumber = request.POST.get('phone', '')
        customer.address = request.POST.get('address', '')
        customer.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('chat:customer_profile')
    
    context = {
        'customer': customer,
    }
    return render(request, 'chat/customer_profile.html', context)


from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import json


@require_http_methods(["POST"])
def customer_chat_send(request):
    """API endpoint for customer chat widget with AI auto-response"""
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'error': 'Not authenticated'}, status=401)
    
    try:
        data = json.loads(request.body)
        message_content = data.get('message', '').strip().lower()
        
        if not message_content:
            return JsonResponse({'success': False, 'error': 'Message cannot be empty'}, status=400)
        
        # Get or create INDIVIDUAL room for this customer
        room_name = f'Support - {request.user.username}'
        customer_room, created = Room.objects.get_or_create(
            name=room_name,
            defaults={'created_by': request.user, 'description': f'Support chat for {request.user.username}'}
        )
        
        # Create customer message
        customer_message = Message.objects.create(
            room=customer_room,
            user=request.user,
            content=data.get('message', '').strip(),
            is_ai_response=False
        )
        
        # Check if an admin is actively chatting - if so, skip AI response
        if customer_room.is_admin_active():
            return JsonResponse({
                'success': True,
                'message_id': customer_message.id,
                'timestamp': customer_message.timestamp.strftime('%I:%M %p'),
                'ai_response': None,  # No AI response when admin is active
                'admin_active': True
            })
        
        # Generate AI response (only when no admin is active)
        ai_response = generate_ai_response(message_content)
        
        # Get or create admin user for AI responses
        from django.contrib.auth.models import User
        admin_user = User.objects.filter(is_staff=True).first()
        if not admin_user:
            # Create a system admin user if none exists
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@velmore.com',
                is_staff=True,
                is_superuser=True
            )
            admin_user.set_password('admin123')
            admin_user.save()
        
        # Create AI response message as admin
        ai_message = Message.objects.create(
            room=customer_room,
            user=admin_user,  # AI responds as admin
            content=ai_response,
            is_ai_response=True
        )
        
        return JsonResponse({
            'success': True,
            'message_id': customer_message.id,
            'timestamp': customer_message.timestamp.strftime('%I:%M %p'),
            'ai_response': {
                'content': ai_response,
                'timestamp': ai_message.timestamp.strftime('%I:%M %p')
            },
            'admin_active': False
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


def generate_ai_response(message):
    """Generate AI response based on customer message"""
    from chat.models import ChatbotSettings
    
    # Get settings
    settings = ChatbotSettings.get_settings()
    message = message.lower()
    
    # Greetings
    if any(word in message for word in ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening']):
        return settings.greeting_message
    
    # Products/Services list
    elif any(word in message for word in ['products', 'services', 'what do you sell', 'what do you offer', 'available', 'catalog', 'menu']):
        return "Here's what we offer at Velmore Arts:\n\nAPPAREL PRINTING:\n• Sublimation (T-shirts, Polo, Jerseys)\n• DTF Printing (A4 & A3 sizes)\n\nLARGE FORMAT:\n• Tarpaulin / Banners\n• Signages\n\nSTICKERS & VINYL:\n• Die-cut Stickers\n• Vinyl Decals\n• Labels\n• Car Decals\n\nPROMOTIONAL ITEMS:\n• Mugs & Tumblers\n• Lanyards\n• Keychains\n• Fans\n\nID & DOCUMENTS:\n• ID Card Printing\n• Lamination\n\nSERVICES:\n• Custom Design\n• Layout & Mock-up\n\nAsk me about any product for more details and pricing."
    
    # Quotation inquiries
    elif any(word in message for word in ['quote', 'quotation', 'estimate', 'inquiry', 'inquire']):
        return settings.quotation_message.replace('{contact_phone}', settings.contact_phone)
    
    # Order status inquiries
    elif any(word in message for word in ['status', 'track', 'tracking', 'where is my order', 'order status', 'pending', 'progress']):
        return settings.order_status_message.replace('{contact_phone}', settings.contact_phone)
    
    # Payment inquiries
    elif any(word in message for word in ['payment', 'pay', 'cash', 'gcash', 'bank', 'down payment', 'terms']):
        return settings.payment_terms_message.replace('{contact_phone}', settings.contact_phone)
    
    # Pricing inquiries
    elif any(word in message for word in ['price', 'cost', 'how much', 'rate', 'pricing']):
        dtf_a4 = getattr(settings, 'dtf_a4_price', 50.00)
        dtf_a3 = getattr(settings, 'dtf_a3_price', 80.00)
        sticker = getattr(settings, 'sticker_price', 50.00)
        tumbler = getattr(settings, 'tumbler_price', 350.00)
        keychain = getattr(settings, 'keychain_price', 30.00)
        id_print = getattr(settings, 'id_printing_price', 50.00)
        lamination = getattr(settings, 'lamination_price', 20.00)
        return f"Our prices vary depending on the product and quantity. Here are some starting prices:\n\nApparel & DTF:\n• Sublimation: P{settings.sublimation_price}\n• DTF A4: P{dtf_a4} | DTF A3: P{dtf_a3}\n\nTarpaulin & Banners:\n• Tarpaulin: P{settings.tarpaulin_price}/sq.ft\n\nStickers & Vinyl:\n• Stickers: Starting at P{sticker}\n\nPromotional Items:\n• Mugs: P{settings.mug_price} | Tumblers: P{tumbler}\n• Lanyards: P{settings.lanyard_price} | Keychains: P{keychain}\n\nID & Services:\n• ID Printing: P{id_print} | Lamination: P{lamination}\n\nPricing factors: material, size, design complexity, quantity, finishing work.\n\nFor exact quotes, call us at {settings.contact_phone}."
    
    # DTF printing inquiries
    elif any(word in message for word in ['dtf', 'film', 'transfer']):
        dtf_a4 = getattr(settings, 'dtf_a4_price', 50.00)
        dtf_a3 = getattr(settings, 'dtf_a3_price', 80.00)
        return f"We offer DTF (Direct to Film) printing.\n\nDTF Features:\n• Works on cotton, polyester, and blends\n• Vibrant, full-color prints\n• Durable and wash-resistant\n• Available in A4 and A3 sizes\n\nPrices:\n• A4 size: P{dtf_a4}\n• A3 size: P{dtf_a3}\n\nPerfect for custom apparel."
    
    # Product inquiries
    elif any(word in message for word in ['sublimation', 'shirt', 't-shirt', 'tshirt']):
        return f"We offer high-quality sublimation printing on various apparel.\n\nOur sublimation services include:\n• T-shirts (all sizes)\n• Polo shirts\n• Jerseys\n• Custom designs\n\nPrices start at P{settings.sublimation_price}. Would you like to place an order?"
    
    elif any(word in message for word in ['tarpaulin', 'tarp', 'banner']):
        return f"We provide professional tarpaulin printing services.\n\nFeatures:\n• Various sizes available\n• Weather-resistant material\n• Full-color printing\n• Fast turnaround\n\nPrices start at P{settings.tarpaulin_price}/sq.ft. Need a custom size?"
    
    elif any(word in message for word in ['lanyard', 'lace']):
        return f"We create custom lanyards perfect for events and organizations.\n\nOptions:\n• Custom colors\n• Logo printing\n• Various attachments\n• Bulk discounts available\n\nStarting at P{settings.lanyard_price} each. Minimum order: {settings.minimum_order_qty} pieces."
    
    elif any(word in message for word in ['id', 'id card', 'identification', 'employee id']):
        id_print = getattr(settings, 'id_printing_price', 50.00)
        lamination = getattr(settings, 'lamination_price', 20.00)
        return f"We offer ID card printing services.\n\nServices:\n• ID card printing: P{id_print}\n• Lamination: P{lamination}/piece\n• Custom designs available\n• Bulk orders welcome\n\nPerfect for companies, schools, and organizations."
    
    elif any(word in message for word in ['keychain', 'key chain', 'keyring']):
        keychain = getattr(settings, 'keychain_price', 30.00)
        return f"We create custom keychains.\n\nOptions:\n• Acrylic keychains\n• Custom shapes\n• Full-color printing\n• Bulk discounts available\n\nStarting at P{keychain} each. Great for giveaways and souvenirs."
    
    elif any(word in message for word in ['mug', 'cup', 'tumbler']):
        tumbler = getattr(settings, 'tumbler_price', 350.00)
        return f"We print on mugs and tumblers.\n\nAvailable products:\n• Ceramic mugs - P{settings.mug_price}\n• Travel mugs\n• Tumblers - P{tumbler}\n• Custom designs\n\nPerfect for gifts or promotional items."
    
    elif any(word in message for word in ['sticker', 'vinyl', 'decal']):
        sticker = getattr(settings, 'sticker_price', 50.00)
        vinyl = getattr(settings, 'vinyl_price', 100.00)
        lamination = getattr(settings, 'lamination_price', 20.00)
        return f"We create custom stickers and vinyl decals.\n\nOptions:\n• Stickers: Starting at P{sticker}\n• Vinyl/Decals: Starting at P{vinyl}\n• Die-cut stickers\n• Labels\n• Car decals\n• Lamination: P{lamination}/piece\n\nContact us at {settings.contact_phone} for custom sizes."
    
    # Order/Delivery inquiries
    elif any(word in message for word in ['order', 'buy', 'purchase', 'get']):
        return f"To place an order:\n\n1. Visit our Contact page or message us on Facebook\n2. Provide: product type, quantity, sizes, design, deadline\n3. We'll send you a quotation within 24 hours\n4. Confirm and pay 50% down payment (for bulk orders)\n5. We'll start production.\n\nOr call us directly at {settings.contact_phone}."
    
    elif any(word in message for word in ['delivery', 'shipping', 'deliver', 'ship']):
        return f"We offer delivery services.\n\n• Metro Manila: {settings.metro_delivery_days}\n• Provincial: {settings.provincial_delivery_days}\n• Pickup available at our shop\n\nDelivery fees vary by location. Contact us for exact rates."
    
    elif any(word in message for word in ['how long', 'turnaround', 'when', 'ready', 'time']):
        return f"Our typical turnaround times:\n\n• Standard orders: {settings.standard_turnaround}\n• Rush orders: {settings.rush_turnaround}\n\nTimeline may vary depending on order complexity and quantity. Contact us for specific timeframes."
    
    # Location/Contact
    elif any(word in message for word in ['location', 'address', 'where', 'find you']):
        fb_link = f"\nFacebook: {settings.facebook_link}" if settings.facebook_link else ""
        return f"Visit us at:\n{settings.business_address}\n\nContact:\nPhone: {settings.contact_phone}\nEmail: {settings.contact_email or 'info@velmorearts.com'}{fb_link}\n\nHours:\n{settings.business_hours}"
    
    elif any(word in message for word in ['contact', 'call', 'phone', 'email', 'facebook', 'messenger']):
        fb_link = f"\nFacebook: {settings.facebook_link}" if settings.facebook_link else "\nFacebook: @VelmoreArts"
        return f"You can reach us through:\n\nPhone: {settings.contact_phone}\nEmail: {settings.contact_email or 'info@velmorearts.com'}{fb_link}\n\nWe respond to inquiries via:\n• Facebook Messenger\n• Walk-in\n• Calls/SMS\n• Email (for companies/bulk orders)\n\nOr visit our Contact page to send us a message."
    
    # Design/Custom
    elif any(word in message for word in ['design', 'custom', 'logo', 'artwork', 'layout']):
        return "We can help with your designs.\n\n• Bring your own design\n• We can create one for you\n• Logo design services available\n• Free layout/mock-up for qualifying orders\n• Free design consultation\n\nJust send us your ideas and we'll make it happen."
    
    # Bulk orders
    elif any(word in message for word in ['bulk', 'wholesale', 'many', 'quantity', 'discount']):
        return f"We offer special rates for bulk orders.\n\n• Minimum {settings.minimum_order_qty} pieces for bulk pricing\n• Volume discounts available\n• Perfect for events, companies, schools\n• Free delivery for large orders\n\nContact us for a custom quote."
    
    # Thank you
    elif any(word in message for word in ['thank', 'thanks', 'appreciate']):
        return "You're welcome. Is there anything else I can help you with? Feel free to ask about our products, pricing, quotations, or order status."
    
    # Goodbye
    elif any(word in message for word in ['bye', 'goodbye', 'see you', 'later']):
        return "Thank you for chatting with us. Have a great day! Feel free to reach out anytime. We're here to help."
    
    # Default response
    else:
        return settings.default_message.replace('{contact_phone}', settings.contact_phone)



def product_detail(request, product_id):
    """Product detail page"""
    from chat.models import InventoryProduct
    
    product = get_object_or_404(
        InventoryProduct.objects.prefetch_related('size_stocks__size'),
        productid=product_id
    )
    
    # Get related products (same category) with size stocks
    related_products = InventoryProduct.objects.prefetch_related('size_stocks__size').filter(
        prod_type=product.prod_type,
        availability=True
    ).exclude(productid=product_id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'chat/product_detail.html', context)


@login_required
@require_http_methods(["GET"])
def customer_chat_history(request):
    """Get customer's chat history - only their own conversation"""
    try:
        # Get THIS customer's individual room
        room_name = f'Support - {request.user.username}'
        customer_room = Room.objects.filter(name=room_name).first()
        
        if not customer_room:
            return JsonResponse({'success': True, 'messages': []})
        
        # Get ALL messages in this customer's room (only their conversation)
        messages = Message.objects.filter(
            room=customer_room
        ).order_by('timestamp')[:50]  # Last 50 messages
        
        messages_data = [{
            'content': msg.content,
            'timestamp': msg.timestamp.strftime('%I:%M %p'),
            'is_admin': msg.user.is_staff or msg.is_ai_response,
            'is_ai': msg.is_ai_response,
            'attachment_url': msg.attachment_url,
            'attachment_type': msg.attachment_type,
            'is_image': msg.is_image
        } for msg in messages]
        
        return JsonResponse({
            'success': True,
            'messages': messages_data
        })
        
    except Exception as e:
        print(f"Error in customer_chat_history: {e}")  # Debug
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@login_required
def user_notifications(request):
    """User notifications page - shows order updates, admin replies, and alerts"""
    from chat.models import PreOrder, Customer, Booking, SystemLog
    
    notifications = []
    
    # Get user's pre-orders with status updates
    preorders = PreOrder.objects.filter(user=request.user).order_by('-created_at')
    for order in preorders:
        # Order creation notification
        notifications.append({
            'type': 'order',
            'icon': '📦',
            'title': f'Pre-order #{order.orderid} placed',
            'message': f'Your pre-order for {order.product.prod_name} has been submitted.',
            'timestamp': order.created_at,
            'status': order.status,
            'link': f'/receipt/{order.orderid}/'
        })
        
        # Status update notifications
        if order.status == 'confirmed':
            notifications.append({
                'type': 'status',
                'icon': '✅',
                'title': f'Pre-order #{order.orderid} confirmed',
                'message': f'Your order for {order.product.prod_name} has been confirmed by admin.',
                'timestamp': order.created_at,
                'status': 'confirmed',
                'link': f'/receipt/{order.orderid}/'
            })
        elif order.status == 'processing':
            notifications.append({
                'type': 'status',
                'icon': '⚙️',
                'title': f'Pre-order #{order.orderid} is being processed',
                'message': f'Your order for {order.product.prod_name} is now being processed.',
                'timestamp': order.created_at,
                'status': 'processing',
                'link': f'/receipt/{order.orderid}/'
            })
        elif order.status == 'completed':
            notifications.append({
                'type': 'completion',
                'icon': '🎉',
                'title': f'Pre-order #{order.orderid} completed!',
                'message': f'Your order for {order.product.prod_name} has been completed.',
                'timestamp': order.created_at,
                'status': 'completed',
                'link': f'/receipt/{order.orderid}/'
            })
        elif order.status == 'cancelled':
            notifications.append({
                'type': 'cancelled',
                'icon': '❌',
                'title': f'Pre-order #{order.orderid} cancelled',
                'message': f'Your order for {order.product.prod_name} has been cancelled.',
                'timestamp': order.created_at,
                'status': 'cancelled',
                'link': f'/receipt/{order.orderid}/'
            })
        
        # Admin notes notification
        if order.admin_notes:
            notifications.append({
                'type': 'admin_reply',
                'icon': '💬',
                'title': f'Admin message for order #{order.orderid}',
                'message': order.admin_notes,
                'timestamp': order.created_at,
                'status': 'info',
                'link': f'/receipt/{order.orderid}/'
            })
    
    # Get customer bookings
    customer = Customer.objects.filter(email=request.user.email).first()
    if customer:
        bookings = Booking.objects.filter(customerid=customer).order_by('-bookingdate')
        for booking in bookings:
            notifications.append({
                'type': 'booking',
                'icon': '📋',
                'title': f'Booking #{booking.bookingid}',
                'message': f'Booking status: {booking.status}',
                'timestamp': booking.bookingdate,
                'status': booking.status.lower(),
                'link': f'/receipt/booking/{booking.bookingid}/'
            })
    
    # Get chat messages from admin (replies)
    room_name = f'Support - {request.user.username}'
    try:
        room = Room.objects.filter(name=room_name).first()
        if room:
            admin_messages = Message.objects.filter(
                room=room,
                is_ai_response=False
            ).exclude(user=request.user).order_by('-timestamp')[:10]
            
            for msg in admin_messages:
                if msg.user.is_staff:
                    notifications.append({
                        'type': 'admin_reply',
                        'icon': '💬',
                        'title': 'Admin Reply',
                        'message': msg.content[:100] + ('...' if len(msg.content) > 100 else ''),
                        'timestamp': msg.timestamp,
                        'status': 'info',
                        'link': None
                    })
    except Exception:
        pass
    
    # Sort all notifications by timestamp (most recent first)
    notifications.sort(key=lambda x: x['timestamp'], reverse=True)
    
    # Limit to 50 most recent
    notifications = notifications[:50]
    
    context = {
        'notifications': notifications,
    }
    return render(request, 'chat/notifications.html', context)


@require_http_methods(["POST"])
def customer_chat_send_with_file(request):
    """API endpoint for customer chat with file attachment support"""
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'error': 'Not authenticated'}, status=401)
    
    try:
        content = request.POST.get('message', '').strip()
        attachment = request.FILES.get('attachment')
        
        if not content and not attachment:
            return JsonResponse({'success': False, 'error': 'Message or attachment required'}, status=400)
        
        # Get or create room for this customer
        room_name = f'Support - {request.user.username}'
        customer_room, created = Room.objects.get_or_create(
            name=room_name,
            defaults={'created_by': request.user, 'description': f'Support chat for {request.user.username}'}
        )
        
        # Determine attachment type
        attachment_type = None
        if attachment:
            content_type = attachment.content_type
            if content_type.startswith('image/'):
                attachment_type = 'image'
            else:
                attachment_type = 'file'
        
        # Create customer message
        customer_message = Message.objects.create(
            room=customer_room,
            user=request.user,
            content=content,
            attachment=attachment,
            attachment_type=attachment_type,
            is_ai_response=False
        )
        
        response_data = {
            'success': True,
            'message_id': customer_message.id,
            'timestamp': customer_message.timestamp.strftime('%I:%M %p'),
            'attachment_url': customer_message.attachment_url,
            'attachment_type': customer_message.attachment_type,
            'is_image': customer_message.is_image,
        }
        
        # Check if admin is active - skip AI response if so
        if customer_room.is_admin_active():
            response_data['ai_response'] = None
            response_data['admin_active'] = True
        else:
            # Generate AI response only for text messages (not attachments)
            if content and not attachment:
                ai_response = generate_ai_response(content.lower())
                
                admin_user = User.objects.filter(is_staff=True).first()
                if admin_user:
                    ai_message = Message.objects.create(
                        room=customer_room,
                        user=admin_user,
                        content=ai_response,
                        is_ai_response=True
                    )
                    response_data['ai_response'] = {
                        'content': ai_response,
                        'timestamp': ai_message.timestamp.strftime('%I:%M %p')
                    }
            else:
                response_data['ai_response'] = None
            response_data['admin_active'] = False
        
        return JsonResponse(response_data)
        
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@login_required
def submit_feedback(request):
    """Handle feedback/testimonial submission from homepage modal - requires login"""
    if request.method == 'POST':
        # Use logged-in user's name
        user = request.user
        customer_name = f"{user.first_name} {user.last_name}".strip() or user.username
        rating = request.POST.get('rating', '5')
        feedback = request.POST.get('feedback', '').strip()

        if not feedback:
            messages.error(request, 'Please write your feedback.')
            return redirect('chat:homepage')

        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                rating = 5
        except ValueError:
            rating = 5

        try:
            from chat.models import Testimonial
            Testimonial.objects.create(
                customer_name=customer_name,
                rating=rating,
                feedback=feedback,
                is_active=True
            )
            messages.success(request, 'Thank you for your feedback!')
        except Exception:
            messages.error(request, 'Unable to submit feedback. Please try again later.')

        return redirect('chat:homepage')

    return redirect('chat:homepage')
