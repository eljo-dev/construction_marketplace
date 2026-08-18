from django.contrib import admin
from .models import HardwareStore, Product, StoreInventory, Category

admin.site.register(HardwareStore)
admin.site.register(Product)
admin.site.register(StoreInventory)
admin.site.register(Category)