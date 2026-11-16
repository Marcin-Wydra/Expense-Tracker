from django.test import TestCase

from budgetcategories.factories import BudgetCategoryFactory
from budgetcategories.models import BudgetCategory
from budgets.factories import BudgetFactory
from categories.factories import CategoryFactory


class BudgetCategoryModelTests(TestCase):
    def test_budget_has_many_categories(self) -> None:
        budget = BudgetFactory.create()
        BudgetCategoryFactory.create_batch(10, budget=budget)

        self.assertEqual(budget.budget_categories.count(), 10)

    def test_category_has_many_budgets(self) -> None:
        category = CategoryFactory.create()
        BudgetCategoryFactory.create_batch(10, category=category)

        self.assertEqual(category.category_budgets.count(), 10)

    def test_delete_budget_deletes_budgetcategory(self) -> None:
        budget = BudgetFactory.create()
        BudgetCategoryFactory.create(budget=budget)

        budget.delete()
        self.assertEqual(BudgetCategory.objects.count(), 0)

    def test_delete_category_deletes_budgetcategory(self) -> None:
        category = CategoryFactory.create()
        BudgetCategoryFactory.create(category=category)

        category.delete()

        self.assertEqual(BudgetCategory.objects.count(), 0)

    def test_limit_amount_is_not_none(self) -> None:
        budgetcategory = BudgetCategoryFactory.create()

        self.assertIsNotNone(budgetcategory.limit_amount)

    def test_limit_amount_custom_value(self) -> None:
        budgetcategory = BudgetCategoryFactory.create(limit_amount=100)

        self.assertEqual(budgetcategory.limit_amount, 100)
