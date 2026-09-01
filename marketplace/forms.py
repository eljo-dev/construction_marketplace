from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import HardwareStore, Product, StoreInventory

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):

  class Meta:
    model = User
    fields = ['username', 'email', 'phone_number']
  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    for field in self.fields.values():
      field.widget.attrs.update({'class': 'form-control'})
    self.fields['username'].widget.attrs.update({'placeholder': 'Enter username'})
    self.fields['email'].widget.attrs.update({'placeholder': 'Enter email address'})
    if 'phone_number' in self.fields:
          self.fields['phone_number'].widget.attrs.update({'placeholder': 'Enter phone number (e.g. 0712345678)'})
      
    self.fields['password1'].widget.attrs.update({'placeholder': 'Enter password'})
    self.fields['password2'].widget.attrs.update({'placeholder': 'Confirm password'})
    self.fields['password1'].help_text = 'Passwords must include capital letters and numbers.'


class HardwareStoreForm(forms.ModelForm):

  class Meta:
    model = HardwareStore
    fields = ['hardware_shop', 'location', 'phone_number', 'logo']
  def __init__(self, *args, **kwargs):
      super().__init__(*args, **kwargs)
      for field in self.fields.values():
        field.widget.attrs.update({'class': 'form-control'})

class ProductForm(forms.ModelForm):
  class Meta:
    model = Product
    fields = ['name', 'category', 'unit']
  def __init__(self, *args, **kwargs):
      super().__init__(*args, **kwargs)
      for field in self.fields.values():
        field.widget.attrs.update({'class': 'form-control'})

class StoreInventoryForm(forms.ModelForm):
  class Meta:
    model = StoreInventory
    fields = ['product', 'price', 'is_available']
  def __init__(self, *args, **kwargs):
      super().__init__(*args, **kwargs)
      for name, field in self.fields.items():
        if isinstance(field.widget, forms.CheckboxInput):
          field.widget.attrs.update({'class': 'form-check-input'})
        else:
          field.widget.attrs.update({'class': 'form-control'})