# config/production.py
# Production settings

from .base import * #noqa
# Override settings for production

DEBUG = False

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('PRODUCTION_DB_NAME', default=''),
        'USER': config('PRODUCTION_DB_USER', default=''),
        'PASSWORD': config('PRODUCTION_DB_PASSWORD', default=''),
        'HOST': config('PRODUCTION_DB_HOST', default=''),
        'PORT': config('PRODUCTION_DB_PORT', default=''),
        'ATOMIC_REQUESTS': True
    }
}

# SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")