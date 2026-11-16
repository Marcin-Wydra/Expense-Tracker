from datetime import date
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from accounts.factories import AccountFactory
from goals.factories import GoalFactory
from transactions.models import Transaction
from users.factories import UserFactory


class TestCreateGoalContributionView(TestCase):
    def test_create_contribution_requires_login(self) -> None:
        response = self.client.get(reverse("goal_contribution"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_create_contribution_also_creates_matching_transaction(self) -> None:
        user = UserFactory.create()
        goal = GoalFactory.create(user=user)
        account = AccountFactory.create(user=user)

        self.client.force_login(user)
        self.client.post(
            reverse("goal_contribution"),
            {
                "amount": "50",
                "date": date.today(),
                "goal": goal.pk,
                "account": account.pk,
            },
        )

        transaction = Transaction.objects.get(user=user)
        self.assertEqual(transaction.amount, Decimal("50"))
        self.assertEqual(transaction.date, date.today())
        self.assertEqual(transaction.account, account)
        self.assertEqual(transaction.category.name, "Goal Contribution")

    def test_create_contribution_goal_and_account_limited_to_current_user(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()
        GoalFactory.create(user=user1)
        other_goal = GoalFactory.create(user=user2)
        other_account = AccountFactory.create(user=user2)

        self.client.force_login(user1)
        response = self.client.get(reverse("goal_contribution"))

        self.assertNotIn(other_goal, response.context["form"].fields["goal"].queryset)
        self.assertNotIn(
            other_account, response.context["form"].fields["account"].queryset
        )
