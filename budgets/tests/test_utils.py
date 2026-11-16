from django.test import TestCase

from budgets.factories import BudgetFactory
from budgets.models import Budget
from budgets.utils import rollover_budget
from users.factories import UserFactory


class TestRolloverBudget(TestCase):
    def test_rollover_creates_budgets_for_january_when_month_is_december(self) -> None:
        user = UserFactory.create()
        BudgetFactory.create(user=user, month=12, year=2024)

        created, skipped = rollover_budget(user=user, year=2024, month=12)

        self.assertEqual(created, 1)
        self.assertTrue(Budget.objects.filter(user=user, month=1, year=2025).exists())

    def test_rollover_skips_existing_budget_and_returns_correct_counts(self) -> None:
        user = UserFactory.create()
        budget = BudgetFactory.create(user=user, month=6, year=2025)
        BudgetFactory.create(user=user, month=7, year=2025, category=budget.category)

        created, skipped = rollover_budget(user=user, year=2025, month=6)

        self.assertEqual(created, 0)
        self.assertEqual(skipped, 1)
