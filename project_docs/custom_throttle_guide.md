# CustomScopedThrottle Guide

## Overview

`CustomScopedThrottle` is a custom throttle class that extends Django REST Framework's `SimpleRateThrottle`. It provides method-specific rate limiting capabilities for your API endpoints, allowing you to define different rate limits for different HTTP methods (GET, POST, etc.) on the same endpoint.

## Features

- Per-method rate limiting (e.g., different limits for GET and POST)
- Support for both authenticated and anonymous users
- Easy configuration through Django REST Framework's settings
- Scoped rate limiting based on view classes

## Setup

### 1. Add THROTTLE_RATES to your settings

Add the following to your Django settings file (usually `settings.py`):

```python
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'apps.core.throttles.CustomScopedThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        # Format: 'scope': 'number_of_requests/duration'
        'example_scope': '100/day',
        'example_scope_GET': '200/day',
        'example_scope_POST': '50/day',
    }
}
```

### 2. Apply Throttle to Views

#### Class-Based Views

```python
from rest_framework.views import APIView

class ExampleView(APIView):
    # Required: Define the throttle scope
    throttle_scope = 'example_scope'
    
    def get(self, request):
        # This will use 'example_scope_GET' if defined, otherwise 'example_scope'
        return Response({"message": "This is a GET request"})
    
    def post(self, request):
        # This will use 'example_scope_POST' if defined, otherwise 'example_scope'
        return Response({"message": "This is a POST request"})
```

#### Function-Based Views

```python
from rest_framework.decorators import api_view, throttle_classes
from apps.core.throttles import CustomScopedThrottle

@api_view(['GET', 'POST'])
@throttle_classes([CustomScopedThrottle])
def example_view(request):
    request.throttle_scope = 'example_scope'  # Set the scope
    
    if request.method == 'GET':
        return Response({"message": "This is a GET request"})
    elif request.method == 'POST':
        return Response({"message": "This is a POST request"})
```

## Rate String Format

The rate string follows the format `'number_of_requests/period'` where period can be:

- `s` - second
- `m` - minute
- `h` - hour
- `d` - day

Examples:

- `'100/day'` - 100 requests per day
- `'10/minute'` - 10 requests per minute
- `'1000/h'` - 1000 requests per hour

## How It Works

1. When a request comes in, the throttle checks if the view has a `throttle_scope` attribute.
2. If no scope is defined, the request is allowed without throttling.
3. The throttle combines the scope with the HTTP method (e.g., `example_scope_GET`) and looks for a matching rate in `THROTTLE_RATES`.
4. If a method-specific rate isn't found, it falls back to the base scope rate.
5. The throttle tracks requests in the cache and enforces the rate limit.

## Best Practices

1. Always define a default rate for each scope (e.g., `'example_scope'`).
2. Be specific with method-based rates when needed (e.g., `'example_scope_GET'`, `'example_scope_POST'`).
3. Consider different rate limits for authenticated vs. anonymous users by checking `request.user.is_authenticated` in a custom throttle class.
4. Test your rate limits thoroughly in development before deploying to production.

## Example Configuration

```python
# settings.py
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'apps.core.throttles.CustomScopedThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'public': '1000/day',
        'public_GET': '500/day',
        'public_POST': '100/day',
        'sensitive': '100/day',
        'sensitive_POST': '20/day',
    }
}

# views.py
class PublicAPI(APIView):
    throttle_scope = 'public'
    
    def get(self, request):
        # Uses 'public_GET' (500/day)
        return Response({"status": "public read"})
    
    def post(self, request):
        # Uses 'public_POST' (100/day)
        return Response({"status": "public write"})

class SensitiveAPI(APIView):
    throttle_scope = 'sensitive'
    
    def get(self, request):
        # Uses 'sensitive' (100/day)
        return Response({"status": "sensitive read"})
    
    def post(self, request):
        # Uses 'sensitive_POST' (20/day)
        return Response({"status": "sensitive write"})
```

## Error Responses

When a rate limit is exceeded, the client will receive a `429 Too Many Requests` response with the following format:

```json
{
    "detail": "Request was throttled. Expected available in XX seconds.",
    "available_in": 42
}
```

## Customization

You can extend `CustomScopedThrottle` to create your own throttle classes with custom behavior:

```python
class UserBasedThrottle(CustomScopedThrottle):
    def get_cache_key(self, request, view):
        if request.user.is_authenticated:
            # Different rate for premium users
            if request.user.is_premium:
                self.scope = f"{self.scope}_premium"
            return f"{self.scope}_{request.user.id}"
        return super().get_cache_key(request, view)
```

## Troubleshooting

- **Throttle not working**: Ensure `throttle_scope` is set on the view or in the request.
- **Incorrect rate limiting**: Check for typos in your `THROTTLE_RATES` keys.
- **Cache issues**: The throttle uses Django's cache framework. Make sure your cache is properly configured.
- **Scope not found**: You'll get an `ImproperlyConfigured` exception if a scope is used but not defined in `THROTTLE_RATES`.
