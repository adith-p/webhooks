from django.db import transaction

from .models import Event


class EventServices:
    """Service class for Event model"""

    @staticmethod
    @transaction.atomic
    def create_event(user_id, validated_data):
        try:
            event = Event.objects.create(
                user_id=user_id,
                event_code=validated_data["event_code"],
                event_url=validated_data["event_url"],
            )
            return event

        except Exception:
            pass

    @staticmethod
    def does_event_code_exists(user_id, event_code):
        return Event.objects.filter(user_id=user_id, event_code=event_code).exists()

    @staticmethod
    def get_all_events_for_user(user_id):
        return Event.objects.filter(user_id=user_id)
