from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Event
from .serializers import EventSerializer
from .services import EventServices
from identity.services import UserServices
from .utils import APIErrorResponse

# Create your views here.


class AcceptEventView(APIView):
    def post(self, request):
        # Act as a gateway and accept the event, then scdule
        pass


class EventView(APIView):
    def post(self, request):
        # Create an event
        try:
            key = request.META["HTTP_AUTHORIZATION"].split()[1]
            key_obj = UserServices.get_api_key(key)
            event_service = EventServices
            serializer = EventSerializer(data=request.data)
            if serializer.is_valid():
                validated_data = serializer.validated_data
                if event_service.does_event_code_exists(
                    key_obj.user_id, validated_data["event_code"]
                ):
                    return APIErrorResponse(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        message="Event code already exists for the user.",
                    )
                event_service.create_event(key_obj.user_id, validated_data)
                return Response(
                    {
                        "message": "Event created successfully.",
                    },
                    status=status.HTTP_201_CREATED,
                )

            return APIErrorResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                message=serializer.errors,
            )
        except Exception as e:
            return APIErrorResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                message=str(e),
            )

    def get(self, request):
        # Get all events for a user

        user_id = request.auth.get("user_id")
        event_service = EventServices()
        events = event_service.get_all_events_for_user(user_id)
        serializer = EventSerializer(events, many=True)
        return Response(serializer.data, status=200)
