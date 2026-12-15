from django.db import transaction
from django.utils import timezone

from registrations.models import Registration
from .models import Event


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
