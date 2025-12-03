from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from decimal import Decimal
import json

from chat.models import InventoryProduct, PreOrder, ProductSize, ProductCategory, ProductSizeStock


def preorder_form(request, product_id):
    """Display pre-order form for a specific product"""
    product = get_object_or_404(
        InventoryProduct.objects.prefetch_related('size_stocks__size'),
        productid=product_id
    )

    # Check if user is logged in
    if not request.user.is_authenticated:
        messages.info(request, 'Please log in to place a pre-order.')
        return redirect(f'/login/?next=/preorder/{product_id}/')

    # Check stock availability using size stocks
    total_stock = product.total_size_stock
    if total_stock <= 0:
        messages.warning(request, 'This product is currently out of stock.')
        return redirect('chat:product_detail', product_id=product_id)

    # Get user details for pre-filling
    user = request.user
    user_data = {
        'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
        'email': user.email,
        'phone': getattr(user, 'phone', '') or '',
    }

    # Try to get phone from customer profile if exists
    try:
        from chat.models import Customer
        customer = Customer.objects.filter(email=user.email).first()
        if customer and customer.phonenumber:
            user_data['phone'] = customer.phonenumber
    except Exception:
        pass

    if request.method == 'POST':
        return handle_preorder_submit(request, product, user_data)

    # Get available sizes with stock and price from ProductSizeStock
    size_stocks = product.size_stocks.filter(stock__gt=0).select_related('size')
    
    # Build size data for template (with stock and price)
    size_data = []
    for ss in size_stocks:
        size_data.append({
            'id': ss.size.sizeid,
            'name': ss.size.name,
            'stock': ss.stock,
            'price': float(ss.price),
            'price_display': f'₱{ss.price:,.2f}'
        })

    context = {
        'product': product,
        'user_data': user_data,
        'max_quantity': min(total_stock, 100),
        'size_stocks': size_stocks,
        'size_data_json': json.dumps(size_data),
    }
    return render(request, 'chat/preorder_form.html', context)


@login_required
def handle_preorder_submit(request, product, user_data):
    """Handle pre-order form submission"""
    try:
        quantity = int(request.POST.get('quantity', 1))
        product_size_id = request.POST.get('product_size', '').strip()
        variations = request.POST.get('variations', '').strip()
        notes = request.POST.get('notes', '').strip()
        logo_file = request.FILES.get('logo_file')
        design_file = request.FILES.get('design_file')

        # Validate quantity
        if quantity < 1:
            messages.error(request, 'Quantity must be at least 1.')
            return redirect('chat:preorder_form', product_id=product.productid)

        # Get product size and validate stock from ProductSizeStock
        product_size = None
        unit_price = Decimal('0.00')
        size_stock = None
        
        if product_size_id:
            try:
                product_size = ProductSize.objects.get(sizeid=product_size_id, is_active=True)
                # Get the size stock for this product and size
                size_stock = ProductSizeStock.objects.filter(
                    product=product,
                    size=product_size
                ).first()
                
                if size_stock:
                    if quantity > size_stock.stock:
                        messages.error(request, f'Only {size_stock.stock} items available for size {product_size.name}.')
                        return redirect('chat:preorder_form', product_id=product.productid)
                    unit_price = size_stock.price
                else:
                    messages.error(request, 'Selected size is not available for this product.')
                    return redirect('chat:preorder_form', product_id=product.productid)
            except ProductSize.DoesNotExist:
                messages.error(request, 'Invalid size selected.')
                return redirect('chat:preorder_form', product_id=product.productid)
        else:
            messages.error(request, 'Please select a size.')
            return redirect('chat:preorder_form', product_id=product.productid)

        # Calculate total
        total_price = unit_price * quantity

        # Create pre-order
        preorder = PreOrder.objects.create(
            user=request.user,
            product=product,
            full_name=user_data['full_name'],
            email=user_data['email'],
            phone=user_data['phone'],
            quantity=quantity,
            unit_price=unit_price,
            total_price=total_price,
            product_size=product_size,
            variations=variations,
            notes=notes,
            logo_file=logo_file,
            design_file=design_file,
            status='pending',
            source='user'
        )

        messages.success(request, f'Your pre-order #{preorder.orderid} has been submitted successfully!')
        return redirect('chat:preorder_success', order_id=preorder.orderid)

    except Exception as e:
        messages.error(request, f'Error submitting pre-order: {str(e)}')
        return redirect('chat:preorder_form', product_id=product.productid)


