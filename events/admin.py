from django.contrib import admin

from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "organizer",
        "start_datetime",
        "capacity",
        "status",
    )

    list_filter = (
        "category",
        "status",
        "start_datetime",
    )

    search_fields = (
        "title",
        "description",
        "venue",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )
