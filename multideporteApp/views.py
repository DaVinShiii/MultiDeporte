# multideporteApp/views.py

import os
from django.shortcuts import render
# Importa los modelos necesarios. Asegúrate de que los modelos Noticia y Evento existan en .models
from .models import Noticia, Evento # (Asumo que estos modelos están definidos)

def home(request):
    # Lógica para obtener los datos que se mostrarán en home.html
    
    # 1. Noticia del Banner Principal
    try:
        # Intenta obtener la noticia de tipo 'BANNER' y destacada
        banner_noticia = Noticia.objects.filter(tipo='BANNER', es_destacada=True).order_by('-fecha_publicacion').first()
    except Noticia.DoesNotExist:
        banner_noticia = None

    # 2. Últimas Noticias (Grid de 4)
    ultimas_noticias = Noticia.objects.filter(tipo='GRID').order_by('-fecha_publicacion')[:4]

    # 3. Próximos Eventos (Lista de 3)
    proximos_eventos = Evento.objects.all().order_by('fecha', 'hora')[:3]

    # 4. Artículos Destacados/Opinión (Los de la columna izquierda inferior)
    articulos_opinion = Noticia.objects.filter(tipo='OPINION').order_by('-fecha_publicacion')[:4]
    
    # Contexto que se pasa al template
    context = {
        'banner_noticia': banner_noticia,
        'ultimas_noticias': ultimas_noticias,
        'proximos_eventos': proximos_eventos,
        'articulos_opinion': articulos_opinion,
    }
    
    return render(request, 'home.html', context)

# FUNCIÓN DE VISTA PARA LA TIENDA (CORREGIDA)
def tienda(request):
    """Renderiza la página de la tienda, inyectando la configuración de Firebase."""
    
    # --- CONTEXTO MANDATORIO PARA CANVAS/FIREBASE ---
    # Obtenemos las variables globales del entorno. Son necesarias para la inicialización de Firebase.
    firebase_config = os.environ.get('__firebase_config', '')
    app_id = os.environ.get('__app_id', 'default-app-id')
    initial_auth_token = os.environ.get('__initial_auth_token', '')

    context = {
        'firebase_config': firebase_config,
        'app_id': app_id,
        'initial_auth_token': initial_auth_token,
    }
    # --------------------------------------------------
    
    return render(request, 'tienda.html', context)

# FUNCIÓN DE VISTA AÑADIDA: DEPORTE ADAPTADO
def adaptado(request):
    """Renderiza la página de deporte y ejercicio adaptado (adaptado.html)."""
    return render(request, 'adaptado.html', {})

# FUNCIÓN DE VISTA AÑADIDA: EVENTOS Y LIGAS
def eventos(request):
    """Renderiza la página de eventos, ligas y campeonatos (eventos.html)."""
    # Aquí podrías añadir lógica para obtener resultados, clasificaciones, etc.
    return render(request, 'eventos.html', {})
