from django.urls import path
from . import views  # make sure you have views.py

urlpatterns = [
    path('', views.home, name='category-home'),
]
