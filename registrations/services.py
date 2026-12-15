from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from events.models import Event
from .models import Registration


@transaction.atomic
def register_for_event(*, event_id, student):

    event = Event.objects.select_for_update().get(
        id=event_id,
    )

    if event.status != Event.Status.ACTIVE:
        raise ValidationError("This event is not available for registration.")

    if timezone.now() >= event.start_datetime:
        raise ValidationError("Registration is closed because the event has started.")

    existing_registration = Registration.objects.filter(
        event=event,
        student=student,
        status__in=[
            Registration.Status.CONFIRMED,
            Registration.Status.WAITLISTED,
        ],
    ).exists()

    if existing_registration:
        raise ValidationError("You are already registered for this event.")

    confirmed_count = Registration.objects.filter(
        event=event,
        status=Registration.Status.CONFIRMED,
    ).count()

    if confirmed_count < event.capacity:
        status = Registration.Status.CONFIRMED
    else:
        status = Registration.Status.WAITLISTED

    registration = Registration.objects.create(
        event=event,
        student=student,
        status=status,
    )

    return registration


@transaction.atomic
def cancel_registration(*, registration_id, student):

    # Find the event associated with this registration.
    registration_info = (
        Registration.objects.filter(
            id=registration_id,
            student=student,
        )
        .values("event_id")
        .first()
    )

    if registration_info is None:
        raise ValidationError("Registration not found.")

    # Lock the event first to keep a consistent locking order.
    event = Event.objects.select_for_update().get(
        id=registration_info["event_id"],
    )

    # Lock the registration.
    registration = Registration.objects.select_for_update().get(
        id=registration_id,
        event=event,
        student=student,
    )

    if timezone.now() >= event.start_datetime:
        raise ValidationError("Cancellation is closed because the event has started.")

    if registration.status == Registration.Status.CANCELLED:
        raise ValidationError("This registration has already been cancelled.")

    was_confirmed = registration.status == Registration.Status.CONFIRMED

    registration.status = Registration.Status.CANCELLED
    registration.cancelled_by = Registration.CancellationActor.STUDENT
    registration.cancelled_at = timezone.now()

    registration.save(
        update_fields=[
            "status",
            "cancelled_by",
            "cancelled_at",
            "updated_at",
        ]
    )

    promoted_registration = None

    # Promote the first student in the waiting list.
    if was_confirmed:

        promoted_registration = (
            Registration.objects.select_for_update()
            .filter(
                event=event,
                status=Registration.Status.WAITLISTED,
            )
            .order_by("created_at", "id")
            .first()
        )

        if promoted_registration:
            promoted_registration.status = Registration.Status.CONFIRMED
            promoted_registration.save(update_fields=["status", "updated_at"])

    return registration, promoted_registration
