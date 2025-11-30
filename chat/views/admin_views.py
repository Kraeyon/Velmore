import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Count, Sum
from django.utils import timezone
from datetime import timedelta
from chat.models import (
    InventoryProduct, Booking, SystemLog, Customer, 
    Message, Room, PreOrder
)
from chat.forms import InventoryProductForm


@staff_member_required
def admin_dashboard(request):
    """Admin dashboard with statistics"""
    today = timezone.now().date()
    
    # Get all bookings and preorders counts (no double counting)
    # Only count bookings that are NOT linked to a preorder
    standalone_bookings = Booking.objects.exclude(
        bookingid__in=PreOrder.objects.filter(booking__isnull=False).values_list('booking_id', flat=True)
    )
    
    # Total Orders = standalone bookings + all pre-orders
    total_bookings = standalone_bookings.count()
    total_preorders = PreOrder.objects.count()
    total_orders_all = total_bookings + total_preorders
    
    # Pending Orders
    pending_bookings = standalone_bookings.filter(status='Pending').count()
    pending_preorders = PreOrder.objects.filter(status='pending').count()
    pending_orders = pending_bookings + pending_preorders
    
    # Completed Orders
    completed_bookings = standalone_bookings.filter(status='Completed').count()
    completed_preorders = PreOrder.objects.filter(status='completed').count()
    completed_orders = completed_bookings + completed_preorders
    
    # Calculate total sales (ONLY completed orders - no double counting)
    # Standalone completed bookings
    booking_sales = standalone_bookings.filter(status='Completed').aggregate(
        total=Sum('price')
    )['total'] or 0
    # Completed preorders
    preorder_sales = PreOrder.objects.filter(status='completed').aggregate(
        total=Sum('total_price')
    )['total'] or 0
    total_sales = float(booking_sales) + float(preorder_sales)
    
    # Today's orders
    total_orders_today = standalone_bookings.filter(bookingdate__date=today).count()
    total_orders_today += PreOrder.objects.filter(created_at__date=today).count()
    
    # Format sales in thousands
    if total_sales >= 1000:
        total_sales_display = f"₱{total_sales/1000:.1f}k"
    else:
        total_sales_display = f"₱{total_sales:.0f}"
    
    # Recent orders - combine bookings and preorders
    recent_bookings = list(standalone_bookings.select_related('customerid').order_by('-bookingdate')[:5])
    recent_preorders = list(PreOrder.objects.select_related('product', 'user').order_by('-created_at')[:5])
    
    # Recent activity logs
    recent_logs = SystemLog.objects.order_by('-timestamp')[:5]
    
    # Additional statistics
    total_customers = Customer.objects.count()
    low_stock_items = InventoryProduct.objects.filter(stockquantity__lt=20, stockquantity__gt=0).count()
    out_of_stock_items = InventoryProduct.objects.filter(stockquantity=0).count()
    
    # Monthly sales data for chart (last 5 months) - ONLY completed, no double counting
    monthly_sales = []
    month_labels = []
    
    # Get IDs of bookings linked to preorders (to exclude from standalone count)
    linked_booking_ids = PreOrder.objects.filter(booking__isnull=False).values_list('booking_id', flat=True)
    
    for i in range(4, -1, -1):
        month_date = today - timedelta(days=30*i)
        month_start = month_date.replace(day=1)
        if i == 0:
            month_end = today
        else:
            next_month = month_start + timedelta(days=32)
            month_end = next_month.replace(day=1) - timedelta(days=1)
        
        # Standalone completed bookings only (exclude those linked to preorders)
        booking_month_sales = Booking.objects.filter(
            bookingdate__date__gte=month_start,
            bookingdate__date__lte=month_end,
            status='Completed'
        ).exclude(bookingid__in=linked_booking_ids).aggregate(total=Sum('price'))['total'] or 0
        
        # Completed preorders
        preorder_month_sales = PreOrder.objects.filter(
            created_at__date__gte=month_start,
            created_at__date__lte=month_end,
            status='completed'
        ).aggregate(total=Sum('total_price'))['total'] or 0
        
        monthly_sales.append(float(booking_month_sales) + float(preorder_month_sales))
        month_labels.append(month_start.strftime('%b'))
    
    context = {
        'total_orders_today': total_orders_today,
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
        'total_sales': total_sales_display,
        'recent_bookings': recent_bookings,
        'recent_preorders': recent_preorders,
        'recent_logs': recent_logs,
        'total_customers': total_customers,
        'low_stock_items': low_stock_items,
        'out_of_stock_items': out_of_stock_items,
        'monthly_sales': json.dumps(monthly_sales),
        'month_labels': json.dumps(month_labels),
        'pending_preorders': pending_preorders,
    }
    return render(request, 'chat/admin_dashboard.html', context)


