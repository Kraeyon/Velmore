from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from decimal import Decimal

from chat.models import InventoryProduct, PreOrder, ProductSize, ProductCategory


def preorder_form(request, product_id):
    """Display pre-order form for a specific product"""
    product = get_object_or_404(InventoryProduct, productid=product_id)

    # Check if user is logged in
    if not request.user.is_authenticated:
        messages.info(request, 'Please log in to place a pre-order.')
        return redirect(f'/login/?next=/preorder/{product_id}/')

    # Check stock availability
    if product.stockquantity <= 0:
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

    # Get available sizes for this product's category
    product_sizes = []
    if product.prod_type:
        category = ProductCategory.objects.filter(name=product.prod_type).first()
        if category:
            product_sizes = ProductSize.objects.filter(category=category, is_active=True).order_by('display_order', 'name')

    context = {
        'product': product,
        'user_data': user_data,
        'max_quantity': min(product.stockquantity, 100),
        'product_sizes': product_sizes,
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

        if quantity > product.stockquantity:
            messages.error(request, f'Only {product.stockquantity} items available in stock.')
            return redirect('chat:preorder_form', product_id=product.productid)

        # Get product size if selected
        product_size = None
        if product_size_id:
            try:
                product_size = ProductSize.objects.get(sizeid=product_size_id, is_active=True)
            except ProductSize.DoesNotExist:
                pass

        # Calculate total
        unit_price = product.price or Decimal('0.00')
        total_price = unit_price * quantity

        # Create pre-order
        # pickup_date is set by admin only, not by user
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
    """Display user's pre-orders with stats
    
    Pre-Order Status Flow:
    Pending → Confirmed → On-Process → For Pickup → Finished or Cancelled
    """
    preorders = PreOrder.objects.filter(user=request.user).select_related('product', 'booking').order_by('-created_at')
    
    # Calculate stats
    pending_count = preorders.filter(status='pending').count()
    processing_count = preorders.filter(status__in=['confirmed', 'processing', 'for_pickup']).count()
    finished_count = preorders.filter(status='completed').count()
    cancelled_count = preorders.filter(status='cancelled').count()
    
    context = {
        'preorders': preorders,
        'pending_count': pending_count,
        'processing_count': processing_count,
        'completed_count': finished_count,  # Renamed to finished but keeping template var name
        'cancelled_count': cancelled_count,
    }
    return render(request, 'chat/my_preorders.html', context)


def calculate_total(request):
    """AJAX endpoint to calculate total price"""
    if request.method == 'POST':
        try:
            product_id = int(request.POST.get('product_id'))
            quantity = int(request.POST.get('quantity', 1))

            product = InventoryProduct.objects.get(productid=product_id)
            unit_price = float(product.price or 0)
            total = unit_price * quantity

            return JsonResponse({
                'success': True,
                'unit_price': unit_price,
                'quantity': quantity,
                'total': total,
                'formatted_total': f'₱{total:,.2f}'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request'})
