from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from events.models import Event
from events.services import cancel_event, update_event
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


class UpdateEventServiceTests(TestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username="update_organizer",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.students = [
            User.objects.create_user(
                username=f"update_student_{i}",
                password="TestPass123!",
                role=User.Role.STUDENT,
            )
            for i in range(1, 5)
        ]

        now = timezone.now()

        self.event = Event.objects.create(
            organizer=self.organizer,
            title="Original Workshop",
            description="Original description.",
            category=Event.Category.WORKSHOP,
            start_datetime=now + timedelta(days=5),
            end_datetime=now + timedelta(days=5, hours=2),
            venue="Original Venue",
            capacity=1,
        )

        self.confirmed_registration = Registration.objects.create(
            student=self.students[0],
            event=self.event,
            status=Registration.Status.CONFIRMED,
        )

        self.waitlisted_registrations = []

        for student in self.students[1:]:
            registration = Registration.objects.create(
                student=student,
                event=self.event,
                status=Registration.Status.WAITLISTED,
            )
            self.waitlisted_registrations.append(registration)

        # Ensure deterministic FIFO ordering.
        base_time = timezone.now()

        for index, registration in enumerate(self.waitlisted_registrations):
            Registration.objects.filter(id=registration.id).update(
                created_at=base_time + timedelta(seconds=index)
            )

    def get_form_data(self, capacity):
        return {
            "title": "Updated Workshop",
            "description": "Updated description.",
            "category": Event.Category.WORKSHOP,
            "start_datetime": self.event.start_datetime,
            "end_datetime": self.event.end_datetime,
            "venue": "Updated Venue",
            "capacity": capacity,
        }

    def test_update_event_rejects_capacity_below_confirmed_count(self):
        with self.assertRaises(ValidationError):
            update_event(
                event_id=self.event.id,
                organizer=self.organizer,
                form_data=self.get_form_data(capacity=0),
            )

        self.event.refresh_from_db()

        self.assertEqual(
            self.event.capacity,
            1,
        )

        self.confirmed_registration.refresh_from_db()

        self.assertEqual(
            self.confirmed_registration.status,
            Registration.Status.CONFIRMED,
        )

        for registration in self.waitlisted_registrations:
            registration.refresh_from_db()

            self.assertEqual(
                registration.status,
                Registration.Status.WAITLISTED,
            )

    def test_update_event_saves_changes_and_promotes_waitlisted_students_in_fifo_order(
        self,
    ):
        updated_event = update_event(
            event_id=self.event.id,
            organizer=self.organizer,
            form_data=self.get_form_data(capacity=3),
        )

        updated_event.refresh_from_db()

        self.assertEqual(
            updated_event.title,
            "Updated Workshop",
        )

        self.assertEqual(
            updated_event.description,
            "Updated description.",
        )

        self.assertEqual(
            updated_event.venue,
            "Updated Venue",
        )

        self.assertEqual(
            updated_event.capacity,
            3,
        )

        self.waitlisted_registrations[0].refresh_from_db()
        self.waitlisted_registrations[1].refresh_from_db()
        self.waitlisted_registrations[2].refresh_from_db()

        self.assertEqual(
            self.waitlisted_registrations[0].status,
            Registration.Status.CONFIRMED,
        )

        self.assertEqual(
            self.waitlisted_registrations[1].status,
            Registration.Status.CONFIRMED,
        )

        self.assertEqual(
            self.waitlisted_registrations[2].status,
            Registration.Status.WAITLISTED,
        )

    def test_update_event_keeps_capacity_when_equal_to_confirmed_count(self):
        update_event(
            event_id=self.event.id,
            organizer=self.organizer,
            form_data=self.get_form_data(capacity=1),
        )

        self.event.refresh_from_db()

        self.assertEqual(
            self.event.capacity,
            1,
        )

        self.confirmed_registration.refresh_from_db()

        self.assertEqual(
            self.confirmed_registration.status,
            Registration.Status.CONFIRMED,
        )
