from django.test import TestCase
from django.urls import reverse

from categories.factories import CategoryFactory
from categories.models import Category
from users.factories import UserFactory


class TestCategoryView(TestCase):
    def test_create_category_requires_login(self):
        response = self.client.get(reverse("category"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_create_category_sets_current_user(self):
        user = UserFactory.create()

        self.client.force_login(user)
        self.client.post(reverse("category"), {"name": "food", "type": "EXPENSE"})

        category = Category.objects.get(name="food")
        self.assertEqual(category.user, user)

    def test_create_category_context_only_current_user_categories(self):
        user1 = UserFactory.create()
        UserFactory.create()

        self.client.force_login(user1)
        response = self.client.get(reverse("category"))

        self.assertEqual(
            list(response.context["categories"]),
            list(Category.objects.filter(user=user1)),
        )

    def test_delete_category_requires_login(self):
        category = CategoryFactory.create()

        response = self.client.post(
            reverse("delete_category", kwargs={"pk": category.pk})
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)
