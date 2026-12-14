from django.contrib import admin

from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "event",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "created_at",
    )

    search_fields = (
        "student__username",
        "student__email",
        "event__title",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )
