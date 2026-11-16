from django.test import TestCase

from budgetcategories.factories import BudgetCategoryFactory
from budgetcategories.models import BudgetCategory


class BudgetCategoryFactoryTests(TestCase):
    def test_create_budgetcategory(self) -> None:
        BudgetCategoryFactory.create()

        self.assertEqual(BudgetCategory.objects.count(), 1)

    def test_create_batch_budgetcategory_using_factory(self) -> None:
        BudgetCategoryFactory.create_batch(10)

        self.assertEqual(BudgetCategory.objects.count(), 10)

    def test_budget_category_contains_budget(self) -> None:
        budgetcategory = BudgetCategoryFactory.create()

        self.assertIsNotNone(budgetcategory.budget)

    def test_budget_category_contains_category(self) -> None:
        budgetcategory = BudgetCategoryFactory.create()

        self.assertIsNotNone(budgetcategory.category)
