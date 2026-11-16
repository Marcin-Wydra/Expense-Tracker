from django.test import TestCase

from categories.factories import CategoryFactory
from rules.factories import RulesFactory
from rules.services.categorizer import categorize
from transactions.factories import TransactionFactory
from users.factories import UserFactory


class CategorizerRulesTest(TestCase):
    def test_categorizes_transaction_when_keyword_matches(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user)
        RulesFactory.create(keyword=["Biedronka"], user=user, category=category)
        transaction = TransactionFactory.create(
            user=user, category=None, description="Biedronka sklep"
        )

        categorize(transaction, user)
        transaction.refresh_from_db()

        self.assertEqual(transaction.category, category)

    def test_matches_if_any_keyword_in_list_matches(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user, name="Zakupy")
        RulesFactory.create(
            keyword=["Biedronka", "Lidl", "Kaufland"], user=user, category=category
        )

        transaction = TransactionFactory.create(
            user=user, category=None, description="Biedronka sklep"
        )

        categorize(transaction, user)
        transaction.refresh_from_db()

        self.assertEqual(transaction.category, category)

    def test_no_match_leaves_category_unchanged(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user, name="Zakupy")
        RulesFactory.create(keyword=["Biedronka", "Lidl"], user=user, category=category)

        transaction = TransactionFactory.create(
            user=user, category=None, description="Kaufland sklep"
        )

        categorize(transaction, user)
        transaction.refresh_from_db()

        self.assertEqual(transaction.category, None)

    def test_only_users_own_rules_are_considered(self) -> None:
        owner = UserFactory.create()
        other = UserFactory.create()
        category = CategoryFactory.create(user=owner, name="hazard")
        RulesFactory.create(keyword=["casino"], user=owner, category=category)

        transaction = TransactionFactory.create(
            user=other, category=None, description="casino"
        )

        categorize(transaction, other)
        transaction.refresh_from_db()

        self.assertEqual(transaction.category, None)

    def test_stops_after_first_matching_rule(self) -> None:
        user = UserFactory.create()
        category_hazard = CategoryFactory.create(user=user, name="hazard")
        category_shop = CategoryFactory.create(user=user, name="shop")
        RulesFactory.create(keyword=["shop"], user=user, category=category_shop)
        RulesFactory.create(keyword=["casino"], user=user, category=category_hazard)

        transaction = TransactionFactory.create(
            user=user, category=None, description="shop casino"
        )

        categorize(transaction, user)
        transaction.refresh_from_db()

        self.assertEqual(transaction.category, category_shop)
