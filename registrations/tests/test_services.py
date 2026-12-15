from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from events.models import Event
from registrations.models import Registration
from registrations.services import register_for_event, cancel_registration


class RegistrationServiceTests(TestCase):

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

        self.student_3 = User.objects.create_user(
            username="student_3",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        self.student_4 = User.objects.create_user(
            username="student_4",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        now = timezone.now()

        self.event = Event.objects.create(
            organizer=self.organizer,
            title="Test Workshop",
            description="Test event.",
            category=Event.Category.WORKSHOP,
            start_datetime=now + timedelta(days=5),
            end_datetime=now + timedelta(days=5, hours=2),
            venue="Engineering Faculty",
            capacity=2,
        )

    def test_registration_is_confirmed_when_capacity_is_available(self):
        registration = register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        self.assertEqual(
            registration.status,
            Registration.Status.CONFIRMED,
        )

    def test_registration_is_waitlisted_when_event_is_full(self):
        register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        register_for_event(
            event_id=self.event.id,
            student=self.student_2,
        )

        registration = register_for_event(
            event_id=self.event.id,
            student=self.student_3,
        )

        self.assertEqual(
            registration.status,
            Registration.Status.WAITLISTED,
        )

    def test_duplicate_active_registration_is_rejected(self):
        register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        with self.assertRaises(ValidationError):
            register_for_event(
                event_id=self.event.id,
                student=self.student_1,
            )

    def test_first_waitlisted_student_is_promoted_after_cancellation(self):
        self.event.capacity = 1
        self.event.save(update_fields=["capacity"])

        confirmed = register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        waitlisted = register_for_event(
            event_id=self.event.id,
            student=self.student_2,
        )

        cancel_registration(
            registration_id=confirmed.id,
            student=self.student_1,
        )

        waitlisted.refresh_from_db()

        self.assertEqual(
            waitlisted.status,
            Registration.Status.CONFIRMED,
        )

    def test_registration_is_rejected_after_event_starts(self):
        self.event.start_datetime = timezone.now() - timedelta(minutes=5)
        self.event.end_datetime = timezone.now() + timedelta(hours=2)
        self.event.save(update_fields=["start_datetime", "end_datetime"])

        with self.assertRaises(ValidationError):
            register_for_event(
                event_id=self.event.id,
                student=self.student_1,
            )

    def test_cancellation_is_rejected_after_event_starts(self):
        registration = register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        self.event.start_datetime = timezone.now() - timedelta(minutes=5)
        self.event.save(update_fields=["start_datetime"])

        with self.assertRaises(ValidationError):
            cancel_registration(
                registration_id=registration.id,
                student=self.student_1,
            )

        registration.refresh_from_db()

        self.assertEqual(
            registration.status,
            Registration.Status.CONFIRMED,
        )

    def test_student_can_register_again_after_cancellation(self):
        first_registration = register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        cancel_registration(
            registration_id=first_registration.id,
            student=self.student_1,
        )

        second_registration = register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        self.assertEqual(
            second_registration.status,
            Registration.Status.CONFIRMED,
        )

        self.assertNotEqual(
            first_registration.id,
            second_registration.id,
        )

    def test_waitlist_promotion_follows_fifo_order(self):
        self.event.capacity = 1
        self.event.save(update_fields=["capacity"])

        confirmed = register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        first_waitlisted = register_for_event(
            event_id=self.event.id,
            student=self.student_2,
        )

        second_waitlisted = register_for_event(
            event_id=self.event.id,
            student=self.student_3,
        )

        cancel_registration(
            registration_id=confirmed.id,
            student=self.student_1,
        )

        first_waitlisted.refresh_from_db()
        second_waitlisted.refresh_from_db()

        self.assertEqual(
            first_waitlisted.status,
            Registration.Status.CONFIRMED,
        )

        self.assertEqual(
            second_waitlisted.status,
            Registration.Status.WAITLISTED,
        )

    def test_new_waitlisted_students_are_added_to_queue_in_order(self):
        self.event.capacity = 1
        self.event.save(update_fields=["capacity"])

        register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        register_for_event(
            event_id=self.event.id,
            student=self.student_2,
        )

        register_for_event(
            event_id=self.event.id,
            student=self.student_3,
        )

        register_for_event(
            event_id=self.event.id,
            student=self.student_4,
        )

        waitlist_student_ids = list(
            Registration.objects.filter(
                event=self.event,
                status=Registration.Status.WAITLISTED,
            )
            .order_by("created_at", "id")
            .values_list("student_id", flat=True)
        )

        expected_order = [
            self.student_2.id,
            self.student_3.id,
            self.student_4.id,
        ]

        self.assertEqual(
            waitlist_student_ids,
            expected_order,
        )

    def test_confirmed_registrations_never_exceed_event_capacity(self):
        self.event.capacity = 2
        self.event.save(update_fields=["capacity"])

        register_for_event(
            event_id=self.event.id,
            student=self.student_1,
        )

        register_for_event(
            event_id=self.event.id,
            student=self.student_2,
        )

        register_for_event(
            event_id=self.event.id,
            student=self.student_3,
        )

        register_for_event(
            event_id=self.event.id,
            student=self.student_4,
        )

        confirmed_count = Registration.objects.filter(
            event=self.event,
            status=Registration.Status.CONFIRMED,
        ).count()

        self.assertEqual(confirmed_count, self.event.capacity)

        waitlisted_count = Registration.objects.filter(
            event=self.event,
            status=Registration.Status.WAITLISTED,
        ).count()

        self.assertEqual(waitlisted_count, 2)
