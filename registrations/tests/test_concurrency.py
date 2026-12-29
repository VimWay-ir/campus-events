from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier

from django.db import connections
from django.test import TransactionTestCase
from django.utils import timezone

from accounts.models import User
from events.models import Event
from registrations.models import Registration
from registrations.services import register_for_event


class RegistrationConcurrencyTests(TransactionTestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username="concurrency_organizer",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.student_1 = User.objects.create_user(
            username="concurrency_student_1",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        self.student_2 = User.objects.create_user(
            username="concurrency_student_2",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        start_time = timezone.now() + timedelta(days=1)

        self.event = Event.objects.create(
            organizer=self.organizer,
            title="Concurrency Test Event",
            description="Testing concurrent registrations.",
            category=Event.Category.WORKSHOP,
            start_datetime=start_time,
            end_datetime=start_time + timedelta(hours=2),
            venue="Test Venue",
            capacity=1,
        )

    def test_concurrent_registrations_never_exceed_capacity(self):
        barrier = Barrier(2)

        def attempt_registration(student_id):
            connections.close_all()

            try:
                student = User.objects.get(id=student_id)

                # Synchronize both threads before registration.
                barrier.wait(timeout=10)

                registration = register_for_event(
                    event_id=self.event.id,
                    student=student,
                )

                return registration.status

            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=2) as executor:
            future_1 = executor.submit(
                attempt_registration,
                self.student_1.id,
            )

            future_2 = executor.submit(
                attempt_registration,
                self.student_2.id,
            )

            statuses = [
                future_1.result(timeout=30),
                future_2.result(timeout=30),
            ]

        confirmed_count = Registration.objects.filter(
            event=self.event,
            status=Registration.Status.CONFIRMED,
        ).count()

        waitlisted_count = Registration.objects.filter(
            event=self.event,
            status=Registration.Status.WAITLISTED,
        ).count()

        self.assertEqual(confirmed_count, 1)
        self.assertEqual(waitlisted_count, 1)

        self.assertLessEqual(
            confirmed_count,
            self.event.capacity,
        )

        self.assertCountEqual(
            statuses,
            [
                Registration.Status.CONFIRMED,
                Registration.Status.WAITLISTED,
            ],
        )
