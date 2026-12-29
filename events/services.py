from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from registrations.models import Registration
from .models import Event


@transaction.atomic
def update_event(*, event_id, organizer, form_data):
    event = Event.objects.select_for_update().get(
        id=event_id,
        organizer=organizer,
    )

    confirmed_count = Registration.objects.filter(
        event=event,
        status=Registration.Status.CONFIRMED,
    ).count()

    new_capacity = form_data["capacity"]

    if new_capacity < confirmed_count:
        raise ValidationError(
            "Capacity cannot be lower than the "
            f"current number of confirmed participants ({confirmed_count})."
        )

    for field in [
        "title",
        "description",
        "category",
        "start_datetime",
        "end_datetime",
        "venue",
        "capacity",
    ]:
        setattr(event, field, form_data[field])

    event.save()

    available_slots = new_capacity - confirmed_count

    if available_slots > 0:
        waiting_registrations = (
            Registration.objects.select_for_update()
            .filter(
                event=event,
                status=Registration.Status.WAITLISTED,
            )
            .order_by("created_at", "id")[:available_slots]
        )

        for registration in waiting_registrations:
            registration.status = Registration.Status.CONFIRMED
            registration.save(update_fields=["status", "updated_at"])

    return event


@transaction.atomic
def cancel_event(*, event_id, organizer):
    event = Event.objects.select_for_update().get(
        id=event_id,
        organizer=organizer,
    )

    now = timezone.now()

    if event.status != Event.Status.CANCELLED:
        event.status = Event.Status.CANCELLED
        event.save(update_fields=["status", "updated_at"])

    Registration.objects.filter(
        event=event,
        status__in=[
            Registration.Status.CONFIRMED,
            Registration.Status.WAITLISTED,
        ],
    ).update(
        status=Registration.Status.CANCELLED,
        cancelled_by=Registration.CancellationActor.ORGANIZER,
        cancelled_at=now,
        updated_at=now,
    )

    return event
