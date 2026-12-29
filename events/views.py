from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.http import require_POST

from accounts.decorators import role_required
from accounts.models import User

from registrations.selectors import get_event_participants

from .forms import EventForm
from .models import Event
from .selectors import (
    get_public_upcoming_events,
    get_organizer_events,
)
from .services import cancel_event, update_event


@login_required
def event_list(request):
    search_query = request.GET.get("search", "").strip()
    category = request.GET.get("category", "").strip()

    valid_categories = {value for value, label in Event.Category.choices}

    if category not in valid_categories:
        category = ""

    needs_student_data = (
        request.user.is_superuser or request.user.role == User.Role.STUDENT
    )

    events = get_public_upcoming_events(
        search_query=search_query,
        category=category,
        student=request.user if needs_student_data else None,
    )

    event_data = []

    for event in events:
        confirmed_count = event.confirmed_count

        item = {
            "event": event,
            "confirmed_count": confirmed_count,
            "remaining_capacity": max(
                event.capacity - confirmed_count,
                0,
            ),
        }

        if needs_student_data:
            student_registrations = event.current_student_registrations

            registration = student_registrations[0] if student_registrations else None

            item.update(
                {
                    "registration": registration,
                    "waitlist_position": (
                        registration.waitlist_position if registration else None
                    ),
                }
            )

        event_data.append(item)

    context = {
        "events": events,
        "event_data": event_data,
        "search_query": search_query,
        "selected_category": category,
        "categories": Event.Category.choices,
    }

    return render(
        request,
        "events/event_list.html",
        context,
    )


@login_required
def event_detail(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        status=Event.Status.ACTIVE,
    )

    participants = get_event_participants(event=event)

    context = {
        "event": event,
        "confirmed_count": participants["confirmed_count"],
        "waitlisted_count": participants["waitlisted_count"],
        "remaining_capacity": max(
            event.capacity - participants["confirmed_count"],
            0,
        ),
    }

    if request.user.is_superuser or request.user.role == User.Role.STUDENT:
        from registrations.selectors import get_student_event_status

        context.update(
            get_student_event_status(
                event=event,
                student=request.user,
            )
        )

    return render(
        request,
        "events/event_detail.html",
        context,
    )


@role_required(User.Role.ORGANIZER)
def event_create(request):
    if request.method == "POST":
        form = EventForm(request.POST)

        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()

            return redirect("event_list")
    else:
        form = EventForm()

    return render(
        request,
        "events/event_form.html",
        {"form": form},
    )


@role_required(User.Role.ORGANIZER)
def organizer_event_list(request):
    events = get_organizer_events(
        organizer=request.user,
    )

    return render(
        request,
        "events/organizer_event_list.html",
        {"events": events},
    )


@role_required(User.Role.ORGANIZER)
def event_update(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        organizer=request.user,
    )

    if request.method == "POST":
        form = EventForm(
            request.POST,
            instance=event,
        )

        if form.is_valid():
            try:
                update_event(
                    event_id=event.id,
                    organizer=request.user,
                    form_data=form.cleaned_data,
                )
            except ValidationError as error:
                form.add_error("capacity", error)
            else:
                return redirect("organizer_event_list")

    else:
        form = EventForm(instance=event)

    return render(
        request,
        "events/event_form.html",
        {
            "form": form,
            "event": event,
        },
    )


@role_required(User.Role.ORGANIZER)
@require_POST
def event_cancel(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        organizer=request.user,
    )

    cancel_event(
        event_id=event.id,
        organizer=request.user,
    )

    return redirect("organizer_event_list")


@role_required(User.Role.ORGANIZER)
def event_participants(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        organizer=request.user,
    )

    participants = get_event_participants(
        event=event,
    )

    context = {
        "event": event,
        **participants,
    }

    return render(
        request,
        "events/event_participants.html",
        context,
    )
