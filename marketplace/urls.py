from django.urls import path
from .views import edit_profile
from .views import profile_detail
from .views import contractor_list
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('profile/<int:pk>/', profile_detail, name ='profile_detail'),
    path('contractors/', contractor_list, name='contractor_list'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='logout.html'), name='logout')
    ]