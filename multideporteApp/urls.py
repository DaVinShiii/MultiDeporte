# multideporteApp/urls.py
from django.urls import path
from . import views

urlpatterns = [ # <--- DEBE ser una LISTA (corchetes [])
    path('', views.home, name='home'),
    path('tienda/', views.tienda, name='tienda'),
    path('eventos/', views.eventos, name='eventos'),
    path('adaptado/', views.adaptado, name='adaptado'),
]