from django.utils import timezone

from .models import Event


def get_public_upcoming_events(*, search_query="", category=""):
    """
    Return active upcoming events for public listing.

    Supports optional title search and category filtering.
    """

    events = Event.objects.filter(
        status=Event.Status.ACTIVE,
        start_datetime__gt=timezone.now(),
    )

    if search_query:
        events = events.filter(title__icontains=search_query.strip())

    if category:
        events = events.filter(category=category)

    return events.order_by("start_datetime", "id")


def get_organizer_events(*, organizer):
    """
    Return all events created by the given organizer.
    """
    return Event.objects.filter(
        organizer=organizer,
    ).order_by("-created_at", "-id")
