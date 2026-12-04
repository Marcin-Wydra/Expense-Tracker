from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from users.factories import UserFactory


class TestRegisterView(TestCase):
    def test_register_creates_user_logs_in_and_redirects(self) -> None:
        response = self.client.post(
            reverse("register"),
            {
                "username": "newuser",
                "first_name": "New",
                "email": "new@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )

        self.assertRedirects(response, reverse("index"))
        self.assertTrue(User.objects.filter(username="newuser").exists())
        self.assertIn("_auth_user_id", self.client.session)

    def test_register_invalid_data_does_not_create_user(self) -> None:
        response = self.client.post(
            reverse("register"),
            {
                "username": "newuser",
                "first_name": "New",
                "email": "new@example.com",
                "password1": "StrongPass123!",
                "password2": "DifferentPass123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="newuser").exists())


class TestLoginView(TestCase):
    def test_login_valid_credentials_logs_in_and_redirects(self) -> None:
        user = UserFactory.create()

        response = self.client.post(
            reverse("login"), {"email": user.email, "password": "password123"}
        )

        self.assertRedirects(response, reverse("index"))
        self.assertIn("_auth_user_id", self.client.session)

    def test_login_invalid_password_does_not_log_in(self) -> None:
        user = UserFactory.create()

        response = self.client.post(
            reverse("login"), {"email": user.email, "password": "wrongpassword"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_unknown_email_does_not_error(self) -> None:
        response = self.client.post(
            reverse("login"),
            {"email": "unknown@example.com", "password": "password123"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_redirects_to_next_param(self) -> None:
        user = UserFactory.create()

        response = self.client.post(
            reverse("login"),
            {
                "email": user.email,
                "password": "password123",
                "next": reverse("add_goal"),
            },
        )

        self.assertRedirects(response, reverse("add_goal"))
