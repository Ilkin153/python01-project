from django.contrib import admin
from django.urls import path, include
from blog.views import blog, blogcreate
urlpatterns = [
    path('blog/', blog, name='blog'),
    path('blogcreate/', blogcreate, name='blogcreate')
]