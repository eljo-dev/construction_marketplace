from django import forms
from .models import ContractorProfile

class ContractorProfileForm(forms.ModelForm):
    class Meta:
        model = ContractorProfile
        fields = ['company_name', 'location', 'years_of_experience', 'about']