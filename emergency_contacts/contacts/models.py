from django.db import models

class EventType(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class NotificationGroup(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class EmergencyContact(models.Model):
    EVENT_NOTIFICATION_CHOICES = [
        ('all', 'All Organizational App Users'),
        ('groups', 'Select Notification Groups'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    country_code = models.CharField(max_length=5, default='+1')
    mobile_number = models.CharField(max_length=20)
    event_notification = models.CharField(
        max_length=6,
        choices=EVENT_NOTIFICATION_CHOICES,
        default='all'
    )
    event_types = models.ManyToManyField(EventType, related_name='contacts')
    notification_groups = models.ManyToManyField(NotificationGroup, related_name='contacts', blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"