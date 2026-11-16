import datetime
from decimal import Decimal

from django.test import TestCase

from budgets.factories import BudgetFactory
from categories.factories import CategoryFactory
from transactions.factories import TransactionFactory


class TestBudgetModel(TestCase):
    def test_spent_returns_sum_of_matching_transactions(self) -> None:
        budget = BudgetFactory.create(month=6, year=2025)

        TransactionFactory.create(
            user=budget.user,
            category=budget.category,
            date=datetime.date(2025, 6, 10),
            amount=-100,
        )
        TransactionFactory.create(
            user=budget.user,
            category=budget.category,
            date=datetime.date(2025, 6, 20),
            amount=-200,
        )

        TransactionFactory.create(
            user=budget.user,
            category=budget.category,
            date=datetime.date(2025, 7, 1),
            amount=-500,
        )

        TransactionFactory.create(
            user=budget.user,
            category=CategoryFactory.create(),
            date=datetime.date(2025, 6, 15),
            amount=-300,
        )

        self.assertEqual(budget.spent(), Decimal("300"))

    def test_progress_returns_zero_when_amount_is_zero(self) -> None:
        budget = BudgetFactory.create(amount=0)

        self.assertEqual(budget.progress(), 0)
