import factory
from factory.django import DjangoModelFactory

from categories.factories import CategoryFactory
from rules.models import Rule
from users.factories import UserFactory


class RulesFactory(DjangoModelFactory):
    class Meta:
        model = Rule

    keyword = factory.List([factory.Faker("word"), factory.Faker("word")])
    category = factory.SubFactory(CategoryFactory)
    user = factory.SubFactory(UserFactory)
