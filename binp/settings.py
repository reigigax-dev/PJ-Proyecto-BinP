import os
from datetime import timedelta
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-n2t*_!w8b=(n^ylcqse_k52tal^xdm)m2w2uke&+wn43dv=9+#'
DEBUG = True


# Hosts permitidos para correr la pagina (solo de momento para el desarrollo)
ALLOWED_HOSTS = ['127.0.0.1', '0.0.0.0', 'localhost']


# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Aplicaciones de Django divididas segun sus funciones
    'binp_api',
    'binp_front',

    # Librerias que se utilizaran dentro del proyecto
    'rest_framework',           # Manejo y proveedor de la API
    'rest_framework_simplejwt', # Token de autentificacion
    'silk',                     # Performance de los endpoins de la API
    'drf_spectacular',          # Documentacion de la API
    'django_filters',           # Filtrado dinamico de consultas
    'corsheaders',              # Accceso a los Endpoints desde otros dominios
]

AUTH_USER_MODEL = 'binp_api.User'

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',

    'corsheaders.middleware.CorsMiddleware',

    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',

    # Middleware agregados
    'silk.middleware.SilkyMiddleware',
]

# Confuguracion de rutas las cuelas pueden utilizar y consultar
CORS_ALLOWED_ORIGINS = [
    'http://localhost:5173',
]
CORS_ALLOW_CREDENTIALS = True

ROOT_URLCONF = 'binp.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


WSGI_APPLICATION = 'binp.wsgi.application'


# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
        
        #'ENGINE': 'django.db.backends.postgresql',
        #'NAME': os.environ['POSTGRES_DB'],
        #'USER': os.environ['POSTGRES_USER'],
        #'PASSWORD': os.environ['POSTGRES_PASSWORD'],
        #'HOST': os.environ['POSTGRES_HOST'],
        #'PORT': os.environ['POSTGRES_PORT'],
    }
}


# Password validation
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/6.0/topics/i18n/
LANGUAGE_CODE = 'es-CL'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.0/howto/static-files/
STATIC_URL = 'static/'


REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    'DEFAULT_FILTER_BACKENDS': ['django_filters.rest_framework.DjangoFilterBackend'],
    #'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    #'PAGE_SIZE': 4,
    #'DEFAULT_THROTTLE_CLASSES': [
    #    'rest_framework.throttling.AnonRateThrottle',
    #    'rest_framework.throttling.UserRateThrottle',
    #],
    #'DEFAULT_THROTTLE_RATES': {
    #    'anon': '1000/minute',
    #    'user': '1000/minute',
    #}
}

# Documentacion y funcionamiento de API
SPECTACULAR_SETTINGS = {
    'TITLE':'BinP Inventario y Prestamos API',
    'DESCRIPTION':'Una api simple de manejo de inventario y de prestamos de items almacenados en bodegas',
    'VERSION':'1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
    # OTHER SETTINGS
}

"""
Almacenamiento de Caches (REDIS)
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient'
        }
    }
}
"""

SIMPLE_JWT = {
    'AUTH_HEADER_TYPES': ('JWT',),
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

SILKY_PYTHON_PROFILER = True