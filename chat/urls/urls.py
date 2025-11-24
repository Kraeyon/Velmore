# chat/urls.py
from django.urls import path
from django.contrib.auth.views import LogoutView
from chat.views import account_login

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
    
    # Admin dashboard
    path('admin-dashboard/', account_login.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/orders/', account_login.admin_orders, name='admin_orders'),
    path('admin-dashboard/inventory/', account_login.admin_inventory, name='admin_inventory'),
    path('admin-dashboard/products/', account_login.admin_products, name='admin_products'),
    path('admin-dashboard/products/add/', account_login.admin_products_add, name='admin_products_add'),
    path('admin-dashboard/products/<int:product_id>/edit/', account_login.admin_products_edit, name='admin_products_edit'),
    path('admin-dashboard/products/<int:product_id>/delete/', account_login.admin_products_delete, name='admin_products_delete'),
    path('admin-dashboard/chat/', account_login.admin_chat, name='admin_chat'),
]
