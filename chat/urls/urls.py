# chat/urls.py
from django.urls import path
from django.contrib.auth.views import LogoutView
from chat.views import account_login

app_name = 'chat'

urlpatterns = [
    # Landing page (homepage)
    path('', account_login.landing_page, name='landing'),
    
    # Redirect to appropriate dashboard
    path('dashboard/', account_login.dashboard, name='dashboard'),
    
    # Auth
    path('login/', account_login.user_login, name='login'),
    path('register/', account_login.user_register, name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    
    # User dashboard and features
    path('my-dashboard/', account_login.user_dashboard, name='user_dashboard'),
    path('chat/', account_login.chat_home, name='chat_home'),
    path('rooms/', account_login.room_list, name='room_list'),
    
    # Admin dashboard
    path('admin-dashboard/', account_login.admin_dashboard, name='admin_dashboard'),
]
