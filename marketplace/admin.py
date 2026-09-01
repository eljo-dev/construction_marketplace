from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from .models import HardwareStore, Product, StoreInventory, Category

User = get_user_model()
admin.site.register(User, UserAdmin)

admin.site.register(HardwareStore)
admin.site.register(Product)
admin.site.register(StoreInventory)
admin.site.register(Category)