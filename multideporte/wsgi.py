# multideporte/wsgi.py

import os

from django.core.wsgi import get_wsgi_application

# Esta línea establece la configuración de tu proyecto Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'multideporte.settings')

# Esta línea obtiene la aplicación WSGI para el servidor
application = get_wsgi_application()