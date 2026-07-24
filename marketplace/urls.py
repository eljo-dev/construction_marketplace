from django.urls import path
from .views import edit_profile
from .views import profile_detail
from .views import contractor_list

urlpatterns = [
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('profile/<int:pk>/', profile_detail, name ='profile_detail'),
    path('contractors/', contractor_list, name='contractor_list')
    ]