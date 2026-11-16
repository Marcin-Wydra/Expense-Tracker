from django.test import TestCase
from django.urls import reverse

from budgets.factories import BudgetFactory
from budgets.models import Budget
from categories.factories import CategoryFactory
from users.factories import UserFactory


class TestBudgetViews(TestCase):
    def test_redirect_if_not_logged_in(self) -> None:
        response = self.client.get(reverse("budget_list"))
        self.assertRedirects(response, "/users/login/?next=/budgets/")

    def test_user_cannot_update_other_users_bugets(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()

        budget = BudgetFactory.create(user=user2)

        self.client.force_login(user1)
        response = self.client.post(reverse("budget_update", kwargs={"pk": budget.pk}))
        self.assertEqual(response.status_code, 404)

    def test_create_budget_post_assigns_budget_to_logged_in_user(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user)
        self.client.force_login(user)

        self.client.post(
            reverse("add_budget"),
            {
                "category": category.id,
                "amount": "100.00",
                "year": 2025,
                "month": 6,
            },
        )

        self.assertEqual(Budget.objects.first().user, user)

    def test_budget_list_returns_only_current_users_budgets(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()
        BudgetFactory.create(user=user1, month=6, year=2025)
        BudgetFactory.create(user=user2, month=6, year=2025)

        self.client.force_login(user1)
        response = self.client.get(reverse("budget_list") + "?month=6&year=2025")

        budgets = response.context["budgets"]
        self.assertEqual(budgets.count(), 1)
        self.assertEqual(budgets.first().user, user1)
