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
    Message, Room, PreOrder, ProductCategory, AdminNotificationDismissal
)
from chat.forms import InventoryProductForm


@staff_member_required
def admin_dashboard(request):
    """Admin dashboard with statistics
    
    Dashboard Counts Logic:
    - Total Orders = All Pre-Orders + All Bookings
    - Completed Orders = All Completed Bookings only (not finished pre-orders)
    - Total Sales = Sum of Completed Bookings only
    - No double counting: finished pre-orders don't count as completed sales until their booking is completed
    """
    today = timezone.now().date()
    
    # Total Orders = All Pre-Orders + All Bookings
    total_preorders = PreOrder.objects.count()
    total_bookings = Booking.objects.count()
    total_orders_all = total_preorders + total_bookings
    
    # Pending Orders (active work in progress)
    pending_preorders = PreOrder.objects.filter(status__in=['pending', 'confirmed', 'processing', 'for_pickup']).count()
    pending_bookings = Booking.objects.filter(status__in=['Pending', 'For Layout', 'For Approval', 'For Printing', 'QC']).count()
    pending_orders = pending_preorders + pending_bookings
    
    # Completed Orders = Completed Bookings + Completed Pre-Orders
    completed_bookings = Booking.objects.filter(status='Completed').count()
    completed_preorders = PreOrder.objects.filter(status='completed').count()
    completed_orders = completed_bookings + completed_preorders
    
    # Total Sales = Sum of Completed Bookings + Completed Pre-Orders
    booking_sales = Booking.objects.filter(status='Completed').aggregate(
        total=Sum('price')
    )['total'] or 0
    preorder_sales = PreOrder.objects.filter(status='completed').aggregate(
        total=Sum('total_price')
    )['total'] or 0
    total_sales = float(booking_sales) + float(preorder_sales)
    
    # Today's orders (new entries today)
    total_orders_today = PreOrder.objects.filter(created_at__date=today).count()
    total_orders_today += Booking.objects.filter(bookingdate__date=today).count()
    
    # Format sales in thousands
    if total_sales >= 1000:
        total_sales_display = f"₱{total_sales/1000:.1f}k"
    else:
        total_sales_display = f"₱{total_sales:.0f}"
    
    # Recent orders - combine bookings and preorders into unified list
    recent_bookings_raw = Booking.objects.select_related('customerid').order_by('-bookingdate')[:5]
    recent_preorders_raw = PreOrder.objects.select_related('product', 'user').order_by('-created_at')[:5]
    
    # Create unified order list with consistent fields
    recent_orders = []
    
    for order in recent_preorders_raw:
        status_classes = {
            'pending': 'bg-yellow-100 text-yellow-800',
            'confirmed': 'bg-blue-100 text-blue-800',
            'processing': 'bg-purple-100 text-purple-800',
            'for_pickup': 'bg-cyan-100 text-cyan-800',
            'completed': 'bg-green-100 text-green-800',
            'cancelled': 'bg-red-100 text-red-800',
        }
        recent_orders.append({
            'order_type': 'preorder',
            'id': order.orderid,
            'type_label': order.product.prod_name if order.product else 'Pre-Order',
            'customer_name': order.full_name,
            'status_display': order.get_status_display(),
            'status_class': status_classes.get(order.status, 'bg-gray-100 text-gray-800'),
            'total': order.total_price,
            'date': order.created_at,
        })
    
    for booking in recent_bookings_raw:
        status_classes = {
            'Pending': 'bg-yellow-100 text-yellow-800',
            'For Layout': 'bg-indigo-100 text-indigo-800',
            'For Approval': 'bg-purple-100 text-purple-800',
            'For Printing': 'bg-cyan-100 text-cyan-800',
            'QC': 'bg-pink-100 text-pink-800',
            'Completed': 'bg-green-100 text-green-800',
            'Cancelled': 'bg-red-100 text-red-800',
        }
        recent_orders.append({
            'order_type': 'booking',
            'id': booking.bookingid,
            'type_label': 'Contact Form' if booking.source == 'custom' else 'Customization',
            'customer_name': booking.customer_name,
            'status_display': booking.status,
            'status_class': status_classes.get(booking.status, 'bg-gray-100 text-gray-800'),
            'total': booking.price or 0,
            'date': booking.bookingdate,
        })
    
    # Sort by date descending and take top 5
    recent_orders.sort(key=lambda x: x['date'], reverse=True)
    recent_orders = recent_orders[:5]
    
    # Keep original for backward compatibility
    recent_bookings = list(recent_bookings_raw)
    recent_preorders = list(recent_preorders_raw)
    
    # Recent activity logs
    recent_logs = SystemLog.objects.order_by('-timestamp')[:5]
    
    # Additional statistics
    total_customers = Customer.objects.count()
    low_stock_items = InventoryProduct.objects.filter(stockquantity__lt=20, stockquantity__gt=0).count()
    out_of_stock_items = InventoryProduct.objects.filter(stockquantity=0).count()
    
    # Monthly sales data for chart - Year over Year comparison
    # Get selected year from request, default to current year
    selected_year = int(request.GET.get('chart_year', today.year))
    current_year = today.year
    
    # Generate data for Jan-Dec (or up to current month if selected year is current year)
    month_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    this_year_sales = []
    last_year_sales = []
    
    # Determine how many months to show
    if selected_year == current_year:
        months_to_show = today.month
    else:
        months_to_show = 12
    
    for month in range(1, months_to_show + 1):
        # This year's sales (bookings + preorders)
        booking_total = Booking.objects.filter(
            bookingdate__year=selected_year,
            bookingdate__month=month,
            status='Completed'
        ).aggregate(total=Sum('price'))['total'] or 0
        preorder_total = PreOrder.objects.filter(
            created_at__year=selected_year,
            created_at__month=month,
            status='completed'
        ).aggregate(total=Sum('total_price'))['total'] or 0
        this_year_total = float(booking_total) + float(preorder_total)
        
        # Last year's sales (bookings + preorders)
        last_booking_total = Booking.objects.filter(
            bookingdate__year=selected_year - 1,
            bookingdate__month=month,
            status='Completed'
        ).aggregate(total=Sum('price'))['total'] or 0
        last_preorder_total = PreOrder.objects.filter(
            created_at__year=selected_year - 1,
            created_at__month=month,
            status='completed'
        ).aggregate(total=Sum('total_price'))['total'] or 0
        last_year_total = float(last_booking_total) + float(last_preorder_total)
        
        this_year_sales.append(float(this_year_total))
        last_year_sales.append(float(last_year_total))
    
    # Trim month labels to match data
    month_labels = month_labels[:months_to_show]
    
    # Available years for dropdown (show at least 5 years back)
    earliest_booking = Booking.objects.order_by('bookingdate').first()
    if earliest_booking:
        start_year = min(earliest_booking.bookingdate.year, current_year - 4)
    else:
        start_year = current_year - 4
    available_years = list(range(current_year, start_year - 1, -1))
    
    context = {
        'total_orders_today': total_orders_today,
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
        'total_sales': total_sales_display,
        'recent_orders': recent_orders,
        'recent_bookings': recent_bookings,
        'recent_preorders': recent_preorders,
        'recent_logs': recent_logs,
        'total_customers': total_customers,
        'low_stock_items': low_stock_items,
        'out_of_stock_items': out_of_stock_items,
        'this_year_sales': json.dumps(this_year_sales),
        'last_year_sales': json.dumps(last_year_sales),
        'month_labels': json.dumps(month_labels),
        'selected_year': selected_year,
        'available_years': available_years,
        'pending_preorders': pending_preorders,
    }
    return render(request, 'chat/admin_dashboard.html', context)


