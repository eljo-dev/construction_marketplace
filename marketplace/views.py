from django.shortcuts import render, redirect
from .models import ContractorProfile
from .forms import ContractorProfileForm
from django.contrib.auth.decorators import login_required

@login_required
def edit_profile(request):
    profile = ContractorProfile.objects.get_or_create(user=request.user)[0]
    if request.method == 'POST':
        form = ContractorProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile_detail')
    else:
        form = ContractorProfileForm(instance=profile)
    return render(request, 'marketplace/edit_profile.html', {'form':form})

@login_required
def profile_detail(request):
    profile = ContractorProfile.objects.get_or_create(user=request.user)[0]
    return render(request, 'marketplace/profile_detail.html', {'profile':profile})