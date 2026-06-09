import datetime

import factory
from factory.django import DjangoModelFactory
from factory.fuzzy import FuzzyDecimal, FuzzyDate

from accounts.factories import AccountFactory
from categories.factories import CategoryFactory
from transactions.models import Transaction
from users.factories import UserFactory


class TransactionFactory(DjangoModelFactory):
    class Meta:
        model = Transaction

    amount = FuzzyDecimal(0, 100, precision=2)
    date = FuzzyDate(datetime.date(2000, 1, 1))
    description = factory.Sequence(lambda n: "description {0}".format(n))
    user = factory.SubFactory(UserFactory)
    category = factory.SubFactory(CategoryFactory)
    account = factory.SubFactory(AccountFactory)