@staff_member_required
def admin_inventory(request):
    """Admin inventory management"""
    from django.db.models import Sum as DjSum
    
    # Get all products with size stocks
    products = InventoryProduct.objects.prefetch_related('size_stocks__size').all()
    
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
    
    # Get categories from ProductCategory model + existing product types
    db_categories = list(ProductCategory.objects.filter(is_active=True).values_list('name', flat=True))
    existing_categories = list(InventoryProduct.objects.values_list('prod_type', flat=True).distinct())
    all_categories = sorted(set(db_categories + [c for c in existing_categories if c]))
    
    # Get all categories for management with their sizes
    from chat.models import ProductSize
    import json
    all_category_objects = ProductCategory.objects.prefetch_related('sizes').all().order_by('name')
    
    # Build category-sizes mapping for JavaScript
    category_sizes = {}
    for cat in all_category_objects:
        category_sizes[cat.name] = [
            {'id': size.sizeid, 'name': size.name}
            for size in cat.sizes.filter(is_active=True).order_by('display_order', 'name')
        ]
    
    context = {
        'products': products_list,
        'total_products': total_products,
        'low_stock': low_stock,
        'out_of_stock': out_of_stock,
        'total_reserved': total_reserved,
        'categories': all_categories,
        'all_category_objects': all_category_objects,
        'category_sizes_json': json.dumps(category_sizes),
        'form': InventoryProductForm(),
    }
    return render(request, 'chat/admin_inventory.html', context)


@staff_member_required
def admin_inventory_add(request):
    """Add new inventory product"""
    if request.method == 'POST':
        print(f"POST data: {request.POST}")  # Debug
        print(f"FILES received: {request.FILES}")  # Debug
        form = InventoryProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            print(f"Product saved with image: {product.image}")  # Debug
            
            # Save size stocks and prices
            from chat.models import ProductSize, ProductSizeStock
            from decimal import Decimal
            import json
            size_stocks_json = request.POST.get('size_stocks', '{}')
            print(f"Size stocks JSON received: {size_stocks_json}")  # Debug
            try:
                size_stocks = json.loads(size_stocks_json)
                print(f"Parsed size stocks: {size_stocks}")  # Debug
                for size_id, data in size_stocks.items():
                    print(f"Processing size {size_id}: {data}")  # Debug
                    # Handle both old format (just stock) and new format (stock + price)
                    if isinstance(data, dict):
                        stock = int(data.get('stock', 0) or 0)
                        price = Decimal(data.get('price', 0) or 0)
                    else:
                        stock = int(data or 0)
                        price = Decimal(0)
                    
                    if stock > 0 or price > 0:
                        size = ProductSize.objects.filter(sizeid=int(size_id)).first()
                        if size:
                            ProductSizeStock.objects.create(
                                product=product,
                                size=size,
                                stock=stock,
                                price=price
                            )
            except (json.JSONDecodeError, ValueError) as e:
                print(f"Error saving size stocks: {e}")
            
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
            print(f"Form errors: {form.errors}")  # Debug
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    
    return redirect('chat:admin_inventory')


