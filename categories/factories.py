import factory
from factory.django import DjangoModelFactory
from .models import Category
from users.factories import UserFactory


class CategoryFactory(DjangoModelFactory):
    class Meta:
        model = Category

    name = factory.Sequence(lambda n: f"Category {n}")

    type = Category.CategoryType.EXPENSE

    user = factory.SubFactory(UserFactory)

    keyword = factory.List(
        [
            factory.Faker("word"),
            factory.Faker("word"),
        ]
    )

    class Params:
        income = factory.Trait(
            type=Category.CategoryType.INCOME,
            name=factory.Sequence(lambda n: f"Income Category {n}"),
        )

        expense = factory.Trait(
            type=Category.CategoryType.EXPENSE,
            name=factory.Sequence(lambda n: f"Expense Category {n}"),
        )
        global_category = factory.Trait(user=None)


# user = UserFactory()
# CategoryFactory(user=user)

# CategoryFactory()
# CategoryFactory.create()
# CategoryFactory.create_batch(5)

# CategoryFactory(type=Category.CategoryType.INCOME)
# CategoryFactory(income=True)
# CategoryFactory(expense=True)
