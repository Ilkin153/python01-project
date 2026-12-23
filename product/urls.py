from django.contrib import admin
from django.urls import path, include
from product.views import cart, checkout, shopdetail, shop

urlpatterns = [
    path('cart/', cart, name='cart'),
    path('checkout/', checkout, name='checkout'),
    path('shopdetail/',shopdetail, name='shopdetail' ),
    path('shop/', shop, name='shop')
]