from django.urls import path
from . import views

urlpatterns = [
    path('api/profile/<str:phone_number>/', views.profile_by_phone, name='profile_by_phone'),
]

