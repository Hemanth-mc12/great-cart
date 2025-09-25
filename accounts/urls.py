from django.urls import path
from . import views  # make sure you have views.py

urlpatterns = [
    # Example path
    path('', views.home, name='account-home'),
]
