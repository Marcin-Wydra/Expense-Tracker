from django.test import TestCase
from django.urls import reverse

from categories.factories import CategoryFactory
from categories.models import Category
from users.factories import UserFactory


class TestCategoryView(TestCase):
    def test_create_category_requires_login(self) -> None:
        response = self.client.get(reverse("category"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_create_category_sets_current_user(self) -> None:
        user = UserFactory.create()

        self.client.force_login(user)
        self.client.post(reverse("category"), {"name": "food", "type": "EXPENSE"})

        category = Category.objects.get(name="food")
        self.assertEqual(category.user, user)

    def test_create_category_context_only_current_user_categories(self) -> None:
        user1 = UserFactory.create()
        UserFactory.create()

        self.client.force_login(user1)
        response = self.client.get(reverse("category"))

        self.assertEqual(
            list(response.context["categories"]),
            list(Category.objects.filter(user=user1)),
        )

    def test_delete_category_requires_login(self) -> None:
        category = CategoryFactory.create()

        response = self.client.post(
            reverse("delete_category", kwargs={"pk": category.pk})
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_delete_category_other_user_returns_404(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()
        category = CategoryFactory.create(user=user1)

        self.client.force_login(user2)

        response = self.client.post(
            reverse("delete_category", kwargs={"pk": category.pk})
        )

        self.assertEqual(response.status_code, 404)

    def test_update_category_other_user_returns_404(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()

        category = CategoryFactory.create(user=user1)
        self.client.force_login(user2)

        response = self.client.post(
            reverse("update_category", kwargs={"pk": category.pk})
        )

        self.assertEqual(response.status_code, 404)

    def test_update_category_requires_login(self) -> None:
        category = CategoryFactory.create()

        response = self.client.post(
            reverse("update_category", kwargs={"pk": category.pk})
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_delete_category_success_deletes_and_redirects(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user)

        self.client.force_login(user)
        response = self.client.post(
            reverse("delete_category", kwargs={"pk": category.pk})
        )

        self.assertRedirects(response, reverse("category"))
        self.assertFalse(Category.objects.filter(pk=category.pk).exists())

    def test_update_category_success_updates_and_redirects(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user, name="old name", type="EXPENSE")

        self.client.force_login(user)
        response = self.client.post(
            reverse("update_category", kwargs={"pk": category.pk}),
            {"name": "new name", "type": "INCOME"},
        )

        self.assertRedirects(response, reverse("category"))
        category.refresh_from_db()
        self.assertEqual(category.name, "new name")
        self.assertEqual(category.type, "INCOME")

    def test_create_category_invalid_data_does_not_create_category(self) -> None:
        user = UserFactory.create()

        self.client.force_login(user)
        response = self.client.post(
            reverse("category"), {"name": "", "type": "EXPENSE"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Category.objects.filter(name="").exists())
        self.assertFalse(response.context["form"].is_valid())
