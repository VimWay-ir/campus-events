from django.conf import settings
from django.db import models
from django.db.models import Q


class Registration(models.Model):

    class Status(models.TextChoices):
        CONFIRMED = "CONFIRMED", "Confirmed"
        WAITLISTED = "WAITLISTED", "Waitlisted"
        CANCELLED = "CANCELLED", "Cancelled"

    class CancellationActor(models.TextChoices):
        STUDENT = "STUDENT", "Student"
        ORGANIZER = "ORGANIZER", "Organizer"
        ADMIN = "ADMIN", "Admin"

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="event_registrations",
    )

    event = models.ForeignKey(
        "events.Event",
        on_delete=models.PROTECT,
        related_name="registrations",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CONFIRMED,
        db_index=True,
    )

    cancelled_by = models.CharField(
        max_length=20,
        choices=CancellationActor.choices,
        null=True,
        blank=True,
    )

    cancelled_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["created_at", "id"]

        constraints = [
            models.UniqueConstraint(
                fields=["student", "event"],
                condition=Q(status__in=["CONFIRMED", "WAITLISTED"]),
                name="uniq_active_student_event",
            ),
        ]

        indexes = [
            models.Index(
                fields=["event", "status", "created_at"],
                name="reg_event_status_created_idx",
            ),
            models.Index(
                fields=["student", "status"],
                name="reg_student_status_idx",
            ),
        ]

    def __str__(self):
        return f"{self.student} - {self.event} ({self.status})"
