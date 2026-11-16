from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase

from budgets.factories import BudgetFactory
from budgets.models import Budget
from categories.factories import CategoryFactory
from users.factories import UserFactory


class BudgetFactoryTests(TestCase):
    def test_creates_budget_in_database(self) -> None:
        budget = BudgetFactory.create()

        self.assertIsInstance(budget, Budget)
        self.assertEqual(Budget.objects.count(), 1)

    def test_create_budget_batch_using_factory(self) -> None:
        BudgetFactory.create_batch(10)

        self.assertEqual(Budget.objects.count(), 10)

    def test_budget_is_connected_to_user(self) -> None:
        budget = BudgetFactory.create()

        self.assertIsNotNone(budget.user)
        self.assertIsInstance(budget.user, User)

    def test_budget_is_connected_to_category(self) -> None:
        budget = BudgetFactory.create()

        self.assertIsNotNone(budget.category)

    def test_one_user_has_many_budgets(self) -> None:
        user = UserFactory.create()
        BudgetFactory.create_batch(5, user=user)

        self.assertEqual(user.budgets.count(), 5)

    def test_delete_user_deletes_budget(self) -> None:
        user = UserFactory.create()
        BudgetFactory.create(user=user)

        user.delete()

        self.assertEqual(Budget.objects.count(), 0)

    def test_delete_category_deletes_budget(self) -> None:
        category = CategoryFactory.create()
        BudgetFactory.create(category=category)

        category.delete()

        self.assertEqual(Budget.objects.count(), 0)

    def test_create_budget_with_custom_amount(self) -> None:
        budget = BudgetFactory.create(amount=Decimal("500.00"))

        self.assertEqual(budget.amount, Decimal("500.00"))

    def test_create_budget_with_custom_month_and_year(self) -> None:
        budget = BudgetFactory.create(month=6, year=2025)

        self.assertEqual(budget.month, 6)
        self.assertEqual(budget.year, 2025)

    def test_budget_amount_is_not_none(self) -> None:
        budget = BudgetFactory.create()

        self.assertIsNotNone(budget.amount)

    def test_budget_month_is_in_valid_range(self) -> None:
        budgets = BudgetFactory.create_batch(20)

        for budget in budgets:
            self.assertGreaterEqual(budget.month, 1)
            self.assertLessEqual(budget.month, 12)

    def test_budget_without_category(self) -> None:
        budget = BudgetFactory.create(category=None)

        self.assertIsNone(budget.category)
        self.assertEqual(Budget.objects.count(), 1)
