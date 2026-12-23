from django.contrib import admin
from django.urls import path, include
from user.views import login, profile, register

urlpatterns = [
    path('login/', login, name='login'),
    path('profile/', profile, name='profile'),
    path('register/', register, name='register' ),
]