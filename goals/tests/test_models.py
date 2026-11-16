from decimal import Decimal

from django.test import TestCase

from goalcontributions.factories import GoalContributionsFactory
from goals.factories import GoalFactory


class TestGoalModel(TestCase):
    def test_current_amount_sums_contributions(self) -> None:
        goal = GoalFactory.create(target_amount=Decimal("100"))
        GoalContributionsFactory.create(goal=goal, amount=Decimal("30"))
        GoalContributionsFactory.create(goal=goal, amount=Decimal("20"))

        self.assertEqual(goal.current_amount(), Decimal("50"))

    def test_current_amount_zero_without_contributions(self) -> None:
        goal = GoalFactory.create()

        self.assertEqual(goal.current_amount(), 0)

    def test_progress_percentage_calculation(self) -> None:
        goal = GoalFactory.create(target_amount=Decimal("200"))
        GoalContributionsFactory.create(goal=goal, amount=Decimal("50"))

        self.assertEqual(goal.progress(), 25)

    def test_progress_zero_without_contributions(self) -> None:
        goal = GoalFactory.create(target_amount=Decimal("200"))

        self.assertEqual(goal.progress(), 0)
