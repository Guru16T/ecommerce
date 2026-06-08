from django.contrib import admin
from .models import SellerAccount, Product, ProductImage, User, Cart, Details, Order

# Register your models here.
admin.site.register(User)
admin.site.register(SellerAccount)
admin.site.register(Product)
admin.site.register(ProductImage)
admin.site.register(Cart)
admin.site.register(Details)
admin.site.register(Order)