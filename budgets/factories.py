import factory
from factory.django import DjangoModelFactory
from factory.fuzzy import FuzzyDecimal, FuzzyInteger

from budgets.models import Budget
from categories.factories import CategoryFactory
from users.factories import UserFactory


class BudgetFactory(DjangoModelFactory):
    class Meta:
        model = Budget

    user = factory.SubFactory(UserFactory)
    category = factory.SubFactory(CategoryFactory)
    amount = FuzzyDecimal(0, 100, precision=2)
    month = FuzzyInteger(1, 12)
    year = FuzzyInteger(1900, 2020)
