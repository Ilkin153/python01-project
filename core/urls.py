from django.contrib import admin
from django.urls import path
from core.views import homepage, about, contact, emailtosubs, thankyou

urlpatterns = [
    path('index/', homepage, name='homepage'),
    path('contact/', contact, name='contact'),
    path('about/', about, name='about'),
    path('emailtosubs/', emailtosubs, name='emailtosubs'),
    path('thankyou/', thankyou, name='thankyou')
]