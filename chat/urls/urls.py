# chat/urls.py
from django.urls import path
from ..views import views

urlpatterns = [
    path('', views.chat_home, name='chat_home'),
    path('rooms/', views.room_list, name='room_list'),
]
