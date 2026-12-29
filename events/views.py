from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.http import require_POST

from accounts.decorators import role_required
from accounts.models import User

from registrations.models import Registration
from registrations.selectors import (
    get_event_participants,
    get_student_event_status,
)

from .forms import EventForm
from .models import Event
from .selectors import (
    get_public_upcoming_events,
    get_organizer_events,
)
from .services import cancel_event


@login_required
def event_list(request):
    search_query = request.GET.get("search", "").strip()
    category = request.GET.get("category", "").strip()

    valid_categories = {value for value, label in Event.Category.choices}

    if category not in valid_categories:
        category = ""

    events = get_public_upcoming_events(
        search_query=search_query,
        category=category,
    )

    event_data = []

    for event in events:
        participants = get_event_participants(event=event)

        item = {
            "event": event,
            "confirmed_count": participants["confirmed_count"],
            "remaining_capacity": max(
                event.capacity - participants["confirmed_count"],
                0,
            ),
        }

        if request.user.is_superuser or request.user.role == User.Role.STUDENT:
            item.update(
                get_student_event_status(
                    event=event,
                    student=request.user,
                )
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
    if request.method == "POST":
        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(),
                id=event_id,
                organizer=request.user,
            )

            form = EventForm(
                request.POST,
                instance=event,
            )

            if form.is_valid():
                confirmed_count = Registration.objects.filter(
                    event=event,
                    status=Registration.Status.CONFIRMED,
                ).count()

                new_capacity = form.cleaned_data["capacity"]

                if new_capacity < confirmed_count:
                    form.add_error(
                        "capacity",
                        (
                            "Capacity cannot be lower than the "
                            f"current number of confirmed participants "
                            f"({confirmed_count})."
                        ),
                    )
                else:
                    form.save()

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
                            registration.save(
                                update_fields=[
                                    "status",
                                    "updated_at",
                                ]
                            )

                    return redirect("organizer_event_list")

    else:
        event = get_object_or_404(
            Event,
            id=event_id,
            organizer=request.user,
        )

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
