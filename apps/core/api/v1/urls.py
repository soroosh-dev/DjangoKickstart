from django.urls import path, include
from .views import TimeView

urlpatterns = [
    path('server_time/', TimeView.as_view(), name='server-time'),
]