from django.db.models import (
    Count,
    OuterRef,
    Prefetch,
    Q,
    Subquery,
)
from django.utils import timezone

from registrations.models import Registration
from .models import Event


def get_public_upcoming_events(
    *,
    search_query="",
    category="",
    student=None,
):
    """
    Return active upcoming events with optimized participant counts.

    When a student is provided, also prefetch their active registrations
    and calculate their waitlist positions.
    """

    events = (
        Event.objects.filter(
            status=Event.Status.ACTIVE,
            start_datetime__gt=timezone.now(),
        )
        .select_related("organizer")
        .annotate(
            confirmed_count=Count(
                "registrations",
                filter=Q(registrations__status=Registration.Status.CONFIRMED),
            )
        )
    )

    if search_query:
        events = events.filter(title__icontains=search_query.strip())

    if category:
        events = events.filter(category=category)

    if student is not None:
        waitlist_position_query = (
            Registration.objects.filter(
                event_id=OuterRef("event_id"),
                status=Registration.Status.WAITLISTED,
            )
            .filter(
                Q(created_at__lt=OuterRef("created_at"))
                | Q(
                    created_at=OuterRef("created_at"),
                    id__lte=OuterRef("id"),
                )
            )
            .order_by()
            .values("event_id")
            .annotate(position=Count("id"))
            .values("position")[:1]
        )

        student_registrations = Registration.objects.filter(
            student=student,
            status__in=[
                Registration.Status.CONFIRMED,
                Registration.Status.WAITLISTED,
            ],
        ).annotate(waitlist_position=Subquery(waitlist_position_query))

        events = events.prefetch_related(
            Prefetch(
                "registrations",
                queryset=student_registrations,
                to_attr="current_student_registrations",
            )
        )

    return events.order_by("start_datetime", "id")


def get_organizer_events(*, organizer):
    """
    Return all events created by the given organizer.
    """
    return Event.objects.filter(
        organizer=organizer,
    ).order_by("-created_at", "-id")
