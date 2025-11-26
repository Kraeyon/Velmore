from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Count, Sum
from django.utils import timezone
from datetime import timedelta
from chat.models import (
    InventoryProduct, Booking, SystemLog, Customer, 
    Message, Room
)
from chat.forms import InventoryProductForm


@staff_member_required
def admin_dashboard(request):
    """Admin dashboard with statistics"""
    today = timezone.now().date()
    
    # Get statistics
    total_orders_today = Booking.objects.filter(bookingdate__date=today).count()
    pending_orders = Booking.objects.filter(status='Pending').count()
    completed_orders = Booking.objects.filter(status='Completed').count()
    
    # Calculate total sales (sum of all completed bookings)
    total_sales = Booking.objects.filter(status='Completed').aggregate(
        total=Sum('price')
    )['total'] or 0
    
    # Format sales in thousands
    if total_sales >= 1000:
        total_sales_display = f"₱{total_sales/1000:.1f}k"
    else:
        total_sales_display = f"₱{total_sales:.0f}"
    
    # Recent orders
    recent_orders = Booking.objects.select_related('customerid').all()[:10]
    
    # Recent activity logs
    recent_logs = SystemLog.objects.all()[:5]
    
    context = {
        'total_orders_today': total_orders_today,
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
        'total_sales': total_sales_display,
        'recent_orders': recent_orders,
        'recent_logs': recent_logs,
    }
    return render(request, 'chat/admin_dashboard.html', context)


@staff_member_required
def admin_inventory(request):
    """Admin inventory management"""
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
    

    
    # Calculate statistics
    total_products = InventoryProduct.objects.count()
    low_stock = InventoryProduct.objects.filter(stockquantity__gt=0, stockquantity__lt=20).count()
    out_of_stock = InventoryProduct.objects.filter(stockquantity=0).count()
    
    # Get unique categories for filters
    categories = InventoryProduct.objects.values_list('prod_type', flat=True).distinct()
    
    context = {
        'products': products,
        'total_products': total_products,
        'low_stock': low_stock,
        'out_of_stock': out_of_stock,
        'categories': [c for c in categories if c],
        'form': InventoryProductForm(),
    }
    return render(request, 'chat/admin_inventory.html', context)


@staff_member_required
def admin_inventory_add(request):
    """Add new inventory product"""
    if request.method == 'POST':
        form = InventoryProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            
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
        form = InventoryProductForm(request.POST, instance=product)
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
    """Admin history/logs page"""
    logs = SystemLog.objects.all()
    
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
    
    context = {
        'logs': logs[:100],  # Limit to 100 most recent logs
    }
    return render(request, 'chat/admin_history.html', context)


@staff_member_required
def admin_orders(request):
    """Admin orders management"""
    orders = Booking.objects.select_related('customerid', 'adminid').all()
    
    # Apply filters
    status_filter = request.GET.get('status', '')
    search_query = request.GET.get('search', '')
    
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    if search_query:
        orders = orders.filter(
            Q(bookingid__icontains=search_query) |
            Q(customerid__firstname__icontains=search_query) |
            Q(customerid__lastname__icontains=search_query)
        )
    
    context = {
        'orders': orders,
    }
    return render(request, 'chat/admin_orders.html', context)


@staff_member_required
def admin_chat(request):
    """Admin chat interface"""
    # Get all customers with their latest messages
    customers = Customer.objects.all()
    
    context = {
        'customers': customers,
    }
    return render(request, 'chat/admin_chat.html', context)
