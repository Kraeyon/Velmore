from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from chat.models import ChatbotSettings


@staff_member_required
def chatbot_settings_view(request):
    """Custom view for chatbot settings - accessible without full admin"""
    settings = ChatbotSettings.get_settings()
    
    if request.method == 'POST':
        try:
            # Update pricing - Apparel & DTF
            settings.sublimation_price = request.POST.get('sublimation_price')
            settings.dtf_a4_price = request.POST.get('dtf_a4_price', 50.00)
            settings.dtf_a3_price = request.POST.get('dtf_a3_price', 80.00)
            
            # Update pricing - Tarpaulin
            settings.tarpaulin_price = request.POST.get('tarpaulin_price')
            
            # Update pricing - Stickers & Vinyl
            settings.sticker_price = request.POST.get('sticker_price', 50.00)
            settings.vinyl_price = request.POST.get('vinyl_price', 100.00)
            
            # Update pricing - Promotional Items
            settings.lanyard_price = request.POST.get('lanyard_price')
            settings.mug_price = request.POST.get('mug_price')
            settings.tumbler_price = request.POST.get('tumbler_price', 350.00)
            settings.keychain_price = request.POST.get('keychain_price', 30.00)
            
            # Update pricing - ID & Services
            settings.id_printing_price = request.POST.get('id_printing_price', 50.00)
            settings.lamination_price = request.POST.get('lamination_price', 20.00)
            
            # Update contact info
            settings.contact_phone = request.POST.get('contact_phone')
            settings.contact_email = request.POST.get('contact_email', '')
            
            # Update custom responses
            settings.greeting_message = request.POST.get('greeting_message')
            settings.default_message = request.POST.get('default_message')
            settings.quotation_message = request.POST.get('quotation_message')
            settings.order_status_message = request.POST.get('order_status_message')
            settings.payment_terms_message = request.POST.get('payment_terms_message')
            
            # Update delivery & turnaround
            settings.metro_delivery_days = request.POST.get('metro_delivery_days', '1-2 days')
            settings.provincial_delivery_days = request.POST.get('provincial_delivery_days', '3-5 days')
            settings.standard_turnaround = request.POST.get('standard_turnaround', '3-5 business days')
            settings.rush_turnaround = request.POST.get('rush_turnaround', '1-2 business days (additional fee applies)')
            
            # Update business information
            settings.business_hours = request.POST.get('business_hours')
            settings.business_address = request.POST.get('business_address')
            settings.facebook_link = request.POST.get('facebook_link', '')
            settings.minimum_order_qty = request.POST.get('minimum_order_qty')

            settings.save()
            messages.success(request, 'Chatbot settings updated successfully!')
            return redirect('chat:chatbot_settings')
        except Exception as e:
            messages.error(request, f'Error updating settings: {str(e)}')
    
    context = {
        'settings': settings,
    }
    return render(request, 'chat/chatbot_settings.html', context)
