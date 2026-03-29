import uuid

from django.db import models

from identity.models import UserObjectModel

# Create your models here.


class Event(UserObjectModel):
    event_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    event_code = models.CharField(max_length=255)
    event_url = models.URLField()

    unique_together = ("user_id", "event_code")

    def __str__(self):
        return f"{self.event_code} - {self.event_url}"
