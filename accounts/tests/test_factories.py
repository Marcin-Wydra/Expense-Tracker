from django.contrib.auth import get_user_model
from django.test import TestCase

from ..factories import AccountFactory
from ..models import Account

User = get_user_model()


class AccountFactoryTests(TestCase):
    def test_creates_account_in_database(self) -> None:
        account = AccountFactory.create()

        self.assertIsInstance(account, Account)
        self.assertEqual(Account.objects.count(), 1)

    def test_create_account_batch_using_factory(self) -> None:
        account = AccountFactory.create_batch(10)

        self.assertEqual(len(account), 10)
        self.assertEqual(Account.objects.count(), 10)

    def test_account_is_connected_to_user(self) -> None:
        account = AccountFactory.create()

        self.assertIsInstance(account.user, User)

    def test_create_account_with_custom_name(self) -> None:
        account = AccountFactory.create(name="Account")

        self.assertEqual(account.name, "Account")

    def test_account_name_is_not_empty(self) -> None:
        account = AccountFactory.create()

        self.assertIsNotNone(account.name)
