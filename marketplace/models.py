from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    Role_Choices = [('hardware_owner', 'Hardware_owner'), ('buyer', 'Buyer')]
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    role = models.CharField(max_length=15, choices=Role_Choices, default='hardware_owner')
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['phone_number', 'role']

class HardwareStore(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='hardware_store')
    hardware_shop = models.CharField(max_length=150, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    logo = models.ImageField(blank=True, null=True)
    def __str__(self):
        return self.hardware_shop or f"Store {self.id}"

class Category(models.Model):
    name = models.CharField(max_length = 100, unique= True)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=255, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    unit = models.CharField(max_length=50)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    def __str__(self):
        return f'{self.name} ({self.unit})'

class StoreInventory(models.Model): 
    store = models.ForeignKey(HardwareStore, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)
    def __str__(self):
        return f"{self.product.name}: (KSh {self.price})"