
from .base import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

DATABASES = {
    #CONEXION A UNA BASE DE DATOS LOCAL POSTGREESQL
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': get_secret('DB_NAME'),
        'USER' : get_secret('USER'),
        'PASSWORD' : get_secret('PASSWORD'),
        'HOST': 'localhost',
        'PORT': '5432'
    }
}
STATIC_URL = 'static/'
# Para indicarle a django que en la carpeta static (que está en el mismo nivel que manage.py) estarán mis archivos estáticos, lo hacemos con la linea: 

STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
