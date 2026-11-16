from django.test import TestCase

from budgets.factories import BudgetFactory
from budgets.forms import BudgetForm


class TestForms(TestCase):
    def test_valid_form_all_fields(self) -> None:
        budget = BudgetFactory.create()
        form = BudgetForm(
            data={
                "category": budget.category.id,
                "amount": budget.amount,
                "year": budget.year,
                "month": budget.month,
            }
        )
        self.assertTrue(form.is_valid())

    def test_form_without_category_is_valid(self) -> None:
        budget = BudgetFactory.create()
        form = BudgetForm(
            data={
                "category": None,
                "amount": budget.amount,
                "year": budget.year,
                "month": budget.month,
            }
        )
        self.assertTrue(form.is_valid())

    def test_form_fields(self) -> None:
        form = BudgetForm()
        self.assertEqual(form.fields.keys(), {"category", "amount", "year", "month"})