@staff_member_required
def admin_inventory_edit(request, product_id):
    """Edit inventory product"""
    product = get_object_or_404(InventoryProduct, productid=product_id)
    
    if request.method == 'POST':
        form = InventoryProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            
            # Update size stocks and prices
            from chat.models import ProductSize, ProductSizeStock
            from decimal import Decimal
            import json
            size_stocks_json = request.POST.get('size_stocks', '{}')
            try:
                size_stocks = json.loads(size_stocks_json)
                # Delete existing size stocks for this product
                ProductSizeStock.objects.filter(product=product).delete()
                # Create new ones
                for size_id, data in size_stocks.items():
                    # Handle both old format (just stock) and new format (stock + price)
                    if isinstance(data, dict):
                        stock = int(data.get('stock', 0) or 0)
                        price = Decimal(data.get('price', 0) or 0)
                    else:
                        stock = int(data or 0)
                        price = Decimal(0)
                    
                    if stock > 0 or price > 0:
                        size = ProductSize.objects.filter(sizeid=int(size_id)).first()
                        if size:
                            ProductSizeStock.objects.create(
                                product=product,
                                size=size,
                                stock=stock,
                                price=price
                            )
            except (json.JSONDecodeError, ValueError) as e:
                print(f"Error saving size stocks: {e}")
            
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
def admin_category_add(request):
    """Add new product category"""
    if request.method == 'POST':
        name = request.POST.get('category_name', '').strip()
        description = request.POST.get('category_description', '').strip()
        
        if name:
            if ProductCategory.objects.filter(name__iexact=name).exists():
                messages.error(request, f'Category "{name}" already exists.')
            else:
                ProductCategory.objects.create(name=name, description=description)
                messages.success(request, f'Category "{name}" added successfully!')
        else:
            messages.error(request, 'Category name is required.')
    
    return redirect('chat:admin_inventory')


