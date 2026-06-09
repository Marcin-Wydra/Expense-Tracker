import factory
from factory.django import DjangoModelFactory
from factory.fuzzy import FuzzyFloat

from budgetcategories.models import BudgetCategory
from budgets.factories import BudgetFactory
from categories.factories import CategoryFactory


class BudgetCategoryFactory(DjangoModelFactory):
    class Meta:
        model = BudgetCategory

    limit_amount = FuzzyFloat(0, 100)
    budget = factory.SubFactory(BudgetFactory)
    category = factory.SubFactory(CategoryFactory)
