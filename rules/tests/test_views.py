from django.test import TestCase
from django.urls import reverse

from categories.factories import CategoryFactory
from rules.models import Rule
from users.factories import UserFactory


class TestCreateRuleView(TestCase):
    def test_create_rule_requires_login(self) -> None:
        response = self.client.get(reverse("add_rule"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_create_rule_sets_current_user(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user)

        self.client.force_login(user)
        self.client.post(
            reverse("add_rule"), {"keyword": "food", "category": category.pk}
        )

        rule = Rule.objects.get(keyword=["food"])
        self.assertEqual(rule.user, user)

    def test_create_rule_category_queryset_limited_to_current_user(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()
        CategoryFactory.create(user=user1)
        other_category = CategoryFactory.create(user=user2)

        self.client.force_login(user1)
        response = self.client.get(reverse("add_rule"))

        self.assertNotIn(
            other_category, response.context["form"].fields["category"].queryset
        )
