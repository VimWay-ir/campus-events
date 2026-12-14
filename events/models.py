from django.conf import settings
from django.db import models
from django.db.models import F, Q


class Event(models.Model):

    class Category(models.TextChoices):
        WORKSHOP = "WORKSHOP", "Workshop"
        SEMINAR = "SEMINAR", "Seminar"
        COMPETITION = "COMPETITION", "Competition"
        SCIENTIFIC_VISIT = "SCIENTIFIC_VISIT", "Scientific Visit"
        OTHER = "OTHER", "Other"

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        CANCELLED = "CANCELLED", "Cancelled"

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="organized_events",
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    category = models.CharField(
        max_length=30,
        choices=Category.choices,
        default=Category.OTHER,
        db_index=True,
    )

    start_datetime = models.DateTimeField()

    end_datetime = models.DateTimeField()

    venue = models.CharField(max_length=255)

    capacity = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
        db_index=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["start_datetime", "id"]

        constraints = [
            models.CheckConstraint(
                condition=Q(capacity__gt=0),
                name="event_capacity_positive",
            ),
            models.CheckConstraint(
                condition=Q(end_datetime__gt=F("start_datetime")),
                name="event_end_after_start",
            ),
        ]

        indexes = [
            models.Index(
                fields=["status", "start_datetime"],
                name="event_status_start_idx",
            ),
            models.Index(
                fields=["category", "start_datetime"],
                name="event_category_start_idx",
            ),
        ]

    def __str__(self):
        return self.title
