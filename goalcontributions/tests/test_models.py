from decimal import Decimal

from django.test import TestCase

from accounts.factories import AccountFactory
from goalcontributions.factories import GoalContributionsFactory
from goalcontributions.models import GoalContribution
from goals.factories import GoalFactory


class TestGoalContributionModel(TestCase):
    def test_str(self) -> None:
        goal = GoalFactory.create(name="Vacation")
        contribution = GoalContributionsFactory.create(
            amount=Decimal("100.00"), goal=goal
        )

        self.assertEqual(str(contribution), "100.00 zł -> Vacation")

    def test_amount_max_digits_and_decimal_places(self) -> None:
        field = GoalContribution._meta.get_field("amount")

        self.assertEqual(field.max_digits, 10)
        self.assertEqual(field.decimal_places, 2)

    def test_account_is_optional(self) -> None:
        goal_contribution = GoalContributionsFactory.create(account=None)

        self.assertIsNone(goal_contribution.account)

    def test_one_goal_has_many_contributions(self) -> None:
        goal = GoalFactory.create()
        GoalContributionsFactory.create_batch(3, goal=goal)

        self.assertEqual(goal.contributions.count(), 3)

    def test_one_account_has_many_goal_contributions(self) -> None:
        account = AccountFactory.create()
        GoalContributionsFactory.create_batch(3, account=account)

        self.assertEqual(account.goal_contributions.count(), 3)

    def test_delete_goal_cascades_to_contribution(self) -> None:
        goal = GoalFactory.create()
        GoalContributionsFactory.create(goal=goal)

        goal.delete()

        self.assertEqual(GoalContribution.objects.count(), 0)

    def test_delete_account_sets_contribution_account_null(self) -> None:
        account = AccountFactory.create()
        contribution = GoalContributionsFactory.create(account=account)

        account.delete()
        contribution.refresh_from_db()

        self.assertIsNone(contribution.account)
