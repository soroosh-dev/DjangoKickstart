from django.utils import timezone
from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView

class TimeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        return Response({
            "current_datetime": now,
            "current_timestamp": int(now.timestamp())
            }, status=status.HTTP_200_OK)
