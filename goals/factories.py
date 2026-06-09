import factory
from factory.django import DjangoModelFactory
from factory.fuzzy import FuzzyDecimal

from goals.models import Goal
from users.factories import UserFactory


class GoalFactory(DjangoModelFactory):
    class Meta:
        model = Goal

    name = factory.Sequence(lambda n: "Goal {0}".format(n))
    target_amount = FuzzyDecimal(0, 100, precision=2)
    user = factory.SubFactory(UserFactory)
