
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.models import User
from accounts.decorators import role_required
from events.models import Event

from .models import Registration
from .services import register_for_event, cancel_registration
from .selectors import get_student_registrations


@role_required(User.Role.STUDENT)
def my_registrations(request):
    registrations = get_student_registrations(
        student=request.user,
    )

    return render(
        request,
        "registrations/my_registrations.html",
        {
            "registrations": registrations,
        },
    )


@role_required(User.Role.STUDENT)
@require_POST
def register_event(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
    )

    try:
        registration = register_for_event(
            event_id=event.id,
            student=request.user,
        )

        if registration.status == Registration.Status.CONFIRMED:
            messages.success(
                request,
                "You have successfully registered for this event.",
            )
        else:
            messages.info(
                request,
                "The event is full. You have been added to the waiting list.",
            )

    except ValidationError as error:
        messages.error(request, error.messages[0])

    return redirect("event_list")


@role_required(User.Role.STUDENT)
@require_POST
def cancel_event_registration(request, registration_id):
    try:
        cancel_registration(
            registration_id=registration_id,
            student=request.user,
        )

        messages.success(
            request,
            "Your registration has been cancelled successfully.",
        )

    except ValidationError as error:
        messages.error(request, error.messages[0])

    return redirect("my_registrations")
