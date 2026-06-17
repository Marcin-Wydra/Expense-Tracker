from unittest import TestCase

from budgetcategories.factories import BudgetCategoryFactory
from budgetcategories.models import BudgetCategory
from budgets.factories import BudgetFactory
from categories.factories import CategoryFactory


class BudgetCategoryFactoryTests(TestCase):
    def test_create_budgetcategory(self):
        BudgetCategoryFactory.create()

        self.assertEqual(BudgetCategory.objects.count(), 1)

    def test_create_batch_budgetcategory_using_factory(self):
        BudgetCategoryFactory.create_batch(10)

        self.assertEqual(BudgetCategory.objects.count(), 10)

    def test_budget_category_contains_budget(self):
        budgetcategory = BudgetCategoryFactory.create()

        self.assertIsNotNone(budgetcategory.budget)

    def test_budget_category_contains_category(self):
        budgetcategory = BudgetCategoryFactory.create()

        self.assertIsNotNone(budgetcategory.category)

    def test_budget_has_many_categories(self):
        budget = BudgetFactory.create()
        BudgetCategoryFactory.create_batch(10, budget=budget)

        self.assertEqual(budget.budget_categories.count(), 10)

    def test_category_has_many_budgets(self):
        category = CategoryFactory.create()
        BudgetCategoryFactory.create_batch(10, category=category)

        self.assertEqual(category.category_budgets.count(), 10)

    def test_delete_budget_deletes_budgetcategory(self):
        budget = BudgetFactory.create()
        BudgetCategoryFactory.create(budget=budget)

        budget.delete()
        self.assertEqual(BudgetCategory.objects.count(), 0)

    def test_delete_category_deletes_budgetcategory(self):
        category = CategoryFactory.create()
        BudgetCategoryFactory.create(category=category)

        category.delete()

        self.assertEqual(BudgetCategory.objects.count(), 0)
