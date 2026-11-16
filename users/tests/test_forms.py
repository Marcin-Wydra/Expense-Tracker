from django.test import TestCase

from users.forms import LoginForm, RegisterForm


class TestRegisterForm(TestCase):
    def test_form_valid_data(self) -> None:
        form = RegisterForm(
            data={
                "username": "newuser",
                "first_name": "New",
                "email": "new@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            }
        )

        self.assertTrue(form.is_valid())

    def test_form_password_mismatch_invalid(self) -> None:
        form = RegisterForm(
            data={
                "username": "newuser",
                "first_name": "New",
                "email": "new@example.com",
                "password1": "StrongPass123!",
                "password2": "DifferentPass123!",
            }
        )

        self.assertFalse(form.is_valid())

    def test_form_missing_email_invalid(self) -> None:
        form = RegisterForm(
            data={
                "username": "newuser",
                "first_name": "New",
                "email": "",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            }
        )

        self.assertFalse(form.is_valid())


class TestLoginForm(TestCase):
    def test_form_valid_data(self) -> None:
        form = LoginForm(data={"email": "user@example.com", "password": "password123"})

        self.assertTrue(form.is_valid())

    def test_form_missing_email_invalid(self) -> None:
        form = LoginForm(data={"email": "", "password": "password123"})

        self.assertFalse(form.is_valid())

    def test_form_missing_password_invalid(self) -> None:
        form = LoginForm(data={"email": "user@example.com", "password": ""})

        self.assertFalse(form.is_valid())
