from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from events.models import Event
from registrations.models import Registration


class EventViewTests(TestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username="view_organizer",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.other_organizer = User.objects.create_user(
            username="other_organizer",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.student = User.objects.create_user(
            username="view_student",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        self.superuser = User.objects.create_user(
            username="view_superuser",
            password="TestPass123!",
            role=User.Role.STUDENT,
            is_staff=True,
            is_superuser=True,
        )

        start_time = timezone.now() + timedelta(days=5)

        self.event = Event.objects.create(
            organizer=self.organizer,
            title="View Test Workshop",
            description="Testing event views.",
            category=Event.Category.WORKSHOP,
            start_datetime=start_time,
            end_datetime=start_time + timedelta(hours=2),
            venue="Engineering Faculty",
            capacity=2,
        )

    def test_event_list_requires_login(self):
        response = self.client.get(reverse("event_list"))
        self.assertEqual(response.status_code, 302)

    def test_student_can_view_public_events(self):
        self.client.force_login(self.student)
        response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.event.title)

    def test_event_list_shows_capacity_for_student(self):
        self.client.force_login(self.student)
        response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)

        item = next(
            item
            for item in response.context["event_data"]
            if item["event"].id == self.event.id
        )

        self.assertEqual(item["confirmed_count"], 0)
        self.assertEqual(item["remaining_capacity"], 2)

    def test_event_list_shows_capacity_for_organizer(self):
        Registration.objects.create(
            student=self.student,
            event=self.event,
            status=Registration.Status.CONFIRMED,
        )

        self.client.force_login(self.organizer)
        response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)

        item = next(
            item
            for item in response.context["event_data"]
            if item["event"].id == self.event.id
        )

        self.assertEqual(item["confirmed_count"], 1)
        self.assertEqual(item["remaining_capacity"], 1)
        self.assertNotIn("registration", item)

    def test_superuser_with_student_role_can_view_public_events(self):
        self.client.force_login(self.superuser)
        response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.event.title)

        item = next(
            item
            for item in response.context["event_data"]
            if item["event"].id == self.event.id
        )

        self.assertEqual(item["confirmed_count"], 0)
        self.assertEqual(item["remaining_capacity"], 2)

    def test_superuser_cannot_access_organizer_event_management(self):
        self.client.force_login(self.superuser)
        response = self.client.get(reverse("organizer_event_list"))

        self.assertEqual(response.status_code, 403)

    def test_student_can_view_event_detail(self):
        self.client.force_login(self.student)
        response = self.client.get(reverse("event_detail", args=[self.event.id]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.event.title)
        self.assertEqual(response.context["confirmed_count"], 0)
        self.assertEqual(response.context["remaining_capacity"], 2)

    def test_organizer_can_view_event_detail(self):
        self.client.force_login(self.organizer)
        response = self.client.get(reverse("event_detail", args=[self.event.id]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["confirmed_count"], 0)
        self.assertEqual(response.context["remaining_capacity"], 2)

    def test_superuser_can_view_event_detail(self):
        self.client.force_login(self.superuser)
        response = self.client.get(reverse("event_detail", args=[self.event.id]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["confirmed_count"], 0)
        self.assertEqual(response.context["remaining_capacity"], 2)

    def test_cancelled_event_is_not_shown_in_public_list(self):
        self.event.status = Event.Status.CANCELLED
        self.event.save(update_fields=["status"])

        self.client.force_login(self.student)
        response = self.client.get(reverse("event_list"))

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, self.event.title)

    def test_student_cannot_access_organizer_event_management(self):
        self.client.force_login(self.student)
        response = self.client.get(reverse("organizer_event_list"))

        self.assertEqual(response.status_code, 403)

    def test_organizer_cannot_edit_another_organizers_event(self):
        self.client.force_login(self.other_organizer)
        response = self.client.get(reverse("event_update", args=[self.event.id]))

        self.assertEqual(response.status_code, 404)

    def test_organizer_cannot_cancel_another_organizers_event(self):
        self.client.force_login(self.other_organizer)
        response = self.client.post(reverse("event_cancel", args=[self.event.id]))

        self.assertEqual(response.status_code, 404)

        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.ACTIVE)

    def test_event_cancellation_requires_post(self):
        self.client.force_login(self.organizer)
        response = self.client.get(reverse("event_cancel", args=[self.event.id]))

        self.assertEqual(response.status_code, 405)

    def test_organizer_cannot_reduce_capacity_below_confirmed_count(self):
        second_student = User.objects.create_user(
            username="second_confirmed_student",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        Registration.objects.create(
            student=self.student,
            event=self.event,
            status=Registration.Status.CONFIRMED,
        )

        Registration.objects.create(
            student=second_student,
            event=self.event,
            status=Registration.Status.CONFIRMED,
        )

        self.client.force_login(self.organizer)

        response = self.client.post(
            reverse("event_update", args=[self.event.id]),
            {
                "title": self.event.title,
                "description": self.event.description,
                "category": self.event.category,
                "start_datetime": self.event.start_datetime.strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "end_datetime": self.event.end_datetime.strftime("%Y-%m-%d %H:%M:%S"),
                "venue": self.event.venue,
                "capacity": 1,
            },
        )

        self.assertEqual(response.status_code, 200)

        self.event.refresh_from_db()
        self.assertEqual(self.event.capacity, 2)
        self.assertTrue(response.context["form"].errors)

    def test_increasing_capacity_promotes_waitlisted_student(self):
        self.event.capacity = 1
        self.event.save(update_fields=["capacity"])

        confirmed_student = User.objects.create_user(
            username="confirmed_student",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        waitlisted_student = User.objects.create_user(
            username="waitlisted_student",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        Registration.objects.create(
            student=confirmed_student,
            event=self.event,
            status=Registration.Status.CONFIRMED,
        )

        waitlisted_registration = Registration.objects.create(
            student=waitlisted_student,
            event=self.event,
            status=Registration.Status.WAITLISTED,
        )

        self.client.force_login(self.organizer)

        response = self.client.post(
            reverse("event_update", args=[self.event.id]),
            {
                "title": self.event.title,
                "description": self.event.description,
                "category": self.event.category,
                "start_datetime": self.event.start_datetime.strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "end_datetime": self.event.end_datetime.strftime("%Y-%m-%d %H:%M:%S"),
                "venue": self.event.venue,
                "capacity": 2,
            },
        )

        self.assertRedirects(
            response,
            reverse("organizer_event_list"),
        )

        waitlisted_registration.refresh_from_db()
        self.assertEqual(
            waitlisted_registration.status,
            Registration.Status.CONFIRMED,
        )

    def test_organizer_can_cancel_own_event(self):
        self.client.force_login(self.organizer)

        response = self.client.post(reverse("event_cancel", args=[self.event.id]))

        self.assertRedirects(
            response,
            reverse("organizer_event_list"),
        )

        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.CANCELLED)
