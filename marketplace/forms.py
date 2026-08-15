from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import HardwareStore, Product, StoreInventory

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):

  class Meta:
    model = User
    fields = ['username', 'email', 'phone_number']


class HardwareStoreForm(forms.ModelForm):

  class Meta:
    model = HardwareStore
    fields = ['hardware_shop', 'location', 'phone_number', 'logo']

class ProductForm(forms.ModelForm):
  class Meta:
    model = Product
    fields = ['name', 'category', 'unit']

class StoreInventoryForm(forms.ModelForm):
  class Meta:
    model = StoreInventory
    fields = ['product', 'price', 'is_available']