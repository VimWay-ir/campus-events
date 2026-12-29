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

    def test_superuser_with_student_role_sees_student_dashboard(self):
        superuser = User.objects.create_user(
            username="superuser_student_role",
            password="TestPass123!",
            role=User.Role.STUDENT,
            is_staff=True,
            is_superuser=True,
        )

        self.client.force_login(superuser)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "accounts/dashboard_student.html",
        )

    def test_create_superuser_assigns_admin_role(self):
        superuser = User.objects.create_superuser(
            username="created_superuser",
            email="superuser@example.com",
            password="TestPass123!",
        )

        self.assertEqual(superuser.role, User.Role.ADMIN)
        self.assertTrue(superuser.is_staff)
        self.assertTrue(superuser.is_superuser)
        self.assertTrue(superuser.check_password("TestPass123!"))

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

    def test_login_redirects_all_roles_to_their_dashboard(self):
        users = [
            self.student,
            self.organizer,
            self.admin,
        ]

        for user in users:
            with self.subTest(role=user.role):
                response = self.client.post(
                    reverse("login"),
                    {
                        "username": user.username,
                        "password": "TestPass123!",
                        "next": "/events/",
                    },
                )

                self.assertRedirects(
                    response,
                    reverse("dashboard"),
                )

                self.client.logout()
