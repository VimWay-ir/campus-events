from django.db.models import (
    Case,
    Count,
    IntegerField,
    OuterRef,
    Q,
    Subquery,
    Value,
    When,
)

from .models import Registration


def get_event_participants(*, event):
    registrations = (
        Registration.objects.filter(event=event)
        .select_related("student")
        .order_by("created_at", "id")
    )

    confirmed = registrations.filter(status=Registration.Status.CONFIRMED)

    waitlisted = registrations.filter(status=Registration.Status.WAITLISTED)

    return {
        "confirmed": confirmed,
        "waitlisted": waitlisted,
        "confirmed_count": confirmed.count(),
        "waitlisted_count": waitlisted.count(),
    }


def get_student_registrations(*, student):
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

    return (
        Registration.objects.filter(student=student)
        .select_related("event", "event__organizer")
        .annotate(
            waitlist_position=Case(
                When(
                    status=Registration.Status.WAITLISTED,
                    then=Subquery(waitlist_position_query),
                ),
                default=Value(None),
                output_field=IntegerField(),
            )
        )
        .order_by("-created_at", "-id")
    )


def get_student_event_status(*, event, student):
    confirmed_count = Registration.objects.filter(
        event=event,
        status=Registration.Status.CONFIRMED,
    ).count()

    registration = Registration.objects.filter(
        event=event,
        student=student,
        status__in=[
            Registration.Status.CONFIRMED,
            Registration.Status.WAITLISTED,
        ],
    ).first()

    waitlist_position = None

    if registration and registration.status == Registration.Status.WAITLISTED:
        waitlist_position = (
            Registration.objects.filter(
                event=event,
                status=Registration.Status.WAITLISTED,
            )
            .filter(
                Q(created_at__lt=registration.created_at)
                | Q(
                    created_at=registration.created_at,
                    id__lte=registration.id,
                )
            )
            .count()
        )

    return {
        "registration": registration,
        "confirmed_count": confirmed_count,
        "remaining_capacity": max(event.capacity - confirmed_count, 0),
        "waitlist_position": waitlist_position,
    }
