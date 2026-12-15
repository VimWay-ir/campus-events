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
    return (
        Registration.objects.filter(student=student)
        .select_related("event", "event__organizer")
        .order_by("-created_at", "-id")
    )
