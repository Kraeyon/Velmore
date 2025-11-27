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
            # Update pricing
            settings.sublimation_price = request.POST.get('sublimation_price')
            settings.tarpaulin_price = request.POST.get('tarpaulin_price')
            settings.lanyard_price = request.POST.get('lanyard_price')
            settings.mug_price = request.POST.get('mug_price')
            
            # Update contact info
            settings.contact_phone = request.POST.get('contact_phone')
            settings.contact_email = request.POST.get('contact_email', '')
            
            # Update custom responses
            settings.greeting_message = request.POST.get('greeting_message')
            settings.default_message = request.POST.get('default_message')
            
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
