from django.urls import path, include
from .views import edit_profile, profile_detail, hardware_list, manage_inventory, add_inventory_item, edit_inventory_item, delete_invetory_item, product_catalog, store_detail
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('profile/<int:pk>/', profile_detail, name ='profile_detail'),
    path('contractors/', hardware_list, name='hardware_list'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='logout.html'), name='logout'),
    path('inventory/', manage_inventory, name='manage_inventory'),
    path('inventory/add/', add_inventory_item, name='add_inventory_item'),
    path('inventory/edit/<int:pk>/', edit_inventory_item, name='edit_inventory_item'),
    path('inventory/delete/<int:pk>/', delete_invetory_item, name='delete_inventory_item'),
    path('catalog/', product_catalog, name='product_catalog'),
    path('store/<str:store_name>/', store_detail, name='store_detail')
    ]