@staff_member_required
def admin_inventory(request):
    """Admin inventory management"""
    from django.db.models import Sum as DjSum
    
    # Get all products
    products = InventoryProduct.objects.all()
    
    # Apply filters
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    status_filter = request.GET.get('status', '')
    supplier_filter = request.GET.get('supplier', '')
    
    if search_query:
        products = products.filter(
            Q(prod_name__icontains=search_query) |
            Q(prod_description__icontains=search_query)
        )
    
    if category_filter:
        products = products.filter(prod_type=category_filter)
    
    if status_filter:
        if status_filter == 'In Stock':
            products = products.filter(stockquantity__gte=20)
        elif status_filter == 'Low Stock':
            products = products.filter(stockquantity__gt=0, stockquantity__lt=20)
        elif status_filter == 'Out of Stock':
            products = products.filter(stockquantity=0)
    
    # Get pending pre-order quantities per product
    pending_preorders = PreOrder.objects.filter(
        status__in=['pending', 'confirmed', 'processing']
    ).values('product_id').annotate(
        reserved_qty=DjSum('quantity')
    )
    reserved_stock = {item['product_id']: item['reserved_qty'] for item in pending_preorders}
    
    # Add reserved quantity to each product
    products_list = list(products)
    for product in products_list:
        product.reserved_qty = reserved_stock.get(product.productid, 0)
        product.available_qty = max(0, product.stockquantity - product.reserved_qty)
    
    # Calculate statistics
    total_products = InventoryProduct.objects.count()
    low_stock = InventoryProduct.objects.filter(stockquantity__gt=0, stockquantity__lt=20).count()
    out_of_stock = InventoryProduct.objects.filter(stockquantity=0).count()
    
    # Total reserved from pending pre-orders
    total_reserved = PreOrder.objects.filter(
        status__in=['pending', 'confirmed', 'processing']
    ).aggregate(total=DjSum('quantity'))['total'] or 0
    
    # Get unique categories for filters
    categories = InventoryProduct.objects.values_list('prod_type', flat=True).distinct()
    
    context = {
        'products': products_list,
        'total_products': total_products,
        'low_stock': low_stock,
        'out_of_stock': out_of_stock,
        'total_reserved': total_reserved,
        'categories': [c for c in categories if c],
        'form': InventoryProductForm(),
    }
    return render(request, 'chat/admin_inventory.html', context)


@staff_member_required
def admin_inventory_add(request):
    """Add new inventory product"""
    if request.method == 'POST':
        print(f"FILES received: {request.FILES}")  # Debug
        form = InventoryProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            print(f"Product saved with image: {product.image}")  # Debug
            
            # Log the action
            SystemLog.objects.create(
                actiontype='Created',
                usertype='admin',
                description=f'New product added: {product.prod_name}',
                userid=request.user.id
            )
            
            messages.success(request, 'Product added successfully!')
            return redirect('chat:admin_inventory')
        else:
            messages.error(request, 'Please correct the errors below.')
    
    return redirect('chat:admin_inventory')


@staff_member_required
def admin_inventory_edit(request, product_id):
    """Edit inventory product"""
    product = get_object_or_404(InventoryProduct, productid=product_id)
    
    if request.method == 'POST':
        form = InventoryProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            
            # Log the action
            SystemLog.objects.create(
                actiontype='Updated',
                usertype='admin',
                description=f'Product updated: {product.prod_name}',
                userid=request.user.id
            )
            
            messages.success(request, 'Product updated successfully!')
            return redirect('chat:admin_inventory')
        else:
            messages.error(request, 'Please correct the errors below.')
    
    return redirect('chat:admin_inventory')


