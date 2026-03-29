from rest_framework.serializers import ModelSerializer

from .models import Event


class EventSerializer(ModelSerializer):
    class Meta:
        model = Event
        read_only_fields = ("event_id",)
