from django.test import TestCase
from django.urls import reverse

from goals.models import Goal
from users.factories import UserFactory


class TestCreateGoalView(TestCase):
    def test_create_goal_requires_login(self) -> None:
        response = self.client.get(reverse("add_goal"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_create_goal_sets_current_user(self) -> None:
        user = UserFactory.create()

        self.client.force_login(user)
        self.client.post(
            reverse("add_goal"), {"name": "Vacation", "target_amount": "500"}
        )

        goal = Goal.objects.get(name="Vacation")
        self.assertEqual(goal.user, user)

    def test_create_goal_invalid_data_does_not_create(self) -> None:
        user = UserFactory.create()

        self.client.force_login(user)
        response = self.client.post(
            reverse("add_goal"), {"name": "", "target_amount": "500"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Goal.objects.count(), 0)
        self.assertFalse(response.context["form"].is_valid())
