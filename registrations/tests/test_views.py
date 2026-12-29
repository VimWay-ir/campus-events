from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from events.models import Event
from events.services import cancel_event
from registrations.models import Registration
from registrations.services import cancel_registration


class MyRegistrationsViewTests(TestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username="r7_organizer",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.student = User.objects.create_user(
            username="r7_student",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        now = timezone.now()

        self.event = Event.objects.create(
            organizer=self.organizer,
            title="Cancelled Test Workshop",
            description="Testing cancelled events visibility.",
            category=Event.Category.WORKSHOP,
            start_datetime=now + timedelta(days=5),
            end_datetime=now + timedelta(days=5, hours=2),
            venue="Engineering Faculty",
            capacity=10,
        )

        self.registration = Registration.objects.create(
            student=self.student,
            event=self.event,
            status=Registration.Status.CONFIRMED,
        )

    def test_cancelled_event_remains_visible_in_student_registrations(self):
        cancel_event(
            event_id=self.event.id,
            organizer=self.organizer,
        )

        self.client.force_login(self.student)

        response = self.client.get(reverse("my_registrations"))

        self.assertEqual(response.status_code, 200)

        self.assertTemplateUsed(
            response,
            "registrations/my_registrations.html",
        )

        self.assertContains(response, "Cancelled Test Workshop")
        self.assertContains(response, "Cancelled by organizer")

        self.registration.refresh_from_db()

        self.assertEqual(
            self.registration.status,
            Registration.Status.CANCELLED,
        )

        self.assertEqual(
            self.registration.cancelled_by,
            Registration.CancellationActor.ORGANIZER,
        )

        self.assertEqual(
            response.context["registrations"].count(),
            1,
        )

    def test_waitlist_position_is_displayed_and_updated(self):
        self.registration.status = Registration.Status.WAITLISTED
        self.registration.save(update_fields=["status"])

        second_student = User.objects.create_user(
            username="waitlist_student_2",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        second_registration = Registration.objects.create(
            student=second_student,
            event=self.event,
            status=Registration.Status.WAITLISTED,
        )

        self.client.force_login(second_student)

        response = self.client.get(reverse("my_registrations"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Waitlist Position:")
        self.assertContains(response, "#2")

        cancel_registration(
            registration_id=self.registration.id,
            student=self.student,
        )

        response = self.client.get(reverse("my_registrations"))

        self.assertEqual(response.status_code, 200)

        updated_registration = response.context["registrations"].get()

        self.assertEqual(
            updated_registration.waitlist_position,
            1,
        )

        second_registration.refresh_from_db()

        self.assertEqual(
            second_registration.status,
            Registration.Status.WAITLISTED,
        )
