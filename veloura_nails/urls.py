"""
URL configuration for veloura_nails project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from nails.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', indexpage, name='index'),
    path('about/', aboutpage, name='about'),
    path('contact/', contactpage, name='contact'),
    path('auth_page/', auth_page, name='auth_page'),
    path('logout/', user_logout, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('header',header, name='header'),
    path('footer',footer,name='footer'),
    path('addproducts',addproducts,name='addproducts'),
    path('product_data',product_data,name='product_data'),
    path('viewproduct' , viewproduct , name='viewproduct'),
    path('editproduct/<int:id>/', editproduct , name='editproduct'),
    path('updateproduct/<int:id>/', updateproduct , name='updateproduct'),
    path('deleteproduct/<int:id>/' , deleteproduct , name='deleteproduct'),
    path('product' , product , name='product'),
    path('productdetail/<int:id>/' , productdetail , name='productdetail'),
    path('addtocart' , add_to_cart , name='addtocart'),
    path('addtocart/<int:id>/',add_to_cart,name='addtocart'),
    path('cart/',cart_page,name='cart'),
    path('remove_cart/<int:id>/',remove_cart,name='remove_cart'),
    path('increase_cart/<int:id>/', increase_cart, name='increase_cart'),
    path('wishlist/',wishlist,name='wishlist'),
    path('addtowishlist/<int:id>/',addtowishlist,name='addtowishlist'),
    path('removewishlist/<int:id>/',removewishlist,name='removewishlist'),
    path('checkout', checkout_page , name='checkout'),
    path('buy-now/<int:id>/',buy_now,name='buy_now'),
    path('checkout-cart/',checkout_from_cart,name='checkout_cart'),
    path('proceed_payment/' , proceed_payment , name='proceed_payment'),
    path('razorpay-payment/',razorpay_payment,name='razorpay_payment'),
    path('payment-success/',payment_success,name='payment_success'),
    path('save-checkout-data/',save_checkout_data,name='save_checkout_data'),
    path('place-cod-order/',place_cod_order,name='place_cod_order'),
    path('order-confirmation/<int:id>/',order_confirmation,name='order_confirmation'),



]

urlpatterns += static(settings.MEDIA_URL,
document_root=settings.MEDIA_ROOT)
