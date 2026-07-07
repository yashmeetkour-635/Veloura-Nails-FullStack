from django.contrib import admin
from .models import *

class addproductmodel(admin.ModelAdmin):
    list_display = ['id', 'product_name' , 'brand_name','category' , 'category_type' , 'product_description' , 'product_quantity' , 'product_color' , 'product_price' , 'product_image']

admin.site.register(sellerregister)
admin.site.register(addproduct,addproductmodel)
admin.site.register(Order)