@staff_member_required
def admin_inventory_delete(request, product_id):
    """Delete inventory product"""
    product = get_object_or_404(InventoryProduct, productid=product_id)
    
    if request.method == 'POST':
        product_name = product.prod_name
        product.delete()
        
        # Log the action
        SystemLog.objects.create(
            actiontype='Deleted',
            usertype='admin',
            description=f'Product deleted: {product_name}',
            userid=request.user.id
        )
        
        messages.success(request, 'Product deleted successfully!')
    
    return redirect('chat:admin_inventory')


@staff_member_required
def admin_history(request):
    """Admin history/logs page with pagination"""
    from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
    
    logs = SystemLog.objects.all().order_by('-timestamp')
    
    # Apply filters
    date_filter = request.GET.get('date', '')
    type_filter = request.GET.get('type', '')
    user_filter = request.GET.get('user', '')
    
    if date_filter:
        logs = logs.filter(timestamp__date=date_filter)
    
    if type_filter:
        logs = logs.filter(actiontype__icontains=type_filter)
    
    if user_filter:
        logs = logs.filter(userid__icontains=user_filter)
    
    # Pagination - 10 items per page
    paginator = Paginator(logs, 10)
    page = request.GET.get('page', 1)
    
    try:
        logs_page = paginator.page(page)
    except PageNotAnInteger:
        logs_page = paginator.page(1)
    except EmptyPage:
        logs_page = paginator.page(paginator.num_pages)
    
    context = {
        'logs': logs_page,
        'paginator': paginator,
        'page_obj': logs_page,
    }
    return render(request, 'chat/admin_history.html', context)


@staff_member_required
def admin_orders(request):
    """Admin orders management - includes both bookings and pre-orders"""
    orders = Booking.objects.select_related('customerid', 'adminid').all()
    preorders = PreOrder.objects.select_related('product', 'user', 'booking').all()
    
    # Apply filters
    status_filter = request.GET.get('status', '')
    search_query = request.GET.get('search', '')
    order_type = request.GET.get('type', '')
    
    if status_filter:
        orders = orders.filter(status=status_filter)
        # Map booking status to preorder status
        preorder_status_map = {'Pending': 'pending', 'Completed': 'completed', 'Cancelled': 'cancelled'}
        if status_filter in preorder_status_map:
            preorders = preorders.filter(status=preorder_status_map[status_filter])
    
    if search_query:
        orders = orders.filter(
            Q(bookingid__icontains=search_query) |
            Q(customerid__firstname__icontains=search_query) |
            Q(customerid__lastname__icontains=search_query)
        )
        preorders = preorders.filter(
            Q(orderid__icontains=search_query) |
            Q(full_name__icontains=search_query) |
            Q(product__prod_name__icontains=search_query)
        )
    
    # Filter by type
    if order_type == 'booking':
        preorders = PreOrder.objects.none()
    elif order_type == 'preorder':
        orders = Booking.objects.none()
    
    # Get products for add order modal
    products = InventoryProduct.objects.filter(stockquantity__gt=0, availability=True)
    
    context = {
        'orders': orders,
        'preorders': preorders,
        'products': products,
    }
    return render(request, 'chat/admin_orders.html', context)


@staff_member_required
def admin_chat(request):
    """Admin chat interface - shows all customer support rooms"""
    from django.db.models import Max
    
    # Get all support rooms (one per customer)
    support_rooms = Room.objects.filter(
        name__startswith='Support - '
    ).annotate(
        last_message_time=Max('messages__timestamp')
    ).order_by('-last_message_time')
    
    # Get conversation data for each room
    conversations = []
    for room in support_rooms:
        # Get the customer (room creator)
        customer = room.created_by
        
        # Get last message in this room
        last_msg = Message.objects.filter(
            room=room
        ).order_by('-timestamp').first()
        
        # Count UNREAD messages (customer messages that aren't AI responses and not read)
        unread_count = Message.objects.filter(
            room=room,
            user=customer,
            is_ai_response=False,
            read_by_admin=False
        ).count()
        
        conversations.append({
            'user': customer,
            'last_message': last_msg,
            'unread_count': unread_count,
            'is_online': True,
            'room': room
        })
    
    context = {
        'conversations': conversations,
    }
    return render(request, 'chat/admin_chat.html', context)



from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import json


