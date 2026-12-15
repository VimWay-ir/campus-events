from django.test import TestCase
from django.urls import reverse

from accounts.models import User


class DashboardTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username="student_test",
            password="TestPass123!",
            role=User.Role.STUDENT,
        )

        self.organizer = User.objects.create_user(
            username="organizer_test",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        self.admin = User.objects.create_user(
            username="admin_test",
            password="TestPass123!",
            role=User.Role.ADMIN,
        )

    def test_student_sees_student_dashboard(self):
        self.client.force_login(self.student)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "accounts/dashboard_student.html",
        )

    def test_organizer_sees_organizer_dashboard(self):
        self.client.force_login(self.organizer)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "accounts/dashboard_organizer.html",
        )

    def test_admin_sees_admin_dashboard(self):
        self.client.force_login(self.admin)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "accounts/dashboard_admin.html",
        )

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("dashboard"))

        self.assertRedirects(
            response,
            "/accounts/login/?next=/accounts/",
        )

    def test_logout_requires_post(self):
        self.client.force_login(self.student)

        response = self.client.get(reverse("logout"))

        self.assertEqual(response.status_code, 405)

    def test_user_can_logout_with_post(self):
        self.client.force_login(self.student)

        response = self.client.post(reverse("logout"))

        self.assertRedirects(
            response,
            reverse("login"),
        )

        response = self.client.get(reverse("dashboard"))

        self.assertRedirects(
            response,
            "/accounts/login/?next=/accounts/",
        )

    def test_authenticated_user_is_redirected_from_login(self):
        self.client.force_login(self.student)

        response = self.client.get(reverse("login"))

        self.assertRedirects(
            response,
            reverse("dashboard"),
        )
