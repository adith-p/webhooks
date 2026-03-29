from django.contrib.auth.models import AbstractUser
from django.db import models
from rest_framework_api_key.crypto import KeyGenerator
from rest_framework_api_key.models import AbstractAPIKey, BaseAPIKeyManager

# Create your models here.


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class User(AbstractUser):
    pass


class UserObjectModel(TimeStampedModel):
    user_id = models.ForeignKey(to=User, on_delete=models.CASCADE)

    class Meta:
        abstract = True


class UserAPIKeyManager(BaseAPIKeyManager):
    key_generator = KeyGenerator(prefix_length=8, secret_key_length=32)

    def create_key(self, user, **kwargs):
        return super().create_key(user=user, **kwargs)


class UserAPIKey(AbstractAPIKey):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="user_api_keys",
    )
    objects = UserAPIKeyManager()