@staff_member_required
@require_http_methods(["GET"])
def get_conversation(request, user_id):
    """Get conversation messages with a specific user"""
    try:
        user = get_object_or_404(User, id=user_id)
        
        # Get this customer's individual room
        room_name = f'Support - {user.username}'
        customer_room = Room.objects.filter(name=room_name).first()
        
        if not customer_room:
            return JsonResponse({'success': True, 'messages': [], 'user': {
                'id': user.id,
                'username': user.username,
                'full_name': f"{user.first_name} {user.last_name}" if user.first_name else user.username,
                'email': user.email,
                'initials': f"{user.first_name[0] if user.first_name else user.username[0]}{user.last_name[0] if user.last_name else ''}".upper()
            }})
        
        # Mark all customer messages in this room as read by admin
        Message.objects.filter(
            room=customer_room,
            user=user,
            is_ai_response=False,
            read_by_admin=False
        ).update(read_by_admin=True)
        
        # Get ALL messages in this customer's room
        messages_list = Message.objects.filter(
            room=customer_room
        ).select_related('user').order_by('timestamp')
        
        messages_data = [{
            'id': msg.id,
            'content': msg.content,
            'timestamp': msg.timestamp.strftime('%I:%M %p'),
            'date': msg.timestamp.strftime('%B %d, %Y'),
            'user': msg.user.username,
            'is_admin': msg.user.is_staff or msg.is_ai_response,
            'is_ai': msg.is_ai_response,
            'user_initials': f"{msg.user.first_name[0] if msg.user.first_name else msg.user.username[0]}{msg.user.last_name[0] if msg.user.last_name else ''}".upper(),
            'attachment_url': msg.attachment_url,
            'attachment_type': msg.attachment_type,
            'is_image': msg.is_image
        } for msg in messages_list]
        
        return JsonResponse({
            'success': True,
            'messages': messages_data,
            'user': {
                'id': user.id,
                'username': user.username,
                'full_name': f"{user.first_name} {user.last_name}" if user.first_name else user.username,
                'email': user.email,
                'initials': f"{user.first_name[0] if user.first_name else user.username[0]}{user.last_name[0] if user.last_name else ''}".upper()
            }
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["POST"])
def send_message(request):
    """Send a message in the chat"""
    try:
        data = json.loads(request.body)
        content = data.get('content', '').strip()
        recipient_id = data.get('recipient_id')
        
        if not content:
            return JsonResponse({'success': False, 'error': 'Message cannot be empty'}, status=400)
        
        if not recipient_id:
            return JsonResponse({'success': False, 'error': 'Recipient not specified'}, status=400)
        
        # Get the recipient user
        recipient = get_object_or_404(User, id=recipient_id)
        
        # Get the customer's specific support room
        room_name = f'Support - {recipient.username}'
        customer_room = Room.objects.filter(name=room_name).first()
        
        if not customer_room:
            # Create the room if it doesn't exist
            customer_room = Room.objects.create(
                name=room_name,
                created_by=recipient,
                description=f'Support chat for {recipient.username}'
            )
        
        # Create message in the customer's room
        message = Message.objects.create(
            room=customer_room,
            user=request.user,
            content=content,
            is_ai_response=False
        )
        
        # Set admin as active in this chat (disables AI responses for 30 minutes)
        customer_room.set_admin_active(request.user, duration_minutes=30)
        
        # Log the action
        SystemLog.objects.create(
            actiontype='Message Sent',
            usertype='admin',
            description=f'Admin sent message to user {recipient.username}',
            userid=request.user.id
        )
        
        return JsonResponse({
            'success': True,
            'message': {
                'id': message.id,
                'content': message.content,
                'timestamp': message.timestamp.strftime('%I:%M %p'),
                'user': message.user.username,
                'is_admin': True,
                'user_initials': f"{request.user.first_name[0] if request.user.first_name else request.user.username[0]}{request.user.last_name[0] if request.user.last_name else ''}".upper()
            }
        })
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["GET"])
def get_conversations_list(request):
    """Get list of all conversations"""
    try:
        from django.db.models import Max
        
        admin_room = Room.objects.get(name='Admin Support')
        
        # Get all users who have messages in the admin room
        users_with_messages = User.objects.filter(
            messages__room=admin_room
        ).exclude(
            id=request.user.id
        ).annotate(
            last_message_time=Max('messages__timestamp')
        ).distinct().order_by('-last_message_time')
        
        conversations = []
        for user in users_with_messages:
            last_msg = Message.objects.filter(
                room=admin_room,
                user=user
            ).order_by('-timestamp').first()
            
            # Count unread messages (messages from user that admin hasn't seen)
            unread_count = Message.objects.filter(
                room=admin_room,
                user=user,
                is_ai_response=False
            ).exclude(user=request.user).count()
            
            conversations.append({
                'user_id': user.id,
                'username': user.username,
                'full_name': f"{user.first_name} {user.last_name}" if user.first_name else user.username,
                'initials': f"{user.first_name[0] if user.first_name else user.username[0]}{user.last_name[0] if user.last_name else ''}".upper(),
                'last_message': last_msg.content if last_msg else '',
                'last_message_time': last_msg.timestamp.strftime('%I:%M %p') if last_msg else '',
                'unread_count': unread_count,
                'is_online': True
            })
        
        return JsonResponse({
            'success': True,
            'conversations': conversations
        })
    except Room.DoesNotExist:
        return JsonResponse({'success': True, 'conversations': []})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["GET"])
