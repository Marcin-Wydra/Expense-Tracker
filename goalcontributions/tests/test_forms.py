from datetime import date

from django.test import TestCase

from accounts.factories import AccountFactory
from goals.factories import GoalFactory
from goalcontributions.forms import GoalContributionsForm


class TestGoalContributionsForm(TestCase):
    def test_form_valid_data(self) -> None:
        goal = GoalFactory.create()
        account = AccountFactory.create()

        form = GoalContributionsForm(
            data={
                "amount": "50",
                "date": date.today(),
                "account": account.pk,
                "goal": goal.pk,
            }
        )

        self.assertTrue(form.is_valid())

    def test_form_missing_amount_invalid(self) -> None:
        goal = GoalFactory.create()

        form = GoalContributionsForm(
            data={"amount": "", "date": date.today(), "goal": goal.pk}
        )

        self.assertFalse(form.is_valid())

    def test_form_missing_goal_invalid(self) -> None:
        form = GoalContributionsForm(data={"amount": "50", "date": date.today()})

        self.assertFalse(form.is_valid())

    def test_form_account_is_optional(self) -> None:
        goal = GoalFactory.create()

        form = GoalContributionsForm(
            data={"amount": "50", "date": date.today(), "goal": goal.pk}
        )

        self.assertTrue(form.is_valid())
