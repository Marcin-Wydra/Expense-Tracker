from django.test import TestCase

from goals.forms import GoalForm


class TestGoalForm(TestCase):
    def test_form_valid_data(self) -> None:
        form = GoalForm(data={"name": "Vacation", "target_amount": "500"})

        self.assertTrue(form.is_valid())

    def test_form_missing_name_invalid(self) -> None:
        form = GoalForm(data={"name": "", "target_amount": "500"})

        self.assertFalse(form.is_valid())

    def test_form_missing_target_amount_invalid(self) -> None:
        form = GoalForm(data={"name": "Vacation", "target_amount": ""})

        self.assertFalse(form.is_valid())

    def test_form_fields_only_name_and_target_amount(self) -> None:
        form = GoalForm()

        self.assertNotIn("user", form.fields)
