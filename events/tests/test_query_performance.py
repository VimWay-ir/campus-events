from datetime import timedelta

from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from events.models import Event
from registrations.models import Registration


class EventListQueryPerformanceTests(TestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username="performance_organizer",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.student = User.objects.create_user(
            username="performance_student",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        now = timezone.now()

        for i in range(10):
            Event.objects.create(
                organizer=self.organizer,
                title=f"Performance Event {i}",
                description="Testing query performance.",
                category=Event.Category.WORKSHOP,
                start_datetime=now + timedelta(days=i + 1),
                end_datetime=now + timedelta(days=i + 1, hours=2),
                venue="Engineering Faculty",
                capacity=30,
            )

        self.client.force_login(self.student)

    def test_measure_event_list_queries(self):
        with CaptureQueriesContext(connection) as queries:
            response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)

        print(
            "\nEvent list query count with 10 events:",
            len(queries),
        )

    def test_waitlist_position_is_calculated_correctly(self):
        event = Event.objects.order_by("id").first()

        first_student = User.objects.create_user(
            username="queue_first",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        third_student = User.objects.create_user(
            username="queue_third",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        Registration.objects.create(
            student=first_student,
            event=event,
            status=Registration.Status.WAITLISTED,
        )

        Registration.objects.create(
            student=self.student,
            event=event,
            status=Registration.Status.WAITLISTED,
        )

        Registration.objects.create(
            student=third_student,
            event=event,
            status=Registration.Status.WAITLISTED,
        )

        response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)

        event_item = next(
            item
            for item in response.context["event_data"]
            if item["event"].id == event.id
        )

        self.assertEqual(
            event_item["registration"].status,
            Registration.Status.WAITLISTED,
        )

        self.assertEqual(
            event_item["waitlist_position"],
            2,
        )

    def test_unregistered_student_has_no_registration_or_waitlist_position(self):
        response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)

        for item in response.context["event_data"]:
            self.assertIsNone(item["registration"])
            self.assertIsNone(item["waitlist_position"])
