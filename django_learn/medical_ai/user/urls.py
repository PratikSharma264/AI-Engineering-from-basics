from django.contrib import admin
from django.urls import include, path
import views

urlpatterns = [
    path('home/', views.home, name='home'),
]