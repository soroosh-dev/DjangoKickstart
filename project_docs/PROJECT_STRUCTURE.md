# Project Structure

This document outlines the structure of the Django boilerplate project and explains the purpose of key directories and files.

## Root Directory

```
├── apps/                  # Custom Django applications
│   └── core/              # Core application with shared functionality
│       ├── api/           # API-related code
│       ├── migrations/    # Database migrations
│       ├── __init__.py
│       ├── admin.py       # Admin configurations
│       ├── apps.py        # App config
│       ├── middlewares.py # Custom middleware
│       ├── models.py      # Shared models
│       ├── throttles.py   # Rate limiting
│       └── urls.py        # URL configurations
├── config/                # Project configuration
│   ├── app_settings/      # App-specific settings
│   ├── __init__.py
│   ├── base.py           # Base settings
│   ├── local.py          # Local development settings
│   └── production.py     # Production settings
├── djkickstart/           # Project root (renamed from your project)
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py       # Main settings file
│   ├── urls.py          # Root URL configuration
│   └── wsgi.py
├── project_docs/         # Project documentation
├── .env_example         # Example environment variables
├── manage.py            # Django management script
└── requirements.txt     # Project dependencies
```

## Key Files and Their Purposes

### Core Application (`apps/core/`)

- **middlewares.py**: Contains custom middleware for request/response processing
- **throttles.py**: Rate limiting and throttling configurations
- **api/helper.py**: Common API utilities and helpers
- **urls.py**: API endpoint configurations

### Configuration (`config/`)

- **base.py**: Shared settings across all environments
- **local.py**: Development-specific settings
- **production.py**: Production-specific settings
- **app_settings/**: Application-specific settings

### Project Root (`djkickstart/`)

- **settings.py**: Main settings file that imports from config
- **urls.py**: Root URL configuration
- **wsgi.py/asgi.py**: WSGI/ASGI configuration

## Naming Conventions

- **Python files**: Use snake_case (e.g., `custom_middleware.py`)
- **Classes**: Use PascalCase (e.g., `CustomMiddleware`)
- **Functions/Methods**: Use snake_case (e.g., `process_request`)
- **Variables**: Use snake_case (e.g., `user_profile`)
- **Constants**: Use UPPER_CASE (e.g., `MAX_RETRIES = 3`)

## Adding New Apps

1. Create a new directory in `apps/`
2. Run `python manage.py startapp <app_name> apps/<app_name>`
3. Add the app to `INSTALLED_APPS` in the appropriate settings file
4. Create necessary subdirectories (api/, migrations/, etc.)
5. Update `apps/__init__.py` if needed

## Best Practices

- Keep business logic out of views and models
- Use services.py for complex business logic
- Keep views thin and focused
- Write tests for all new functionality
- Document public APIs and complex logic
- Follow Django's design philosophies
