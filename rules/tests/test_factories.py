from django.contrib.auth.models import User
from django.test import TestCase

from categories.models import Category
from rules.factories import RulesFactory
from rules.models import Rule


class RulesFactoryTests(TestCase):
    def test_create_rule_using_factory(self) -> None:
        rule = RulesFactory.create()

        self.assertIsInstance(rule, Rule)
        self.assertEqual(Rule.objects.count(), 1)

    def test_create_rule_batch_using_factory(self) -> None:
        rules = RulesFactory.create_batch(10)

        self.assertEqual(len(rules), 10)
        self.assertEqual(Rule.objects.count(), 10)

    def test_rule_has_user_and_category(self) -> None:
        rule = RulesFactory.create()

        self.assertIsInstance(rule.user, User)
        self.assertIsInstance(rule.category, Category)

    def test_keyword_stores_list_of_strings(self) -> None:
        rule = RulesFactory.create(keyword=["transfer", "payment"])
        rule.refresh_from_db()

        self.assertEqual(rule.keyword, ["transfer", "payment"])
