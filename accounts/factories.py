import factory
from factory.django import DjangoModelFactory

from accounts.models import Account
from users.factories import UserFactory


class AccountFactory(DjangoModelFactory):
    class Meta:
        model = Account

    name = factory.Faker("word")
    user = factory.SubFactory(UserFactory)
