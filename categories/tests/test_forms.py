from django.test import TestCase

from categories.forms import CategoryForm


class TestCategoryForms(TestCase):
    def test_form_valid_data(self) -> None:
        form = CategoryForm(data={"name": "food", "type": "EXPENSE"})

        self.assertTrue(form.is_valid())

    def test_form_missing_name_invalid(self) -> None:
        form = CategoryForm(data={"name": "", "type": "EXPENSE"})

        self.assertFalse(form.is_valid())

    def test_form_missing_type_invalid(self) -> None:
        form = CategoryForm(data={"name": "food", "type": ""})

        self.assertFalse(form.is_valid())

    def test_form_invalid_type(self) -> None:
        form = CategoryForm(data={"name": "food", "type": "any"})

        self.assertFalse(form.is_valid())

    def test_form_fields_only_name_and_type(self) -> None:
        form = CategoryForm()
        self.assertNotIn(("user"), form.fields)
        self.assertNotIn(("user"), form.fields)
