from django.http import HttpResponse
from django.urls import path

from identity.views import CreateAPIKeyView, UserOnboardingView

from .views import EventView

urlpatterns = [
    path("health/", lambda request: HttpResponse("OK")),
    path("/v1/events/", EventView.as_view(), name="list-events"),
    path("/v1/events/create/", EventView.as_view(), name="create-event"),
    path("/v1/user/onboarding/", UserOnboardingView.as_view(), name="user-onboarding"),
    path("/v1/user/create-api-key/", CreateAPIKeyView.as_view(), name="create-api-key"),
]
