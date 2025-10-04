# multideporteApp/models.py
from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Noticia(models.Model):
    # Tipos: Titular Principal (Banner), Últimas Noticias (Grid), Artículos Destacados (Opinión)
    TIPO_CHOICES = [
        ('BANNER', 'Banner Principal'),
        ('GRID', 'Grid Noticias'),
        ('OPINION', 'Articulo/Opinion'),
    ]

    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=100, blank=True, null=True)
    imagen = models.ImageField(upload_to='noticias/') # Necesitarás Pillow instalado: pip install Pillow
    contenido = models.TextField(blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='GRID')
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    es_destacada = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo
    
    class Meta:
        verbose_name_plural = "Noticias"

class Evento(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=200)
    icono_clase = models.CharField(max_length=50, default='fa-calendar-alt') # Clase FontAwesome (ej: fa-futbol)
    hora = models.TimeField()
    fecha = models.DateField()

    def __str__(self):
        return f"{self.titulo} ({self.fecha})"