@staff_member_required
def admin_category_delete(request, category_id):
    """Delete product category"""
    category = get_object_or_404(ProductCategory, id=category_id)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
    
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
    """Admin orders management - Unified Order Management Page
    
    Pre-Orders: Orders from Products page WITHOUT design/logo uploads
    Customizations: Orders WITH design/logo uploads + Contact form submissions (Bookings)
    
    Pre-Order Status: Pending → Confirmed → On-Process → For Pickup → Completed
    Booking Status: Pending → For Layout → For Approval → For Printing → QC → Completed
    """
    # Apply filters
    status_filter = request.GET.get('status', '')
    search_query = request.GET.get('search', '')
    order_type = request.GET.get('type', '')
    
    # Pre-Orders: Product orders WITHOUT design/logo files
    # Pre-Orders: Product orders WITHOUT design/logo files (exclude completed only, show cancelled)
    all_preorders = PreOrder.objects.select_related('product', 'user', 'booking', 'product_size').filter(
        Q(design_file='') | Q(design_file__isnull=True),
        Q(logo_file='') | Q(logo_file__isnull=True)
    ).exclude(status='completed')
    
    # Completed Pre-Orders (without design files) - for the Completed section
    completed_preorders = PreOrder.objects.select_related('product', 'user', 'booking', 'product_size').filter(
        Q(design_file='') | Q(design_file__isnull=True),
        Q(logo_file='') | Q(logo_file__isnull=True),
        status='completed'
    )
    
    # Customizations from Products: Orders WITH design/logo files (exclude completed only, show cancelled)
    custom_preorders = PreOrder.objects.select_related('product', 'user', 'booking', 'product_size').filter(
        Q(design_file__isnull=False) & ~Q(design_file='') |
        Q(logo_file__isnull=False) & ~Q(logo_file='')
    ).exclude(status='completed')
    
    # Active Bookings from Contact form (source='custom')
    active_bookings = Booking.objects.select_related('customerid', 'adminid').filter(
        status__in=['Pending', 'For Layout', 'For Approval', 'For Printing', 'QC']
    )
    
    # Completed Bookings
    completed_bookings = Booking.objects.select_related('customerid', 'adminid').filter(
        status='Completed'
    )
    
    # Apply search filter
    if search_query:
        all_preorders = all_preorders.filter(
            Q(orderid__icontains=search_query) |
            Q(full_name__icontains=search_query) |
            Q(product__prod_name__icontains=search_query)
        )
        custom_preorders = custom_preorders.filter(
            Q(orderid__icontains=search_query) |
            Q(full_name__icontains=search_query) |
            Q(product__prod_name__icontains=search_query)
        )
        active_bookings = active_bookings.filter(
            Q(bookingid__icontains=search_query) |
            Q(customerid__firstname__icontains=search_query) |
            Q(customerid__lastname__icontains=search_query)
        )
        completed_bookings = completed_bookings.filter(
            Q(bookingid__icontains=search_query) |
            Q(customerid__firstname__icontains=search_query) |
            Q(customerid__lastname__icontains=search_query)
        )
    
    # Apply status filter
    if status_filter:
        preorder_status_map = {
            'Pending': 'pending', 
            'Confirmed': 'confirmed',
            'On-Process': 'processing',
            'For Pickup': 'for_pickup',
            'Completed': 'completed',
            'Cancelled': 'cancelled'
        }
        if status_filter in preorder_status_map:
            all_preorders = all_preorders.filter(status=preorder_status_map[status_filter])
            custom_preorders = custom_preorders.filter(status=preorder_status_map[status_filter])
        
        # Filter bookings by status
        if status_filter in ['Pending', 'For Layout', 'For Approval', 'For Printing', 'QC']:
            active_bookings = active_bookings.filter(status=status_filter)
            completed_bookings = Booking.objects.none()
        elif status_filter == 'Completed':
            active_bookings = Booking.objects.none()
    
    # Filter by type
    if order_type == 'preorder':
        custom_preorders = PreOrder.objects.none()
        active_bookings = Booking.objects.none()
        completed_bookings = Booking.objects.none()
    elif order_type == 'customization':
        all_preorders = PreOrder.objects.none()
    
    # Get products for add order modal (include all available products, admin can order even if stock is low)
    products = InventoryProduct.objects.filter(availability=True).prefetch_related('size_stocks__size')
    
    # Get categories and sizes for add order modal
    from chat.models.category import ProductCategory
    from chat.models.sublimation_size import ProductSize
    from chat.models.product_size_stock import ProductSizeStock
    
    categories = ProductCategory.objects.filter(is_active=True)
    sizes = ProductSize.objects.filter(is_active=True).select_related('category')
    
    # Build product data with size stocks for JavaScript
    import json
    products_data = []
    for product in products:
        size_stocks = {}
        for ss in product.size_stocks.all():
            size_stocks[str(ss.size.sizeid)] = {
                'stock': ss.stock,
                'price': float(ss.price),
                'size_name': ss.size.name
            }
        products_data.append({
            'id': product.productid,
            'name': product.prod_name,
            'price': float(product.price) if product.price else 0,
            'stock': product.stockquantity,
            'category': product.prod_type or '',
            'size_stocks': size_stocks
        })
    products_json = json.dumps(products_data)
    
    # Add linked preorder info to bookings
    for booking in completed_bookings:
        booking.linked_preorder_obj = booking.preorders.first() if booking.source == 'preorder' else None
    for booking in active_bookings:
        booking.linked_preorder_obj = booking.preorders.first() if booking.source == 'preorder' else None
    
    # Statistics for the page
    # Pre-orders: without design/logo files
    preorder_stats = {
        'active': PreOrder.objects.filter(
            Q(design_file='') | Q(design_file__isnull=True),
            Q(logo_file='') | Q(logo_file__isnull=True),
            status__in=['pending', 'confirmed', 'processing', 'for_pickup']
        ).count(),
        'completed': PreOrder.objects.filter(
            Q(design_file='') | Q(design_file__isnull=True),
            Q(logo_file='') | Q(logo_file__isnull=True),
            status='completed'
        ).count(),
    }
    
    # Customizations: with design/logo files + bookings from contact form
    custom_preorder_active = PreOrder.objects.filter(
        Q(design_file__isnull=False) & ~Q(design_file='') |
        Q(logo_file__isnull=False) & ~Q(logo_file=''),
        status__in=['pending', 'confirmed', 'processing', 'for_pickup']
    ).count()
    booking_active = Booking.objects.filter(
        status__in=['Pending', 'For Layout', 'For Approval', 'For Printing', 'QC']
    ).count()
    
    # Total completed = completed bookings + completed pre-orders (all types)
    completed_preorders_count = PreOrder.objects.filter(status='completed').count()
    completed_bookings_count = Booking.objects.filter(status='Completed').count()
    
    customization_stats = {
        'active': custom_preorder_active + booking_active,
        'completed': completed_bookings_count + completed_preorders_count,
    }
    
    # Total sales = completed bookings + completed preorders
    booking_sales = Booking.objects.filter(status='Completed').aggregate(total=Sum('price'))['total'] or 0
    preorder_sales = PreOrder.objects.filter(status='completed').aggregate(total=Sum('total_price'))['total'] or 0
    total_sales = float(booking_sales) + float(preorder_sales)
    
    context = {
        'all_preorders': all_preorders,
        'custom_preorders': custom_preorders,
        'active_bookings': active_bookings,
        'completed_bookings': completed_bookings,
        'completed_preorders': completed_preorders,
        'products': products,
        'products_json': products_json,
        'categories': categories,
        'sizes': sizes,
        'preorder_stats': preorder_stats,
        'customization_stats': customization_stats,
        'total_sales': total_sales,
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
        
        # Get shared files (messages with attachments)
        shared_files = [{
            'id': msg.id,
            'url': msg.attachment_url,
            'is_image': msg.is_image,
            'timestamp': msg.timestamp.strftime('%b %d, %Y'),
            'sender': msg.user.username
        } for msg in messages_list if msg.attachment_url]
        
        return JsonResponse({
            'success': True,
            'messages': messages_data,
            'shared_files': shared_files,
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
@require_http_methods(["GET"])
def get_admin_notifications(request):
    """Get all admin notifications for the notification bell"""
    try:
        from chat.models import ContactAgentRequest
        
        # Get dismissed counts for this admin
        dismissals = {d.notification_type: d.dismissed_count 
                      for d in AdminNotificationDismissal.objects.filter(admin=request.user)}
        
        # 1. Chat notifications - unread messages from customers
        chat_unread = Message.objects.filter(
            room__name__startswith='Support - ',
            is_ai_response=False,
            read_by_admin=False
        ).exclude(user__is_staff=True).count()
        chat_dismissed = dismissals.get('chat', 0)
        chat_display = max(0, chat_unread - chat_dismissed) if chat_unread > chat_dismissed else 0
        
        # 2. Live agent requests - pending requests
        try:
            live_agent_count = ContactAgentRequest.objects.filter(
                status='pending'
            ).count()
        except Exception:
            live_agent_count = 0
        live_agent_dismissed = dismissals.get('live_agent', 0)
        live_agent_display = max(0, live_agent_count - live_agent_dismissed) if live_agent_count > live_agent_dismissed else 0
        
        # 3. New orders - pending pre-orders and bookings
        pending_preorders = PreOrder.objects.filter(status='pending').count()
        pending_bookings = Booking.objects.filter(status='Pending').count()
        new_orders_count = pending_preorders + pending_bookings
        new_orders_dismissed = dismissals.get('new_orders', 0)
        new_orders_display = max(0, new_orders_count - new_orders_dismissed) if new_orders_count > new_orders_dismissed else 0
        
        # 4. Low stock items (stock < 20 but > 0)
        low_stock_count = InventoryProduct.objects.filter(
            stockquantity__gt=0,
            stockquantity__lt=20,
            availability=True
        ).count()
        low_stock_dismissed = dismissals.get('low_stock', 0)
        low_stock_display = max(0, low_stock_count - low_stock_dismissed) if low_stock_count > low_stock_dismissed else 0
        
        # 5. Out of stock items
        out_of_stock_count = InventoryProduct.objects.filter(
            stockquantity=0,
            availability=True
        ).count()
        out_of_stock_dismissed = dismissals.get('out_of_stock', 0)
        out_of_stock_display = max(0, out_of_stock_count - out_of_stock_dismissed) if out_of_stock_count > out_of_stock_dismissed else 0
        
        return JsonResponse({
            'success': True,
            'chat_notifications': {
                'count': chat_display,
                'total': chat_unread,
                'label': 'Unread Messages'
            },
            'live_agent_requests': {
                'count': live_agent_display,
                'total': live_agent_count,
                'label': 'Live Agent Requests'
            },
            'new_orders': {
                'count': new_orders_display,
                'total': new_orders_count,
                'label': 'Pending Orders'
            },
            'low_stock': {
                'count': low_stock_display,
                'total': low_stock_count,
                'label': 'Low Stock Items'
            },
            'out_of_stock': {
                'count': out_of_stock_display,
                'total': out_of_stock_count,
                'label': 'Out of Stock'
            }
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["POST"])
def dismiss_notification(request):
    """Dismiss a notification type for the current admin"""
    try:
        data = json.loads(request.body)
        notification_type = data.get('type')
        count = data.get('count', 0)
        
        valid_types = ['chat', 'live_agent', 'new_orders', 'low_stock', 'out_of_stock']
        if notification_type not in valid_types:
            return JsonResponse({'success': False, 'error': 'Invalid notification type'}, status=400)
        
        # Update or create dismissal record
        dismissal, created = AdminNotificationDismissal.objects.update_or_create(
            admin=request.user,
            notification_type=notification_type,
            defaults={'dismissed_count': count}
        )
        
        return JsonResponse({'success': True, 'dismissed': notification_type})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
@require_http_methods(["POST"])
def clear_all_notifications(request):
    """Clear/dismiss all notifications for the current admin"""
    try:
        from chat.models import ContactAgentRequest
        
        # Get current counts
        chat_unread = Message.objects.filter(
            room__name__startswith='Support - ',
            is_ai_response=False,
            read_by_admin=False
        ).exclude(user__is_staff=True).count()
        
        try:
            live_agent_count = ContactAgentRequest.objects.filter(status='pending').count()
        except Exception:
            live_agent_count = 0
        
        pending_preorders = PreOrder.objects.filter(status='pending').count()
        pending_bookings = Booking.objects.filter(status='Pending').count()
        new_orders_count = pending_preorders + pending_bookings
        
        low_stock_count = InventoryProduct.objects.filter(
            stockquantity__gt=0, stockquantity__lt=20, availability=True
        ).count()
        
        out_of_stock_count = InventoryProduct.objects.filter(
            stockquantity=0, availability=True
        ).count()
        
        # Update all dismissals
        counts = {
            'chat': chat_unread,
            'live_agent': live_agent_count,
            'new_orders': new_orders_count,
            'low_stock': low_stock_count,
            'out_of_stock': out_of_stock_count,
        }
        
        for notif_type, count in counts.items():
            AdminNotificationDismissal.objects.update_or_create(
                admin=request.user,
                notification_type=notif_type,
                defaults={'dismissed_count': count}
            )
        
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@staff_member_required
def admin_preorders(request):
    """Admin pre-orders management - Redirects to unified Order Management page"""
    # Redirect to the unified order management page with preorder filter
    return redirect('chat:admin_orders')


@staff_member_required
def admin_add_order(request):
    """Admin manually creates a booking or pre-order"""
    if request.method == 'POST':
        order_type = request.POST.get('order_type')
        
        if order_type == 'preorder':
            # Create a pre-order
            product_id = request.POST.get('product_id')
            size_id = request.POST.get('size_id') or None
            full_name = request.POST.get('full_name')
            email = request.POST.get('email')
            phone = request.POST.get('phone', '')
            quantity = int(request.POST.get('quantity', 1))
            variations = request.POST.get('variations', '')
            notes = request.POST.get('notes', '')
            pickup_date_str = request.POST.get('pickup_date') or None
            
            # Validate pickup date is not in the past
            pickup_date = None
            if pickup_date_str:
                from datetime import datetime
                try:
                    pickup_date = datetime.strptime(pickup_date_str, '%Y-%m-%d').date()
                    if pickup_date < timezone.now().date():
                        messages.error(request, 'Pickup date cannot be in the past.')
                        return redirect('chat:admin_orders')
                except ValueError:
                    pass
            
            product = get_object_or_404(InventoryProduct, productid=product_id)
            
            # Get price based on size if selected, otherwise use product price
            unit_price = product.price or 0
            product_size = None
            if size_id:
                from chat.models.product_size_stock import ProductSizeStock
                from chat.models.sublimation_size import ProductSize
                try:
                    size_stock = ProductSizeStock.objects.get(product=product, size_id=size_id)
                    unit_price = size_stock.price
                    product_size = size_stock.size
                except ProductSizeStock.DoesNotExist:
                    pass
            
            total_price = unit_price * quantity
            
            # Create admin user reference or use existing
            admin_user = request.user
            
            preorder = PreOrder.objects.create(
                user=admin_user,
                product=product,
                product_size=product_size,
                full_name=full_name,
                email=email,
                phone=phone,
                quantity=quantity,
                unit_price=unit_price,
                total_price=total_price,
                variations=variations,
                notes=notes,
                pickup_date=pickup_date,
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
            # Create a custom booking (from admin panel)
            from decimal import Decimal
            from datetime import datetime
            
            customer_name = request.POST.get('customer_name', '')
            total_items = int(request.POST.get('total_items', 1))
            price_str = request.POST.get('price', '0')
            price = Decimal(price_str) if price_str else Decimal('0.00')
            description = request.POST.get('description', '')
            deadline_str = request.POST.get('deadline', '')
            
            # Parse and validate deadline
            deadline = None
            if deadline_str:
                try:
                    deadline = datetime.strptime(deadline_str, '%Y-%m-%d').date()
                    if deadline < timezone.now().date():
                        messages.error(request, 'Deadline cannot be in the past.')
                        return redirect('chat:admin_orders')
                except ValueError:
                    pass
            
            # Try to find or create customer
            customer = None
            email = request.POST.get('email', '')
            phone = request.POST.get('phone', '')
            
            if email:
                customer = Customer.objects.filter(email=email).first()
            
            if not customer and customer_name:
                name_parts = customer_name.split(' ', 1)
                customer = Customer.objects.create(
                    firstname=name_parts[0],
                    lastname=name_parts[1] if len(name_parts) > 1 else '',
                    email=email or f'customer_{timezone.now().timestamp()}@temp.com',
                    phonenumber=phone
                )
            
            booking = Booking.objects.create(
                status='Pending',  # Always starts as Pending
                total_items=total_items,
                price=price,
                customerid=customer,
                source='custom',  # Custom order created by admin
                description=description,
                deadline=deadline
            )
            
            # Log the action
            SystemLog.objects.create(
                actiontype='Booking Created',
                usertype='admin',
                description=f'Admin created custom booking #{booking.bookingid} for {customer_name}',
                userid=request.user.id
            )
            
            messages.success(request, f'Custom booking #{booking.bookingid} created successfully!')
        
        return redirect('chat:admin_orders')
    
    # GET request - show form with products list
    products = InventoryProduct.objects.filter(stockquantity__gt=0, availability=True)
    context = {
        'products': products,
    }
    return render(request, 'chat/admin_add_order.html', context)


@staff_member_required
def admin_preorder_update(request, order_id):
    """Update pre-order status and payment information
    
    When a Pre-Order reaches "Completed" status:
    - Deduct stock from inventory
    """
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
            
            # Update pickup date with validation
            pickup_date_str = request.POST.get('pickup_date')
            if pickup_date_str:
                from datetime import datetime
                try:
                    pickup_date = datetime.strptime(pickup_date_str, '%Y-%m-%d').date()
                    if pickup_date < timezone.now().date():
                        messages.error(request, 'Pickup date cannot be in the past.')
                        return redirect('chat:admin_orders')
                    preorder.pickup_date = pickup_date
                except ValueError:
                    pass
            
            # Update payment status
            payment_status = request.POST.get('payment_status')
            if payment_status in ['paid', 'unpaid']:
                preorder.payment_status = payment_status
                if payment_status == 'paid':
                    preorder.payment_date = timezone.now()
            
            # If status changed to COMPLETED, deduct stock from inventory
            if new_status == 'completed' and old_status != 'completed':
                product = preorder.product
                size = preorder.product_size
                
                # Try to deduct from size-specific stock first
                if size:
                    from chat.models import ProductSizeStock
                    size_stock = ProductSizeStock.objects.filter(product=product, size=size).first()
                    if size_stock and size_stock.stock >= preorder.quantity:
                        size_stock.stock -= preorder.quantity
                        size_stock.save()
                        SystemLog.objects.create(
                            actiontype='Stock Deducted',
                            usertype='admin',
                            description=f'{preorder.quantity} units of {product.prod_name} ({size.name}) deducted for pre-order #{order_id}',
                            userid=request.user.id
                        )
                    else:
                        available = size_stock.stock if size_stock else 0
                        SystemLog.objects.create(
                            actiontype='Stock Warning',
                            usertype='admin',
                            description=f'Insufficient stock for {product.prod_name} ({size.name}) (needed: {preorder.quantity}, available: {available})',
                            userid=request.user.id
                        )
                else:
                    # Fallback to product-level stock if no size specified
                    if product.stockquantity >= preorder.quantity:
                        product.stockquantity -= preorder.quantity
                        product.save()
                        SystemLog.objects.create(
                            actiontype='Stock Deducted',
                            usertype='admin',
                            description=f'{preorder.quantity} units of {product.prod_name} deducted for pre-order #{order_id}',
                            userid=request.user.id
                        )
                    else:
                        SystemLog.objects.create(
                            actiontype='Stock Warning',
                            usertype='admin',
                            description=f'Insufficient stock for {product.prod_name} (needed: {preorder.quantity}, available: {product.stockquantity})',
                            userid=request.user.id
                        )
                
                messages.success(request, f'Pre-order #{order_id} completed!')
            
            # If status changed FROM COMPLETED to something else, revert stock
            if old_status == 'completed' and new_status != 'completed':
                product = preorder.product
                size = preorder.product_size
                
                # Revert size-specific stock
                if size:
                    from chat.models import ProductSizeStock
                    size_stock = ProductSizeStock.objects.filter(product=product, size=size).first()
                    if size_stock:
                        size_stock.stock += preorder.quantity
                        size_stock.save()
                        SystemLog.objects.create(
                            actiontype='Stock Reverted',
                            usertype='admin',
                            description=f'{preorder.quantity} units of {product.prod_name} ({size.name}) returned to stock (pre-order #{order_id} status changed from completed)',
                            userid=request.user.id
                        )
                else:
                    # Revert product-level stock
                    product.stockquantity += preorder.quantity
                    product.save()
                    SystemLog.objects.create(
                        actiontype='Stock Reverted',
                        usertype='admin',
                        description=f'{preorder.quantity} units of {product.prod_name} returned to stock (pre-order #{order_id} status changed from completed)',
                        userid=request.user.id
                    )
                
                messages.info(request, f'Stock reverted for pre-order #{order_id}.')
            
            preorder.save()
            
            SystemLog.objects.create(
                actiontype='PreOrder Updated',
                usertype='admin',
                description=f'Pre-order #{order_id} status changed to {new_status}',
                userid=request.user.id
            )
            messages.success(request, f'Pre-order #{order_id} updated successfully!')
        else:
            messages.error(request, 'Invalid status.')
    
    return redirect('chat:admin_orders')


@staff_member_required
def admin_preorder_delete(request, order_id):
    """Delete a pre-order permanently"""
    preorder = get_object_or_404(PreOrder, orderid=order_id)
    
    if request.method == 'POST':
        SystemLog.objects.create(
            actiontype='PreOrder Deleted',
            usertype='admin',
            description=f'Pre-order #{order_id} ({preorder.product.prod_name}) deleted by admin',
            userid=request.user.id
        )
        preorder.delete()
        messages.success(request, f'Pre-order #{order_id} has been deleted.')
    
    return redirect('chat:admin_orders')


@staff_member_required
def admin_preorder_reject(request, order_id):
    """Reject a pre-order (set status to cancelled) with reason"""
    preorder = get_object_or_404(PreOrder, orderid=order_id)
    
    if request.method == 'POST':
        rejection_reason = request.POST.get('rejection_reason', '').strip()
        
        preorder.status = 'cancelled'
        # Store rejection reason in admin_notes
        rejection_note = f'\n[REJECTED by admin]\nReason: {rejection_reason}' if rejection_reason else '\n[REJECTED by admin]'
        preorder.admin_notes = (preorder.admin_notes or '') + rejection_note
        preorder.save()
        
        SystemLog.objects.create(
            actiontype='PreOrder Rejected',
            usertype='admin',
            description=f'Pre-order #{order_id} ({preorder.product.prod_name}) rejected by admin. Reason: {rejection_reason or "No reason provided"}',
            userid=request.user.id
        )
        messages.warning(request, f'Pre-order #{order_id} has been rejected.')
    
    return redirect('chat:admin_orders')


@staff_member_required
def admin_booking_delete(request, booking_id):
    """Delete a booking permanently"""
    booking = get_object_or_404(Booking, bookingid=booking_id)
    
    if request.method == 'POST':
        SystemLog.objects.create(
            actiontype='Booking Deleted',
            usertype='admin',
            description=f'Booking #{booking_id} ({booking.customer_name}) deleted by admin',
            userid=request.user.id
        )
        booking.delete()
        messages.success(request, f'Booking #{booking_id} has been deleted.')
    
    return redirect('chat:admin_orders')


@staff_member_required
def admin_booking_reject(request, booking_id):
    """Reject a booking (set status to Cancelled) with reason"""
    booking = get_object_or_404(Booking, bookingid=booking_id)
    
    if request.method == 'POST':
        rejection_reason = request.POST.get('rejection_reason', '').strip()
        
        booking.status = 'Cancelled'
        # Store rejection reason in description
        rejection_note = f'\n[REJECTED by admin]\nReason: {rejection_reason}' if rejection_reason else '\n[REJECTED by admin]'
        booking.description = (booking.description or '') + rejection_note
        booking.save()
        
        SystemLog.objects.create(
            actiontype='Booking Rejected',
            usertype='admin',
            description=f'Booking #{booking_id} ({booking.customer_name}) rejected by admin. Reason: {rejection_reason or "No reason provided"}',
            userid=request.user.id
        )
        messages.warning(request, f'Booking #{booking_id} has been rejected.')
    
    return redirect('chat:admin_orders')


@staff_member_required
def admin_booking_update(request, booking_id):
    """Update booking status and price
    
    Booking Status Flow:
    Pending → For Layout → For Approval → For Printing → QC → Completed
    
    Only Completed bookings count towards sales and can generate receipts.
    """
    from decimal import Decimal, InvalidOperation
    
    booking = get_object_or_404(Booking, bookingid=booking_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        price_str = request.POST.get('price', '')
        old_status = booking.status
        
        valid_statuses = [s[0] for s in Booking.STATUS_CHOICES]
        if new_status in valid_statuses:
            booking.status = new_status
            
            # Update price if provided
            if price_str:
                try:
                    booking.price = Decimal(price_str)
                except (InvalidOperation, ValueError):
                    pass
            
            booking.save()
            
            # Log the action
            SystemLog.objects.create(
                actiontype='Booking Updated',
                usertype='admin',
                description=f'Booking #{booking_id} status changed from {old_status} to {new_status}',
                userid=request.user.id
            )
            
            messages.success(request, f'Booking #{booking_id} updated successfully!')
        else:
            messages.error(request, 'Invalid status.')
    
    return redirect('chat:admin_orders')


def view_receipt(request, order_id):
    """View receipt for a pre-order - redirects to booking receipt if available
    
    Receipt Logic:
    - Only Bookings can generate receipts
    - Finished Pre-Orders must not show "Receipt" until converted into Bookings
    - If pre-order has a linked booking, redirect to booking receipt
    """
    order = get_object_or_404(PreOrder, orderid=order_id)
    
    # Check access: admin or order owner
    if not request.user.is_staff and order.user != request.user:
        messages.error(request, 'You do not have permission to view this receipt.')
        return redirect('chat:my_preorders')
    
    # If pre-order has a linked booking, redirect to booking receipt
    if order.booking:
        return redirect('chat:view_booking_receipt', booking_id=order.booking.bookingid)
    
    # If no booking yet, show info message
    messages.info(request, 'Receipt will be available once the pre-order is completed and the booking is completed.')
    return redirect('chat:my_preorders')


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
                return redirect('chat:my_preorders')
        except Customer.DoesNotExist:
            messages.error(request, 'You do not have permission to view this receipt.')
            return redirect('chat:my_preorders')
    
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


# Category Size Management Views
@staff_member_required
def admin_category_size_add(request, category_id):
    """Add new size to a category"""
    from chat.models import ProductSize
    
    category = get_object_or_404(ProductCategory, id=category_id)
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        display_order = request.POST.get('display_order', '0')
        is_active = request.POST.get('is_active') == 'on'
        
        if name:
            if ProductSize.objects.filter(category=category, name__iexact=name).exists():
                messages.error(request, f'Size "{name}" already exists in {category.name}.')
            else:
                try:
                    display_order = int(display_order)
                except ValueError:
                    display_order = 0
                    
                ProductSize.objects.create(
                    category=category,
                    name=name,
                    description=description,
                    display_order=display_order,
                    is_active=is_active
                )
                
                SystemLog.objects.create(
                    actiontype='Created',
                    usertype='admin',
                    description=f'Size "{name}" added to category {category.name}',
                    userid=request.user.id
                )
                
                messages.success(request, f'Size "{name}" added to {category.name}!')
        else:
            messages.error(request, 'Size name is required.')
    
    return redirect('chat:admin_inventory')


@staff_member_required
def admin_category_size_edit(request, size_id):
    """Edit a category size"""
    from chat.models import ProductSize
    
    size = get_object_or_404(ProductSize, sizeid=size_id)
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        display_order = request.POST.get('display_order', '0')
        is_active = request.POST.get('is_active') == 'on'
        
        if name:
            # Check if name exists for another size in same category
            if ProductSize.objects.filter(category=size.category, name__iexact=name).exclude(sizeid=size_id).exists():
                messages.error(request, f'Size "{name}" already exists in {size.category.name}.')
            else:
                try:
                    display_order = int(display_order)
                except ValueError:
                    display_order = 0
                
                size.name = name
                size.description = description
                size.display_order = display_order
                size.is_active = is_active
                size.save()
                
                SystemLog.objects.create(
                    actiontype='Updated',
                    usertype='admin',
                    description=f'Size "{name}" updated in {size.category.name}',
                    userid=request.user.id
                )
                
                messages.success(request, f'Size "{name}" updated!')
        else:
            messages.error(request, 'Size name is required.')
    
    return redirect('chat:admin_inventory')


@staff_member_required
def admin_category_size_delete(request, size_id):
    """Delete a category size"""
    from chat.models import ProductSize
    
    size = get_object_or_404(ProductSize, sizeid=size_id)
    
    if request.method == 'POST':
        size_name = size.name
        category_name = size.category.name
        size.delete()
        
        SystemLog.objects.create(
            actiontype='Deleted',
            usertype='admin',
            description=f'Size "{size_name}" deleted from {category_name}',
            userid=request.user.id
        )
        
        messages.success(request, f'Size "{size_name}" deleted!')
    
    return redirect('chat:admin_inventory')
