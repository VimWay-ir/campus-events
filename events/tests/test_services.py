from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from events.models import Event
from events.services import cancel_event
from registrations.models import Registration


class CancelEventServiceTests(TestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username="organizer_test",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.student_1 = User.objects.create_user(
            username="student_1",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        self.student_2 = User.objects.create_user(
            username="student_2",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        now = timezone.now()

        self.event = Event.objects.create(
            organizer=self.organizer,
            title="Test Workshop",
            description="Test event description.",
            category=Event.Category.WORKSHOP,
            start_datetime=now + timedelta(days=5),
            end_datetime=now + timedelta(days=5, hours=2),
            venue="Engineering Faculty",
            capacity=1,
        )

        self.confirmed_registration = Registration.objects.create(
            student=self.student_1,
            event=self.event,
            status=Registration.Status.CONFIRMED,
        )

        self.waitlisted_registration = Registration.objects.create(
            student=self.student_2,
            event=self.event,
            status=Registration.Status.WAITLISTED,
        )

    def test_cancel_event_cancels_active_registrations(self):
        cancel_event(
            event_id=self.event.id,
            organizer=self.organizer,
        )

        self.event.refresh_from_db()
        self.confirmed_registration.refresh_from_db()
        self.waitlisted_registration.refresh_from_db()

        self.assertEqual(
            self.event.status,
            Event.Status.CANCELLED,
        )

        for registration in [
            self.confirmed_registration,
            self.waitlisted_registration,
        ]:
            self.assertEqual(
                registration.status,
                Registration.Status.CANCELLED,
            )

            self.assertEqual(
                registration.cancelled_by,
                Registration.CancellationActor.ORGANIZER,
            )

            self.assertIsNotNone(registration.cancelled_at)

    def test_cancel_event_preserves_registration_history(self):
        original_count = Registration.objects.filter(event=self.event).count()

        original_registration_ids = list(
            Registration.objects.filter(event=self.event).values_list("id", flat=True)
        )

        cancel_event(
            event_id=self.event.id,
            organizer=self.organizer,
        )

        registrations = Registration.objects.filter(event=self.event)

        self.assertEqual(
            registrations.count(),
            original_count,
        )

        self.assertCountEqual(
            registrations.values_list("id", flat=True),
            original_registration_ids,
        )

        for registration in registrations:
            self.assertEqual(
                registration.status,
                Registration.Status.CANCELLED,
            )

            self.assertEqual(
                registration.cancelled_by,
                Registration.CancellationActor.ORGANIZER,
            )

            self.assertIsNotNone(registration.cancelled_at)
