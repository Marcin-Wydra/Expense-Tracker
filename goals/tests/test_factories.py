from django.test import TestCase

from goals.factories import GoalFactory
from users.factories import UserFactory
from ..models import Goal


class TestGoal(TestCase):
    def test_create_goal_using_factory(self) -> None:
        goal = GoalFactory.create()

        self.assertIsInstance(goal, Goal)
        self.assertEqual(Goal.objects.count(), 1)

    def test_create_goal_batch_using_factory(self) -> None:
        goal = GoalFactory.create_batch(10)

        self.assertEqual(len(goal), 10)
        self.assertEqual(Goal.objects.count(), 10)

    def test_goal_has_user(self) -> None:
        user = UserFactory.create()
        goal = GoalFactory.create(user=user)

        self.assertEqual(goal.user, user)

    def test_str_representation(self) -> None:
        goal = GoalFactory.create(name="My Goal")
        self.assertEqual(str(goal), "My Goal")

    def test_deleting_user_deletes_goal(self) -> None:
        user = UserFactory.create()
        GoalFactory.create(user=user)

        user.delete()
        self.assertEqual(Goal.objects.count(), 0)
