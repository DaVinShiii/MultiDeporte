# multideporte/urls.py (Archivo Principal)
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # DEBE COINCIDIR: 'multideporteApp.urls'
    path('', include('multideporteApp.urls')), 
]