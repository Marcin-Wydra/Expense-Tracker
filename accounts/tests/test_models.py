from django.test import TestCase

from accounts.factories import AccountFactory
from accounts.models import Account
from users.factories import UserFactory


class TestAccountModel(TestCase):
    def test_str(self):
        account = AccountFactory.create(name="Test Account")

        self.assertEqual(str(account), "Test Account")

    def test_names_max_length(self):
        max_length = Account._meta.get_field('name').max_length

        self.assertEqual(max_length, 100)

    def test_one_user_has_many_accounts(self):
        user = UserFactory.create()
        AccountFactory.create_batch(10, user=user)

        self.assertEqual(user.accounts.count(), 10)

    def test_delete_user_deletes_account(self):
        user = UserFactory.create()
        AccountFactory.create(user=user)

        user.delete()

        self.assertEqual(Account.objects.count(), 0)



