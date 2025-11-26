from django.contrib import admin
from django.urls import path
from TallerPost import views

urlpatterns = [
    path('formulario/', views.inicio, name='inicio'),
    path('destino/', views.destino, name='destino'),
]