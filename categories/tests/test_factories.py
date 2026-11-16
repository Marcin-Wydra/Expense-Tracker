from django.contrib.auth.models import User
from django.test import TestCase

from categories.factories import CategoryFactory
from categories.models import Category
from users.factories import UserFactory


class CategoryFactoryTests(TestCase):
    def test_creates_category_in_database(self) -> None:
        category = CategoryFactory.create()

        self.assertIsInstance(category, Category)
        self.assertEqual(Category.objects.count(), 7)

    def test_create_category_batch_using_factory(self) -> None:
        CategoryFactory.create_batch(10)

        self.assertEqual(Category.objects.count(), 70)

    def test_category_is_connected_to_user(self) -> None:
        category = CategoryFactory.create()

        self.assertIsNotNone(category.user)
        self.assertIsInstance(category.user, User)

    def test_delete_user_deletes_category(self) -> None:
        user = UserFactory.create()
        CategoryFactory.create(user=user)

        user.delete()

        self.assertEqual(Category.objects.count(), 0)

    def test_one_user_has_many_categories(self) -> None:
        user = UserFactory.create()
        CategoryFactory.create_batch(5, user=user)

        self.assertEqual(user.user_category.count(), 11)

    def test_category_name_is_not_empty(self) -> None:
        category = CategoryFactory.create()

        self.assertIsNotNone(category.name)
        self.assertNotEqual(category.name, "")

    def test_category_names_are_unique_in_batch(self) -> None:
        categories = CategoryFactory.create_batch(5)
        names = [c.name for c in categories]

        self.assertEqual(len(names), len(set(names)))

    def test_default_type_is_expense(self) -> None:
        category = CategoryFactory.create()

        self.assertEqual(category.type, Category.CategoryType.EXPENSE)

    def test_income_trait_sets_income_type(self) -> None:
        category = CategoryFactory.create(income=True)

        self.assertEqual(category.type, Category.CategoryType.INCOME)

    def test_expense_trait_sets_expense_type(self) -> None:
        category = CategoryFactory.create(expense=True)

        self.assertEqual(category.type, Category.CategoryType.EXPENSE)

    def test_global_category_trait_has_no_user(self) -> None:
        category = CategoryFactory.create(global_category=True)

        self.assertIsNone(category.user)

    def test_category_without_user_is_saved(self) -> None:
        CategoryFactory.create(user=None)

        self.assertEqual(Category.objects.count(), 1)
