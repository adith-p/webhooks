from django.db import transaction
from rest_framework.exceptions import ValidationError, NotFound

from .models import User, UserAPIKey


class UserServices:
    @staticmethod
    def does_email_exists(email):
        return User.objects.filter(email=email).exists()

    @staticmethod
    def get_user_by_id(user_id):
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            raise ValidationError(detail="User does not exist")

    @staticmethod
    @transaction.atomic
    def create_user(validated_data):
        try:
            if not UserServices.does_email_exists(validated_data["email"]):
                user = User.objects.create_user(
                    username=validated_data["username"],
                    email=validated_data["email"],
                    password=validated_data["password"],
                )
                return user
            else:
                raise ValidationError(detail="Email already exists")
        except Exception:
            pass

    @staticmethod
    def get_api_key(key):
        try:
            return UserAPIKey.objects.get(key=key)
        except UserAPIKey.DoesNotExist:
            raise ValidationError(detail="Invalid API key")


class APIKeyServices:
    @staticmethod
    def create_api_key(user):
        api_key = UserAPIKey.objects.create(user=user)
        return api_key.key
