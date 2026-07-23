from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    Role_Choices = [('contractor', 'Contractor'), ('supplier', 'Supplier'), ('transporter', 'Transporter')]
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    role = models.CharField(max_length=15, choices=Role_Choices, default='contractor')
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['phone_number', 'role']

class ContractorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='contractor_profile')
    company_name = models.CharField(max_length=150, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    years_of_experience = models.IntegerField(default=0, blank=True, null=True)
    about = models.TextField(blank=True, null=True)

class Category(models.Model):
    name = models.CharField(max_length = 100, unique= True)
    def __str__(self):
        return self.name

class Supplier(models.Model):
    name = models.CharField(max_length = 100, unique= True)
    phone = models.CharField(max_length=15, unique=True)
    location = models.CharField(max_length=255)
    payment_code = models.CharField(max_length=50)
    def __str__(self):
        return self.name
    
class Product(models.Model):
    name = models.CharField(max_length=255, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    unit = models.CharField(max_length=50)
    def __str__(self):
        return f'{self.name} ({self.unit})'
