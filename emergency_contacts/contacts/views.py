from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import EmergencyContact
from .serializers import EmergencyContactSerializer

class EmergencyContactViewSet(viewsets.ModelViewSet):
    queryset = EmergencyContact.objects.all().order_by('-created_at')  # Latest first
    serializer_class = EmergencyContactSerializer
    # Pagination is handled globally in settings


from rest_framework import viewsets
from .models import EmergencyContact, EventType, NotificationGroup
from .serializers import EmergencyContactSerializer, EventTypeSerializer, NotificationGroupSerializer

class EmergencyContactViewSet(viewsets.ModelViewSet):
    queryset = EmergencyContact.objects.all().order_by('-created_at')
    serializer_class = EmergencyContactSerializer

class EventTypeViewSet(viewsets.ReadOnlyModelViewSet):  # Read-only for fixed types
    queryset = EventType.objects.all()
    serializer_class = EventTypeSerializer
    pagination_class = None

class NotificationGroupViewSet(viewsets.ModelViewSet):
    queryset = NotificationGroup.objects.all().order_by('name')
    serializer_class = NotificationGroupSerializer