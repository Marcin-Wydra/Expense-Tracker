from django.test import TestCase

from users.factories import UserFactory
from users.tests.test_factories import User
from ..factories import AccountFactory
from ..models import Account


class AccountFactoryTests(TestCase):
    def test_creates_account_in_database(self):
        account = AccountFactory.create()

        self.assertIsInstance(account, Account)
        self.assertEqual(Account.objects.count(), 1)

    def test_create_account_batch_using_factory(self):
        account = AccountFactory.create_batch(10)

        self.assertEqual(len(account), 10)
        self.assertEqual(Account.objects.count(), 10)

    def test_account_is_connected_to_user(self):
        account = AccountFactory.create()

        self.assertIsNotNone(account.user)

    def test_account_is_connected_to_one_user(self):
        account = AccountFactory.create()
        account.user

        self.assertIsInstance(account.user, User)

    def test_one_user_has_many_accounts(self):
        user = UserFactory.create()
        AccountFactory.create_batch(10, user=user)

        self.assertEqual(user.accounts.count(), 10)

    def test_delete_user_deletes_account(self):
        user = UserFactory.create()
        AccountFactory.create(user=user)

        user.delete()

        self.assertEqual(Account.objects.count(), 0)

    def test_create_account_with_custom_name(self):
        account = AccountFactory.create(name="Account")

        self.assertEqual(account.name, "Account")

    def test_account_name_is_not_empty(self):
        account = AccountFactory.create()

        self.assertIsNotNone(account.name)
