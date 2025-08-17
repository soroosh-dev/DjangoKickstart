# API Development Guide

This guide covers how to develop RESTful APIs using the Django boilerplate.

## API Structure

```
api/
├── v1/                     # API version 1
│   ├── __init__.py
│   ├── urls.py            # Version 1 URL patterns
│   ├── serializers/        # DRF serializers
│   ├── permissions/        # Custom permissions
│   └── viewsets/           # ViewSets for API endpoints
└── urls.py                # Root API URL configuration
```

## Creating a New API Endpoint

### 1. Create a Serializer

```python
# apps/yourapp/api/v1/serializers/yourmodel_serializer.py
from rest_framework import serializers
from apps.yourapp.models import YourModel

class YourModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = YourModel
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
```

### 2. Create a ViewSet

```python
# apps/yourapp/api/v1/viewsets/yourmodel_viewset.py
from rest_framework import viewsets
from apps.yourapp.models import YourModel
from .serializers import YourModelSerializer

class YourModelViewSet(viewsets.ModelViewSet):
    queryset = YourModel.objects.all()
    serializer_class = YourModelSerializer
    permission_classes = [IsAuthenticated]  # Add appropriate permissions
```

### 3. Register the ViewSet in URLs

```python
# apps/yourapp/api/v1/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .viewsets import YourModelViewSet

router = DefaultRouter()
router.register(r'yourmodels', YourModelViewSet, basename='yourmodel')

urlpatterns = [
    path('', include(router.urls)),
]
```

### 4. Include in Main API URLs

```python
# apps/core/api/urls.py
from django.urls import path, include

urlpatterns = [
    path('v1/', include('apps.yourapp.api.v1.urls')),
]
```

## Response Format

The API follows a standard response format:

```json
{
    "status": "success",
    "data": {
        // Your data here
    },
    "message": "Operation completed successfully"
}
```

## Error Handling

Standard error responses include:

```json
// 400 Bad Request
{
    "status": "error",
    "code": "validation_error",
    "message": "Invalid input data",
    "errors": [
        {
            "field": "email",
            "message": "This field is required."
        }
    ]
}

// 404 Not Found
{
    "status": "error",
    "code": "not_found",
    "message": "Resource not found"
}

// 500 Internal Server Error
{
    "status": "error",
    "code": "server_error",
    "message": "An unexpected error occurred"
}
```

## Authentication

The API supports multiple authentication methods:

### 1. Token Authentication

```python
# config/app_settings/rest_framework.py
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
}
```

### 2. JWT Authentication (Optional)

```python
# config/app_settings/rest_framework.py
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
}
```

## Rate Limiting

Rate limiting is configured in `apps/core/throttles.py`:

```python
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle

class BurstRateThrottle(UserRateThrottle):
    scope = 'burst'

class SustainedRateThrottle(UserRateThrottle):
    scope = 'sustained'
```

Apply throttling in your ViewSets:

```python
class YourModelViewSet(viewsets.ModelViewSet):
    throttle_classes = [BurstRateThrottle, SustainedRateThrottle]
    # ...
```

## Testing API Endpoints

Example test case:

```python
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

class YourModelAPITestCase(APITestCase):
    def setUp(self):
        self.url = reverse('yourmodel-list')
        self.test_data = {'field': 'value'}
    
    def test_create_model(self):
        response = self.client.post(self.url, self.test_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(YourModel.objects.count(), 1)
        self.assertEqual(YourModel.objects.get().field, 'value')
```

## Documentation

Not implemented yet.
Should be implemented in accordance to this document.

### 1. API Schema

Access the API schema at `/api/schema/` (requires `drf-spectacular`).

### 2. Interactive Documentation

Access the interactive API documentation at `/api/docs/`.

## Best Practices

1. Use ViewSets for CRUD operations
2. Keep business logic in services.py
3. Use serializers for validation
4. Implement proper error handling
5. Write tests for all endpoints
6. Document all endpoints
7. Use appropriate HTTP methods and status codes
8. Implement proper authentication and authorization
9. Use pagination for list endpoints
10. Implement filtering, searching, and sorting
