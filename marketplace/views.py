from django.shortcuts import render, redirect, get_object_or_404
from .models import HardwareStore, StoreInventory, Product, Category
from .forms import HardwareStoreForm, StoreInventoryForm, ProductForm, CustomUserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can now login.')
            return redirect('login')
        else:
            print(form.errors)
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def edit_profile(request):
    profile = HardwareStore.objects.get_or_create(user=request.user)[0]
    if request.method == 'POST':
        form = HardwareStoreForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('inventory')
    else:
        form = HardwareStoreForm(instance=profile)
    return render(request, 'marketplace/edit_profile.html', {'form': form})

#@login_required
def profile_detail(request, pk):
    profile = get_object_or_404(HardwareStore, pk=pk)
    return render(request, 'marketplace/profile_detail.html', {'profile':profile})

def hardware_list(request):
    stores = HardwareStore.objects.all()
    return render(request, 'marketplace/hardware_list.html', {'stores':stores})

@login_required
def add_inventory_item(request):
    profile = HardwareStore.objects.get_or_create(user=request.user)[0]
    if request.method == 'POST':
        form = StoreInventoryForm(request.POST)
        if form.is_valid():
            inventory_item = form.save(commit=False)
            inventory_item.store = profile
            inventory_item.save()
            return redirect('manage_inventory')
    else:
        form = StoreInventoryForm()
    return render(request, 'marketplace/add_inventory_item.html', {'form':form})

@login_required
def manage_inventory(request):
    profile = HardwareStore.objects.get_or_create(user=request.user)[0]
    items = StoreInventory.objects.filter(store=profile)
    return render(request, 'marketplace/manage_inventory.html', {'items': items})

@login_required
def edit_inventory_item(request, pk):
    profile = HardwareStore.objects.get(user=request.user)
    item = get_object_or_404(StoreInventory, pk=pk, store=profile)
    if request.method == 'POST':
        form = StoreInventoryForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('manage_inventory')
    else:
        form = StoreInventoryForm(instance=item)
    return render(request, 'marketplace/add_inventory_item.html', {'form':form})

@login_required
def delete_invetory_item(request, pk):
    profile = HardwareStore.objects.get(user=request.user)
    item = get_object_or_404(StoreInventory, pk=pk, store=profile)
    if request.method == 'POST':
        item.delete()
        return redirect('manage_inventory')
    else:
        return render(request, 'marketplace/confirm_delete.html', {'item':item})

def product_catalog(request):
    query = request.GET.get('q', '').strip()
    selected_category = request.GET.get('category', '').strip()
    items = StoreInventory.objects.select_related('store', 'product').order_by('price')
    categories = Category.objects.values_list('name', flat=True).distinct()
    if query:
        items = items.filter (Q(product__name__icontains=query))
    if selected_category:
        items = items.filter(product__category__name = selected_category)
    context = {'items':items, 'categories':categories, 'query':query, 'selected_category':selected_category}
    return render(request, 'marketplace/product_catalog.html', context)

def store_detail(request, store_name):
    store = get_object_or_404(HardwareStore, name=store_name)
    inventory_items = StoreInventory.objects.filter(store=store).select_related('product')
    context = {'store':store, 'inventory_items':inventory_items}
    return render(request, 'marketplace/store_detail.html', context)