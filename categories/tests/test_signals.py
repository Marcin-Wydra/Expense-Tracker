from django.test import TestCase
from categories.models import Category
from users.factories import UserFactory


class TestCategorySignal(TestCase):
    def test_creating_user_creates_default_categories(self) -> None:
        user = UserFactory.create()

        self.assertEqual(Category.objects.filter(user=user).count(), 6)

    def test_default_categories_match_expected_names_and_types(self) -> None:
        user = UserFactory.create()

        expected = [
            ("Wynagrodzenie", "INCOME"),
            ("Samochód", "EXPENSE"),
            ("Jedzenie", "EXPENSE"),
            ("Subskrypcje", "EXPENSE"),
            ("Opłaty", "EXPENSE"),
            ("Inne", "EXPENSE"),
        ]

        actual = list(Category.objects.filter(user=user).values_list("name", "type"))

        self.assertEqual(actual, expected)

    def test_default_categories_assigned_to_creating_user(self) -> None:
        user = UserFactory.create()

        categories = Category.objects.filter(user=user)

        self.assertEqual(categories.count(), 6)
        self.assertTrue(all(c.user == user for c in categories))

    def test_updating_existing_user_does_not_duplicate_categories(self) -> None:
        user = UserFactory.create()

        user.first_name = "new name"
        user.save()

        self.assertEqual(Category.objects.filter(user=user).count(), 6)

    def test_two_users_get_independent_category_sets(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()

        self.assertEqual(Category.objects.filter(user=user1).count(), 6)
        self.assertEqual(Category.objects.filter(user=user2).count(), 6)
        self.assertEqual(Category.objects.all().count(), 12)
