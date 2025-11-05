# chat/urls.py
from django.urls import path
from django.contrib.auth.views import LogoutView
from chat.views import views

app_name = 'chat'

urlpatterns = [
    # Redirect to appropriate dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Auth
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    
    # User dashboard and features
    path('my-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('chat/', views.chat_home, name='chat_home'),
    path('rooms/', views.room_list, name='room_list'),
    
    # Admin dashboard
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
