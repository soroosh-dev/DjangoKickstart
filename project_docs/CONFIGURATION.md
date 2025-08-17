# Configuration Guide

This guide explains how to configure the Django boilerplate for different environments and use cases.

## Environment Variables

The project uses environment variables for configuration. Copy `.env_example` to `.env` and update the values:

```bash
cp .env_example .env
```

### Required Variables

```ini
# Environment settings
# ENVIRONMENT can hold either local, production or test
ENVIRONMENT=local

# Django
DJANGO_SECRET_KEY=your-secret-key-here

# Redis settings
REDIS_URL=redis://:@redis:6379

# In containerized environment database configuration should align with configurations set in docker-compose file
# Test database (Utilized when environment is set to test)
TEST_DB_NAME=
TEST_DB_USER=
TEST_DB_PASSWORD=
TEST_DB_HOST=

# Production database (Utilized when environment is set to production)
PRODUCTION_DB_NAME=
PRODUCTION_DB_USER=
PRODUCTION_DB_PASSWORD=
PRODUCTION_DB_HOST=

# Logging
LOG_LEVEL=INFO
LOG_DIR=logs

# Query Logging
QLOG_LOG_QUERIES_TO_CONSOLE=true
QLOG_LOG_QUERIES_TO_FILE=false
QLOG_LOG_LEVEL=DEBUG
```

## Settings Structure

The settings are split across multiple files in the `config` directory:

- `base.py`: Base settings shared across all environments
- `local.py`: Development-specific settings
- `production.py`: Production settings
- `app_settings/`: App-specific settings

## Environment-Specific Configuration

### Development (local.py)

```python
from .base import *

DEBUG = True

# Development apps
INSTALLED_APPS += [
    'debug_toolbar',
]

# Development middleware
MIDDLEWARE += [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
    'apps.core.middlewares.expose_queries_middleware',
]

# Debug toolbar settings
INTERNAL_IPS = ['127.0.0.1']
```

### Production (production.py)

```python
from .base import *

DEBUG = False

# Security settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF = True

# Production middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    # ... other middleware
]
```

## Custom App Settings

For app-specific settings, create a new file in `config/app_settings/` and import it in the appropriate settings file.

Example `config/app_settings/email.py`:

```python
# Email settings
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-email-password'
```

Then import it in `base.py` or environment-specific settings:

```python
from .app_settings.email import *
```

## Logging Configuration

Logging is configured in `base.py` with the following structure:

- Console logging for development
- File logging for production
- Separate log files for different log levels
- Rotating file handler to prevent large log files

To customize logging, update the `LOGGING` dictionary in `base.py`.

## Custom Middleware

The project includes a custom query logging middleware. To enable/disable it:

```python
# In local.py or production.py
MIDDLEWARE += [
    'apps.core.middlewares.expose_queries_middleware',
]
```

Configure logging behavior using these environment variables:

```ini
QLOG_LOG_QUERIES_TO_CONSOLE=true
QLOG_LOG_QUERIES_TO_FILE=false
QLOG_LOG_LEVEL=DEBUG
```

## Security Considerations

1. Never commit `.env` to version control
2. Use strong secret keys
3. Keep `DEBUG=False` in production
4. Use HTTPS in production
5. Set appropriate CORS headers if using an API
6. Keep dependencies updated

## Deployment Configuration

For production deployment, make sure to:

1. Set `DEBUG=False`
2. Configure a production database
3. Set up proper static files handling
4. Configure a production WSGI server (Gunicorn, uWSGI)
5. Set up a reverse proxy (Nginx, Apache)
6. Configure SSL/TLS
7. Set up monitoring and error tracking
