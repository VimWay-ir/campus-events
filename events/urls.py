from django.urls import path
from . import views

urlpatterns = [
    path("", views.event_list, name="event_list"),
    path("<int:event_id>/", views.event_detail, name="event_detail"),
    path("create/", views.event_create, name="event_create"),
    path(
        "manage/",
        views.organizer_event_list,
        name="organizer_event_list",
    ),
    path(
        "manage/<int:event_id>/edit/",
        views.event_update,
        name="event_update",
    ),
    path(
        "manage/<int:event_id>/cancel/",
        views.event_cancel,
        name="event_cancel",
    ),
    path(
        "manage/<int:event_id>/participants/",
        views.event_participants,
        name="event_participants",
    ),
]
