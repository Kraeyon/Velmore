# chat/urls.py
from django.urls import path
from django.contrib.auth.views import LogoutView
from chat.views import account_login, admin_views, chatbot_settings_view, google_style_auth, preorder_views, password_reset

app_name = 'chat'

urlpatterns = [
    # Homepage
    path('', account_login.homepage, name='homepage'),
    
    # About page
    path('about/', account_login.about_page, name='about'),
    
    # Products page
    path('products/', account_login.products_page, name='products'),
    
    # Contact page
    path('contact/', account_login.contact_page, name='contact'),
    
    # Redirect to appropriate dashboard
    path('dashboard/', account_login.dashboard, name='dashboard'),
    
    # Auth
    path('login/', account_login.user_login, name='login'),
    path('register/', account_login.user_register, name='register'),
    path('logout/', LogoutView.as_view(next_page='chat:homepage'), name='logout'),
    
    # Password Reset (Security Question)
    path('password-reset/', password_reset.password_reset_security, name='password_reset'),
    path('password-reset/answer/', password_reset.password_reset_answer, name='password_reset_answer'),
    path('password-reset/new/', password_reset.password_reset_new, name='password_reset_new'),
    
    # Google-style auth (no password)
    path('signin/', google_style_auth.google_style_login, name='google_style_login'),
    path('signup/', google_style_auth.google_style_signup, name='google_style_signup'),
    
    # Admin dashboard
    path('admin-dashboard/', admin_views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/orders/', admin_views.admin_orders, name='admin_orders'),
    path('admin-dashboard/inventory/', admin_views.admin_inventory, name='admin_inventory'),
    path('admin-dashboard/inventory/add/', admin_views.admin_inventory_add, name='admin_inventory_add'),
    path('admin-dashboard/inventory/<int:product_id>/edit/', admin_views.admin_inventory_edit, name='admin_inventory_edit'),
    path('admin-dashboard/inventory/<int:product_id>/delete/', admin_views.admin_inventory_delete, name='admin_inventory_delete'),
    path('admin-dashboard/category/add/', admin_views.admin_category_add, name='admin_category_add'),
    path('admin-dashboard/category/<int:category_id>/delete/', admin_views.admin_category_delete, name='admin_category_delete'),
    path('admin-dashboard/category/<int:category_id>/size/add/', admin_views.admin_category_size_add, name='admin_category_size_add'),
    path('admin-dashboard/size/<int:size_id>/edit/', admin_views.admin_category_size_edit, name='admin_category_size_edit'),
    path('admin-dashboard/size/<int:size_id>/delete/', admin_views.admin_category_size_delete, name='admin_category_size_delete'),
    path('admin-dashboard/history/', admin_views.admin_history, name='admin_history'),
    path('admin-dashboard/chat/', admin_views.admin_chat, name='admin_chat'),
    path('admin-dashboard/chatbot-settings/', chatbot_settings_view.chatbot_settings_view, name='chatbot_settings'),
    path('admin-dashboard/preorders/', admin_views.admin_preorders, name='admin_preorders'),
    path('admin-dashboard/preorders/<int:order_id>/update/', admin_views.admin_preorder_update, name='admin_preorder_update'),
    path('admin-dashboard/preorder/<int:order_id>/delete/', admin_views.admin_preorder_delete, name='admin_preorder_delete'),
    path('admin-dashboard/preorder/<int:order_id>/reject/', admin_views.admin_preorder_reject, name='admin_preorder_reject'),
    path('admin-dashboard/booking/<int:booking_id>/update/', admin_views.admin_booking_update, name='admin_booking_update'),
    path('admin-dashboard/booking/<int:booking_id>/delete/', admin_views.admin_booking_delete, name='admin_booking_delete'),
    path('admin-dashboard/booking/<int:booking_id>/reject/', admin_views.admin_booking_reject, name='admin_booking_reject'),
    path('admin-dashboard/orders/add/', admin_views.admin_add_order, name='admin_add_order'),
    
    # Chat API endpoints
    path('api/chat/conversations/', admin_views.get_conversations_list, name='api_conversations_list'),
    path('api/chat/conversation/<int:user_id>/', admin_views.get_conversation, name='api_get_conversation'),
    path('api/chat/send/', admin_views.send_message, name='api_send_message'),
    path('api/chat/send-file/', admin_views.send_message_with_file, name='api_send_message_with_file'),
    path('api/chat/notifications/', admin_views.get_chat_notifications, name='api_chat_notifications'),
    path('api/chat/mark-read/<int:user_id>/', admin_views.mark_conversation_read, name='api_mark_conversation_read'),
    
    # Admin Notifications API
    path('api/admin/notifications/', admin_views.get_admin_notifications, name='api_admin_notifications'),
    path('api/admin/notifications/dismiss/', admin_views.dismiss_notification, name='api_dismiss_notification'),
    path('api/admin/notifications/clear-all/', admin_views.clear_all_notifications, name='api_clear_all_notifications'),
    
    # Contact Agent API endpoints
    path('api/chat/contact-agent/', admin_views.request_contact_agent, name='api_contact_agent'),
    path('api/chat/agent-requests/', admin_views.get_agent_requests, name='api_agent_requests'),
    path('api/chat/agent-requests/<int:request_id>/acknowledge/', admin_views.acknowledge_agent_request, name='api_acknowledge_agent_request'),
    
    # Keep old product routes for backward compatibility
    path('admin-dashboard/products/', account_login.admin_products, name='admin_products'),
    path('admin-dashboard/products/add/', account_login.admin_products_add, name='admin_products_add'),
    path('admin-dashboard/products/<int:product_id>/edit/', account_login.admin_products_edit, name='admin_products_edit'),
    path('admin-dashboard/products/<int:product_id>/delete/', account_login.admin_products_delete, name='admin_products_delete'),
    
    # Customer pages
    path('profile/', account_login.customer_profile, name='customer_profile'),
    
    # Customer chat API
    path('api/customer-chat/send/', account_login.customer_chat_send, name='api_customer_chat_send'),
    path('api/customer-chat/send-file/', account_login.customer_chat_send_with_file, name='api_customer_chat_send_with_file'),
    path('api/customer-chat/history/', account_login.customer_chat_history, name='api_customer_chat_history'),
    
    # Product detail
    path('product/<int:product_id>/', account_login.product_detail, name='product_detail'),
    
    # Pre-order module
    path('preorder/<int:product_id>/', preorder_views.preorder_form, name='preorder_form'),
    path('preorder/success/<int:order_id>/', preorder_views.preorder_success, name='preorder_success'),
    path('my-preorders/', preorder_views.my_preorders, name='my_preorders'),
    path('api/preorder/calculate/', preorder_views.calculate_total, name='api_preorder_calculate'),
    
    # Receipt
    path('receipt/<int:order_id>/', admin_views.view_receipt, name='view_receipt'),
    path('receipt/booking/<int:booking_id>/', admin_views.view_booking_receipt, name='view_booking_receipt'),
    
    # Notifications
    path('notifications/', account_login.user_notifications, name='user_notifications'),
    
    # Feedback/Testimonials
    path('submit-feedback/', account_login.submit_feedback, name='submit_feedback'),
]