@login_required
def preorder_success(request, order_id):
    """Display pre-order success page"""
    preorder = get_object_or_404(PreOrder, orderid=order_id, user=request.user)
    return render(request, 'chat/preorder_success.html', {'preorder': preorder})


@login_required
def my_preorders(request):
    """Display user's pre-orders and custom orders with stats
    
    Pre-Order Status Flow:
    Pending → Confirmed → On-Process → For Pickup → Finished or Cancelled
    
    Custom Order (Booking) Status Flow:
    Pending → For Layout → For Approval → For Printing → QC → Completed
    """
    from chat.models import Booking, Customer
    
    preorders = PreOrder.objects.filter(user=request.user).select_related('product', 'booking').order_by('-created_at')
    
    # Get custom orders (Bookings) for this user via Customer email
    custom_orders = []
    try:
        customer = Customer.objects.get(email=request.user.email)
        custom_orders = Booking.objects.filter(
            customerid=customer,
            source='custom'
        ).order_by('-bookingdate')
    except Customer.DoesNotExist:
        pass
    
    # Calculate stats for preorders
    preorder_pending = preorders.filter(status='pending').count()
    preorder_processing = preorders.filter(status__in=['confirmed', 'processing', 'for_pickup']).count()
    preorder_completed = preorders.filter(status='completed').count()
    preorder_cancelled = preorders.filter(status='cancelled').count()
    
    # Calculate stats for custom orders
    custom_pending = len([o for o in custom_orders if o.status == 'Pending'])
    custom_processing = len([o for o in custom_orders if o.status in ['For Layout', 'For Approval', 'For Printing', 'QC']])
    custom_completed = len([o for o in custom_orders if o.status == 'Completed'])
    custom_cancelled = len([o for o in custom_orders if o.status == 'Cancelled'])
    
    # Combined stats
    pending_count = preorder_pending + custom_pending
    processing_count = preorder_processing + custom_processing
    completed_count = preorder_completed + custom_completed
    cancelled_count = preorder_cancelled + custom_cancelled
    total_orders = preorders.count() + len(custom_orders)
    
    context = {
        'preorders': preorders,
        'custom_orders': custom_orders,
        'pending_count': pending_count,
        'processing_count': processing_count,
        'completed_count': completed_count,
        'cancelled_count': cancelled_count,
        'total_orders': total_orders,
    }
    return render(request, 'chat/my_preorders.html', context)


def calculate_total(request):
    """AJAX endpoint to calculate total price based on size"""
    if request.method == 'POST':
        try:
            product_id = int(request.POST.get('product_id'))
            quantity = int(request.POST.get('quantity', 1))
            size_id = request.POST.get('size_id', '').strip()

            product = InventoryProduct.objects.get(productid=product_id)
            
            # Get price from ProductSizeStock
            unit_price = 0
            max_stock = 0
            
            if size_id:
                size_stock = ProductSizeStock.objects.filter(
                    product_id=product_id,
                    size_id=int(size_id)
                ).first()
                if size_stock:
                    unit_price = float(size_stock.price)
                    max_stock = size_stock.stock
            
            total = unit_price * quantity

            return JsonResponse({
                'success': True,
                'unit_price': unit_price,
                'quantity': quantity,
                'total': total,
                'max_stock': max_stock,
                'formatted_unit_price': f'₱{unit_price:,.2f}',
                'formatted_total': f'₱{total:,.2f}'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request'})
