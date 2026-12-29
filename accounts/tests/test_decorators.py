from django.contrib.auth.models import AnonymousUser
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase

from accounts.decorators import role_required
from accounts.models import User


@role_required(User.Role.ORGANIZER)
def sample_organizer_view(request):
    return HttpResponse("Organizer access granted")


@role_required(User.Role.ADMIN)
def sample_admin_view(request):
    return HttpResponse("Admin access granted")


class RoleRequiredTests(SimpleTestCase):

    def setUp(self):
        self.factory = RequestFactory()

    def test_allowed_role_can_access_view(self):
        request = self.factory.get("/test/")
        request.user = User(
            username="organizer_test",
            role=User.Role.ORGANIZER,
        )

        response = sample_organizer_view(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.content,
            b"Organizer access granted",
        )

    def test_unauthorized_role_is_denied(self):
        request = self.factory.get("/test/")
        request.user = User(
            username="student_test",
            role=User.Role.STUDENT,
        )

        with self.assertRaises(PermissionDenied):
            sample_organizer_view(request)

    def test_admin_without_superuser_privileges_is_denied(self):
        request = self.factory.get("/test/")
        request.user = User(
            username="admin_test",
            role=User.Role.ADMIN,
            is_staff=True,
            is_superuser=False,
        )

        with self.assertRaises(PermissionDenied):
            sample_organizer_view(request)

    def test_superuser_cannot_bypass_organizer_restrictions(self):
        request = self.factory.get("/test/")
        request.user = User(
            username="superuser_test",
            role=User.Role.ADMIN,
            is_staff=True,
            is_superuser=True,
        )

        with self.assertRaises(PermissionDenied):
            sample_organizer_view(request)

    def test_superuser_with_student_role_is_denied(self):
        request = self.factory.get("/test/")
        request.user = User(
            username="superuser_student_test",
            role=User.Role.STUDENT,
            is_staff=True,
            is_superuser=True,
        )

        with self.assertRaises(PermissionDenied):
            sample_organizer_view(request)

    def test_admin_superuser_can_access_admin_view(self):
        request = self.factory.get("/test/")
        request.user = User(
            username="admin_test",
            role=User.Role.ADMIN,
            is_staff=True,
            is_superuser=True,
        )

        response = sample_admin_view(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.content,
            b"Admin access granted",
        )

    def test_unauthenticated_user_is_redirected(self):
        request = self.factory.get("/test/")
        request.user = AnonymousUser()

        response = sample_organizer_view(request)

        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)
