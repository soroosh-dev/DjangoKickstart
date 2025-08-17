# config/local.py
# Local development settings

from .base import * #noqa
# Override settings for local development

DEBUG = True
# ... other local settings ...

MIDDLEWARE.append('apps.core.middlewares.expose_queries_middleware')
CACHES['default'] = {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "locmem",
    }
TEMPLATES[0]['OPTIONS']['context_processors'].append('django.template.context_processors.debug')