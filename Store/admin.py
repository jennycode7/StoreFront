from django.contrib import admin
from .models import SellerInfo, Profile, Product
# Register your models here.

admin.site.register(SellerInfo)
admin.site.register(Profile)
admin.site.register(Product)