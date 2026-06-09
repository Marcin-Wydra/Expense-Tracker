import datetime

import factory
from factory.django import DjangoModelFactory
from factory.fuzzy import FuzzyDecimal, FuzzyDate

from accounts.factories import AccountFactory
from goalcontributions.models import GoalContribution
from goals.factories import GoalFactory


class GoalContributionsFactory(DjangoModelFactory):
    class Meta:
        model = GoalContribution

    amount = FuzzyDecimal(0, 100, precision=2)
    date = FuzzyDate(datetime.date(2000, 1, 1))
    goal = factory.SubFactory(GoalFactory)
    account = factory.SubFactory(AccountFactory)
