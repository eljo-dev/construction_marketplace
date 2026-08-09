from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import ContractorProfile

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):

  class Meta:
    model = User
    fields = ['username', 'email', 'phone_number']


class ContractorProfileForm(forms.ModelForm):

  class Meta:
    model = ContractorProfile
    fields = ['company_name', 'location', 'years_of_experience', 'about']