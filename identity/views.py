from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from engine.utils import APIErrorResponse

from .models import User, UserAPIKey
from .serializers import UserOnboardingSerializer
from .services import APIKeyServices, UserServices

# Create your views here.


class UserOnboardingView(APIView):
    # This view will be responsible for onboarding a user, which includes creating a user and generating an API key for them.

    def post(self, request):
        serializer = UserOnboardingSerializer(data=request.data)
        try:
            if serializer.is_valid():
                user_service = UserServices()
                user_service.create_user(serializer.validated_data)

                return Response(
                    {
                        "message": "User created successfully.",
                    },
                    status=status.HTTP_201_CREATED,
                )
            return APIErrorResponse(
                status_code=400,
                message=serializer.errors,
            )
        except ValidationError as e:
            return APIErrorResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                message=e.detail,
            )
        except Exception as e:
            return APIErrorResponse(
                status_code=500,
                message=str(e),
            )


class CreateAPIKeyView(APIView):
    def post(self, request):
        user_id = request.auth.get("user_id")
        try:
            user_service = UserServices()
            user = user_service.get_user_by_id(user_id)

            api_key_service = APIKeyServices()
            api_key = api_key_service.create_api_key(user)

            return Response(
                {
                    "message": "API key created successfully.",
                    "api_key": api_key,
                },
                status=status.HTTP_201_CREATED,
            )
        except ValidationError as e:
            return APIErrorResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                message=e.detail,
            )
        except Exception as e:
            return APIErrorResponse(
                status_code=500,
                message=str(e),
            )
