from django.urls import path
from . import views

urlpatterns = [
    path(
        "events/<int:event_id>/register/",
        views.register_event,
        name="register_event",
    ),
    path(
        "registrations/<int:registration_id>/cancel/",
        views.cancel_event_registration,
        name="cancel_event_registration",
    ),
    path(
        "my/",
        views.my_registrations,
        name="my_registrations",
    ),
]
