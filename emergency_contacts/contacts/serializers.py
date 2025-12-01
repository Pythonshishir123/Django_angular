from rest_framework import serializers
from .models import EmergencyContact, EventType, NotificationGroup

class EmergencyContactSerializer(serializers.ModelSerializer):
    event_types = serializers.SlugRelatedField(
        many=True,
        slug_field='name',
        queryset=EventType.objects.all()
    )
    notification_groups = serializers.SlugRelatedField(
        many=True,
        slug_field='name',
        queryset=NotificationGroup.objects.all(),
        required=False
    )

    class Meta:
        model = EmergencyContact
        fields = '__all__'

    def validate_event_types(self, value):
        # Value is list of EventType instances (from slugs)
        allowed_names = {'SOS', '911', 'Timer', 'Safe Walk'}
        provided_names = {et.name for et in value}
        if not provided_names.issubset(allowed_names):
            raise serializers.ValidationError("Invalid event types. Allowed: SOS, 911, Timer, Safe Walk")
        return value

    def validate(self, data):
        # Handle notification groups
        event_notification = data.get('event_notification', self.instance.event_notification if self.instance else 'all')
        notification_groups = data.get('notification_groups', [])

        if event_notification == 'groups':
            if not notification_groups:
                raise serializers.ValidationError({"notification_groups": "Required when selecting 'Select Notification Groups'"})
        else:
            data['notification_groups'] = []  # Clear if not 'groups'

        return data

    def create(self, validated_data):
        # Handle creation of notification groups if new
        notification_groups_data = validated_data.pop('notification_groups', [])
        event_types_data = validated_data.pop('event_types', [])

        contact = EmergencyContact.objects.create(**validated_data)

        # Set event types
        contact.event_types.set(event_types_data)

        # Set notification groups (get_or_create)
        groups = []
        for group_name in [g.name for g in notification_groups_data]:  # Since they are instances, but to handle potential new
            group, _ = NotificationGroup.objects.get_or_create(name=group_name)
            groups.append(group)
        contact.notification_groups.set(groups)

        return contact

    def update(self, instance, validated_data):
        # Similar handling for update
        notification_groups_data = validated_data.pop('notification_groups', None)
        event_types_data = validated_data.pop('event_types', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if event_types_data is not None:
            instance.event_types.set(event_types_data)

        if notification_groups_data is not None:
            groups = []
            for group_name in [g.name for g in notification_groups_data]:
                group, _ = NotificationGroup.objects.get_or_create(name=group_name)
                groups.append(group)
            instance.notification_groups.set(groups)

        instance.save()
        return instance
    

# Existing imports and EmergencyContactSerializer remain the same

class EventTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventType
        fields = '__all__'

class NotificationGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotificationGroup
        fields = '__all__'


from rest_framework import viewsets
from .models import EmergencyContact, EventType, NotificationGroup
from .serializers import EmergencyContactSerializer, EventTypeSerializer, NotificationGroupSerializer

class EmergencyContactViewSet(viewsets.ModelViewSet):
    queryset = EmergencyContact.objects.all().order_by('-created_at')
    serializer_class = EmergencyContactSerializer

class EventTypeViewSet(viewsets.ReadOnlyModelViewSet):  # Read-only for fixed types
    queryset = EventType.objects.all()
    serializer_class = EventTypeSerializer

class NotificationGroupViewSet(viewsets.ModelViewSet):
    queryset = NotificationGroup.objects.all().order_by('name')
    serializer_class = NotificationGroupSerializer