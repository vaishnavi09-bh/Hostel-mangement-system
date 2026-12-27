
from django.test import TestCase, RequestFactory
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.urls import reverse

from accounts.permissions import roles_required

User = get_user_model()


def sample_view(request):
    return None


class RolePermissionTests(TestCase):

    def setUp(self):
        self.factory = RequestFactory()

        self.student = User.objects.create_user(
            username="test_student",
            password="TestPassword123!",
            role="student",
        )

        self.warden = User.objects.create_user(
            username="test_warden",
            password="TestPassword123!",
            role="warden",
        )

        self.principal = User.objects.create_user(
            username="test_principal",
            password="TestPassword123!",
            role="principal",
        )

        self.superuser = User.objects.create_superuser(
            username="test_admin",
            password="TestPassword123!",
            email="admin@example.com",
        )

    def test_warden_access_allowed(self):
        view = roles_required("warden")(sample_view)
        request = self.factory.get("/")
        request.user = self.warden

        self.assertIsNone(view(request))

    def test_student_access_denied(self):
        view = roles_required("warden")(sample_view)
        request = self.factory.get("/")
        request.user = self.student

        with self.assertRaises(PermissionDenied):
            view(request)

    def test_principal_access_denied(self):
        view = roles_required("warden")(sample_view)
        request = self.factory.get("/")
        request.user = self.principal

        with self.assertRaises(PermissionDenied):
            view(request)

    def test_superuser_access_allowed(self):
        view = roles_required("warden")(sample_view)
        request = self.factory.get("/")
        request.user = self.superuser

        self.assertIsNone(view(request))


class AuthenticationTests(TestCase):

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)

    def test_logout_rejects_get(self):
        response = self.client.get(reverse("accounts:logout"))

        self.assertEqual(response.status_code, 405)

    def test_logout_accepts_post(self):
        user = User.objects.create_user(
            username="logout_test",
            password="TestPassword123!",
        )

        self.client.force_login(user)

        response = self.client.post(reverse("accounts:logout"))

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            reverse("accounts:login"),
        )