def get_chat_notifications(request):
    """Get chat notifications for the admin header bell icon"""
    try:
        from django.db.models import Max, Count, Q
        from django.utils import timezone
        
        # Get all support rooms (one per customer)
        support_rooms = Room.objects.filter(
            name__startswith='Support - '
        ).annotate(
            last_message_time=Max('messages__timestamp')
        ).order_by('-last_message_time')[:10]  # Limit to 10 most recent
        
        conversations = []
        total_unread = 0
        
        for room in support_rooms:
            # Get the customer (room creator)
            customer = room.created_by
            
            # Get last message in this room
            last_msg = Message.objects.filter(
                room=room
            ).order_by('-timestamp').first()
            
            # Count UNREAD customer messages (not AI responses and not read by admin)
            unread_count = Message.objects.filter(
                room=room,
                user=customer,
                is_ai_response=False,
                read_by_admin=False
            ).count()
            
            has_unread = unread_count > 0
            if has_unread:
                total_unread += unread_count
            
            conversations.append({
                'user_id': customer.id,
                'username': customer.username,
                'full_name': f"{customer.first_name} {customer.last_name}".strip() if customer.first_name else customer.username,
                'initials': f"{customer.first_name[0] if customer.first_name else customer.username[0]}{customer.last_name[0] if customer.last_name else ''}".upper(),
                'last_message': last_msg.content[:50] + '...' if last_msg and len(last_msg.content) > 50 else (last_msg.content if last_msg else ''),
                'last_message_time': last_msg.timestamp.strftime('%I:%M %p') if last_msg else '',
                'has_unread': has_unread,
                'unread_count': unread_count,
                'room_id': room.id
            })
        
        return JsonResponse({
            'success': True,
            'conversations': conversations,
            'total_unread': total_unread
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["POST"])
def mark_conversation_read(request, user_id):
    """Mark all messages from a user as read"""
    try:
        user = get_object_or_404(User, id=user_id)
        
        # Get this customer's individual room
        room_name = f'Support - {user.username}'
        customer_room = Room.objects.filter(name=room_name).first()
        
        if customer_room:
            # Mark all customer messages in this room as read
            updated = Message.objects.filter(
                room=customer_room,
                user=user,
                is_ai_response=False,
                read_by_admin=False
            ).update(read_by_admin=True)
            
            return JsonResponse({
                'success': True,
                'messages_marked': updated
            })
        
        return JsonResponse({'success': True, 'messages_marked': 0})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
def admin_preorders(request):
    """Admin pre-orders management"""
    preorders = PreOrder.objects.select_related('user', 'product').all()
    
    # Apply filters
    status_filter = request.GET.get('status', '')
    search_query = request.GET.get('search', '')
    
    if status_filter:
        preorders = preorders.filter(status=status_filter)
    
    if search_query:
        preorders = preorders.filter(
            Q(orderid__icontains=search_query) |
            Q(full_name__icontains=search_query) |
            Q(product__prod_name__icontains=search_query)
        )
    
    # Statistics
    pending_count = PreOrder.objects.filter(status='pending').count()
    total_revenue = PreOrder.objects.filter(status='completed').aggregate(
        total=Sum('total_price')
    )['total'] or 0
    
    context = {
        'preorders': preorders,
        'pending_count': pending_count,
        'total_revenue': total_revenue,
    }
    return render(request, 'chat/admin_preorders.html', context)


@staff_member_required
def admin_add_order(request):
    """Admin manually creates a booking or pre-order"""
    if request.method == 'POST':
        order_type = request.POST.get('order_type')
        
        if order_type == 'preorder':
            # Create a pre-order
            product_id = request.POST.get('product_id')
            full_name = request.POST.get('full_name')
            email = request.POST.get('email')
            phone = request.POST.get('phone', '')
            quantity = int(request.POST.get('quantity', 1))
            variations = request.POST.get('variations', '')
            notes = request.POST.get('notes', '')
            due_date = request.POST.get('due_date') or None
            
            product = get_object_or_404(InventoryProduct, productid=product_id)
            unit_price = product.price or 0
            total_price = unit_price * quantity
            
            # Create admin user reference or use existing
            admin_user = request.user
            
            preorder = PreOrder.objects.create(
                user=admin_user,
                product=product,
                full_name=full_name,
                email=email,
                phone=phone,
                quantity=quantity,
                unit_price=unit_price,
                total_price=total_price,
                variations=variations,
                notes=notes,
                due_date=due_date,
                status='pending',
                source='admin'
            )
            
            # Handle design file upload
            if 'design_file' in request.FILES:
                preorder.design_file = request.FILES['design_file']
                preorder.save()
            
            # Log the action
            SystemLog.objects.create(
                actiontype='PreOrder Created',
                usertype='admin',
                description=f'Admin created pre-order #{preorder.orderid} for {full_name}',
                userid=request.user.id
            )
            
            messages.success(request, f'Pre-order #{preorder.orderid} created successfully!')
            
        elif order_type == 'booking':
            # Create a booking
            customer_name = request.POST.get('customer_name', '')
            total_items = int(request.POST.get('total_items', 1))
            price = request.POST.get('price', 0)
            status = request.POST.get('status', 'Pending')
            
            # Try to find or create customer
            customer = None
            email = request.POST.get('email', '')
            if email:
                customer = Customer.objects.filter(email=email).first()
                if not customer:
                    name_parts = customer_name.split(' ', 1)
                    customer = Customer.objects.create(
                        firstname=name_parts[0],
                        lastname=name_parts[1] if len(name_parts) > 1 else '',
                        email=email,
                        phonenumber=request.POST.get('phone', '')
                    )
            
            booking = Booking.objects.create(
                status=status,
                total_items=total_items,
                price=price,
                customerid=customer
            )
            
            # Log the action
            SystemLog.objects.create(
                actiontype='Booking Created',
                usertype='admin',
                description=f'Admin created booking #{booking.bookingid} for {customer_name}',
                userid=request.user.id
            )
            
            messages.success(request, f'Booking #{booking.bookingid} created successfully!')
        
        return redirect('chat:admin_orders')
    
    # GET request - show form with products list
    products = InventoryProduct.objects.filter(stockquantity__gt=0, availability=True)
    context = {
        'products': products,
    }
    return render(request, 'chat/admin_add_order.html', context)


@staff_member_required
def admin_preorder_update(request, order_id):
    """Update pre-order status and payment information"""
    from decimal import Decimal, InvalidOperation
    
    preorder = get_object_or_404(PreOrder, orderid=order_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        admin_notes = request.POST.get('admin_notes', '')
        old_status = preorder.status
        
        if new_status in dict(PreOrder.STATUS_CHOICES):
            preorder.status = new_status
            preorder.admin_notes = admin_notes
            preorder.admin_notified = True
            
            # Update due date
            due_date = request.POST.get('due_date')
            if due_date:
                preorder.due_date = due_date
            
            # Update payment information
            amount_paid = request.POST.get('amount_paid')
            if amount_paid:
                try:
                    preorder.amount_paid = Decimal(amount_paid)
                    preorder.payment_date = timezone.now()
                except (InvalidOperation, ValueError):
                    pass
            
            payment_method = request.POST.get('payment_method')
            if payment_method:
                preorder.payment_method = payment_method
            
            # Handle payment proof upload
            if 'payment_proof' in request.FILES:
                preorder.payment_proof = request.FILES['payment_proof']
            
            # If status changed to completed, create a Booking record and deduct stock
            if new_status == 'completed' and old_status != 'completed' and not preorder.booking:
                # Get or create customer record
                customer = None
                try:
                    customer = Customer.objects.filter(email=preorder.email).first()
                    if not customer:
                        # Create customer from preorder data
                        name_parts = preorder.full_name.split(' ', 1)
                        customer = Customer.objects.create(
                            firstname=name_parts[0],
                            lastname=name_parts[1] if len(name_parts) > 1 else '',
                            email=preorder.email,
                            phonenumber=preorder.phone
                        )
                except Exception:
                    pass
                
                # Deduct stock from inventory
                product = preorder.product
                if product.stockquantity >= preorder.quantity:
                    product.stockquantity -= preorder.quantity
                    product.save()
                    
                    # Log stock deduction
                    SystemLog.objects.create(
                        actiontype='Stock Deducted',
                        usertype='admin',
                        description=f'{preorder.quantity} units of {product.prod_name} deducted for pre-order #{order_id}',
                        userid=request.user.id
                    )
                else:
                    # Still complete but log warning
                    SystemLog.objects.create(
                        actiontype='Stock Warning',
                        usertype='admin',
                        description=f'Insufficient stock for {product.prod_name} (needed: {preorder.quantity}, available: {product.stockquantity})',
                        userid=request.user.id
                    )
                
                # Create booking record
                booking = Booking.objects.create(
                    status='Completed',
                    total_items=preorder.quantity,
                    price=preorder.total_price,
                    customerid=customer
                )
                preorder.booking = booking
                
                # Log the booking creation
                SystemLog.objects.create(
                    actiontype='Order Created',
                    usertype='admin',
                    description=f'Order #{booking.bookingid} created from pre-order #{order_id}',
                    userid=request.user.id
                )
            
            preorder.save()
            
            # Log the action
            SystemLog.objects.create(
                actiontype='PreOrder Updated',
                usertype='admin',
                description=f'Pre-order #{order_id} status changed to {new_status}',
                userid=request.user.id
            )
            
            messages.success(request, f'Pre-order #{order_id} updated successfully!')
        else:
            messages.error(request, 'Invalid status.')
    
    return redirect('chat:admin_preorders')


def view_receipt(request, order_id):
    """View receipt for a pre-order - accessible by both admin and order owner"""
    order = get_object_or_404(PreOrder, orderid=order_id)
    
    # Check access: admin or order owner
    if not request.user.is_staff and order.user != request.user:
        messages.error(request, 'You do not have permission to view this receipt.')
        return redirect('chat:my_preorders')
    
    return render(request, 'chat/receipt.html', {'order': order, 'order_type': 'preorder'})


def view_booking_receipt(request, booking_id):
    """View receipt for a booking - accessible by both admin and booking owner"""
    booking = get_object_or_404(Booking, bookingid=booking_id)
    
    # Check access: admin or booking owner
    if not request.user.is_staff:
        try:
            from chat.models import Customer
            customer = Customer.objects.get(email=request.user.email)
            if booking.customerid != customer:
                messages.error(request, 'You do not have permission to view this receipt.')
                return redirect('chat:customer_orders')
        except Customer.DoesNotExist:
            messages.error(request, 'You do not have permission to view this receipt.')
            return redirect('chat:customer_orders')
    
    return render(request, 'chat/booking_receipt.html', {'booking': booking, 'order_type': 'booking'})


# Contact Agent Request Endpoints
@require_http_methods(["POST"])
def request_contact_agent(request):
    """Customer requests to speak with a live agent"""
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'error': 'Not authenticated'}, status=401)
    
    try:
        from chat.models import ContactAgentRequest, Room, Message
        from django.contrib.auth.models import User
        
        data = json.loads(request.body)
        message = data.get('message', '').strip()
        
        # Create the contact agent request
        agent_request = ContactAgentRequest.objects.create(
            user=request.user,
            message=message,
            status='pending'
        )
        
        # Get or create the customer's support room
        room_name = f'Support - {request.user.username}'
        support_room, created = Room.objects.get_or_create(
            name=room_name,
            defaults={'created_by': request.user, 'description': f'Support chat for {request.user.username}'}
        )
        
        # Create a system message in the chat indicating agent request
        system_message = f"🔔 Customer requested to speak with a live agent."
        if message:
            system_message += f"\n\nReason: {message}"
        
        # Get admin user for system message
        admin_user = User.objects.filter(is_staff=True).first()
        if admin_user:
            Message.objects.create(
                room=support_room,
                user=request.user,
                content=system_message,
                is_ai_response=False,
                read_by_admin=False
            )
        
        return JsonResponse({
            'success': True,
            'request_id': agent_request.id,
            'message': 'Your request has been sent. An agent will be with you shortly.'
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["GET"])
def get_agent_requests(request):
    """Get pending contact agent requests for admin notification"""
    try:
        from chat.models import ContactAgentRequest
        
        # Get pending requests
        pending_requests = ContactAgentRequest.objects.filter(
            status='pending'
        ).select_related('user').order_by('-created_at')[:10]
        
        requests_data = [{
            'id': req.id,
            'user_id': req.user.id,
            'username': req.user.username,
            'full_name': f"{req.user.first_name} {req.user.last_name}".strip() or req.user.username,
            'initials': f"{req.user.first_name[0] if req.user.first_name else req.user.username[0]}{req.user.last_name[0] if req.user.last_name else ''}".upper(),
            'message': req.message[:100] + '...' if len(req.message) > 100 else req.message,
            'created_at': req.created_at.strftime('%I:%M %p'),
            'time_ago': _time_ago(req.created_at)
        } for req in pending_requests]
        
        return JsonResponse({
            'success': True,
            'requests': requests_data,
            'total_pending': pending_requests.count()
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["POST"])
def acknowledge_agent_request(request, request_id):
    """Admin acknowledges a contact agent request"""
    try:
        from chat.models import ContactAgentRequest
        from django.utils import timezone
        
        agent_request = get_object_or_404(ContactAgentRequest, id=request_id)
        agent_request.status = 'acknowledged'
        agent_request.acknowledged_by = request.user
        agent_request.acknowledged_at = timezone.now()
        agent_request.save()
        
        return JsonResponse({
            'success': True,
            'message': 'Request acknowledged'
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


def _time_ago(dt):
    """Helper function to get human-readable time ago"""
    from django.utils import timezone
    now = timezone.now()
    diff = now - dt
    
    seconds = diff.total_seconds()
    if seconds < 60:
        return 'Just now'
    elif seconds < 3600:
        mins = int(seconds / 60)
        return f'{mins}m ago'
    elif seconds < 86400:
        hours = int(seconds / 3600)
        return f'{hours}h ago'
    else:
        days = int(seconds / 86400)
        return f'{days}d ago'


@staff_member_required
@require_http_methods(["POST"])
def send_message_with_file(request):
    """Send a message with optional file attachment"""
    try:
        content = request.POST.get('content', '').strip()
        recipient_id = request.POST.get('recipient_id')
        attachment = request.FILES.get('attachment')
        
        if not content and not attachment:
            return JsonResponse({'success': False, 'error': 'Message or attachment required'}, status=400)
        
        if not recipient_id:
            return JsonResponse({'success': False, 'error': 'Recipient not specified'}, status=400)
        
        # Get the recipient user
        recipient = get_object_or_404(User, id=recipient_id)
        
        # Get the customer's specific support room
        room_name = f'Support - {recipient.username}'
        customer_room = Room.objects.filter(name=room_name).first()
        
        if not customer_room:
            customer_room = Room.objects.create(
                name=room_name,
                created_by=recipient,
                description=f'Support chat for {recipient.username}'
            )
        
        # Determine attachment type
        attachment_type = None
        if attachment:
            content_type = attachment.content_type
            if content_type.startswith('image/'):
                attachment_type = 'image'
            else:
                attachment_type = 'file'
        
        # Create message
        message = Message.objects.create(
            room=customer_room,
            user=request.user,
            content=content,
            attachment=attachment,
            attachment_type=attachment_type,
            is_ai_response=False
        )
        
        # Set admin as active
        customer_room.set_admin_active(request.user, duration_minutes=30)
        
        return JsonResponse({
            'success': True,
            'message': {
                'id': message.id,
                'content': message.content,
                'attachment_url': message.attachment_url,
                'attachment_type': message.attachment_type,
                'is_image': message.is_image,
                'timestamp': message.timestamp.strftime('%I:%M %p'),
                'is_admin': True
            }
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)
