from django.shortcuts import render, redirect, get_object_or_404
from .models import ContractorProfile
from .forms import ContractorProfileForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .forms import CustomUserCreationForm
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can now login.')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form':form})

@login_required
def edit_profile(request):
    profile = ContractorProfile.objects.get_or_create(user=request.user)[0]
    if request.method == 'POST':
        form = ContractorProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile_detail', pk=profile.pk)
    else:
        form = ContractorProfileForm(instance=profile)
    return render(request, 'marketplace/edit_profile.html', {'form':form})

#@login_required
def profile_detail(request, pk):
    profile = get_object_or_404(ContractorProfile, pk=pk)
    return render(request, 'marketplace/profile_detail.html', {'profile':profile})

def contractor_list(request):
    contractors = ContractorProfile.objects.all()
    return render(request, 'marketplace/contractor_list.html', {'contractors':contractors})