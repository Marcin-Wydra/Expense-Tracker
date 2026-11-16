from datetime import date
from decimal import Decimal
from django.test import TestCase

from accounts.factories import AccountFactory
from goalcontributions.factories import GoalContributionsFactory
from goals.factories import GoalFactory
from goals.models import Goal
from ..models import GoalContribution
from accounts.models import Account


class GoalContributionTests(TestCase):
    def test_create_goal_using_factory(self) -> None:
        goalcontribution = GoalContributionsFactory.create()

        self.assertIsInstance(goalcontribution, GoalContribution)
        self.assertEqual(GoalContribution.objects.count(), 1)

    def test_create_goal_contributions_batch_using_factory(self) -> None:
        goalcontributions = GoalContributionsFactory.create_batch(10)

        self.assertEqual(len(goalcontributions), 10)
        self.assertEqual(GoalContribution.objects.count(), 10)

    def test_contribution_has_goal(self) -> None:
        goalcontribution = GoalContributionsFactory.create()

        self.assertIsInstance(goalcontribution.goal, Goal)

    def test_contribution_has_account(self) -> None:
        goalcontribution = GoalContributionsFactory.create()

        self.assertIsInstance(goalcontribution.account, Account)

    def test_amount_is_decimal(self) -> None:
        goalcontribution = GoalContributionsFactory.create()

        self.assertIsInstance(goalcontribution.amount, Decimal)

    def test_date_is_set(self) -> None:
        goalcontribution = GoalContributionsFactory.create()

        self.assertIsInstance(goalcontribution.date, date)

    def test_str_representation_goalcontribution(self) -> None:
        goal = GoalFactory.create(name="Goal")
        goalcontribution = GoalContributionsFactory.create(
            amount=Decimal("12.5"), goal=goal
        )

        self.assertEqual(str(goalcontribution), "12.5 zł -> Goal")

    def test_deleting_goal_deletes_goalcontribution(self) -> None:
        goal = GoalFactory.create()
        GoalContributionsFactory.create(goal=goal)

        goal.delete()

        self.assertEqual(GoalContribution.objects.count(), 0)

    def test_deleting_account_sets_null(self) -> None:
        account = AccountFactory.create()
        contribution = GoalContributionsFactory.create(account=account)

        account.delete()
        contribution.refresh_from_db()
        self.assertIsNone(contribution.account)

    def test_form_valid_with_all_fields(self) -> None:
        goal = GoalFactory.create(name="Goal")
        account = AccountFactory.create(name="Account")
        goalcontribution = GoalContributionsFactory.create(
            amount=Decimal("12.5"), date=date.today(), goal=goal, account=account
        )

        self.assertEqual(goalcontribution.amount, Decimal("12.5"))
        self.assertEqual(goalcontribution.date, date.today())
        self.assertEqual(goalcontribution.goal, goal)
        self.assertEqual(goalcontribution.account, account)
