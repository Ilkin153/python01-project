from django.contrib import admin
from django.urls import path, include
from blog.views import blogs, blogcreate
urlpatterns = [
    path('blogs/', blogs, name='blogs'),
    path('blogcreate/', blogcreate, name='blogcreate')
]