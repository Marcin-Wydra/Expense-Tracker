from django.test import TestCase

from accounts.forms import AccountForm


class TestAccountForms(TestCase):
    def test_form_is_invalid_with_name_empty(self) -> None:
        form = AccountForm({"name": ""})

        self.assertFalse(form.is_valid())

    def test_form_is_valid_with_name(self) -> None:
        form = AccountForm({"name": "Test"})

        self.assertTrue(form.is_valid())

    def test_form_is_invalid_when_name_is_too_long(self) -> None:
        form = AccountForm({"name": "a" * 101})

        self.assertFalse(form.is_valid())
