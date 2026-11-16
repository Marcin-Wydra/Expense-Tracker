from accounts.models import Account
from categories.models import Category
from django.contrib.auth.models import User
from django.test import TestCase

from transactions.factories import TransactionFactory
from transactions.models import Transaction


class TransactionFactoryTests(TestCase):
    def test_create_transaction_using_factory(self) -> None:
        transaction = TransactionFactory.create()

        self.assertIsInstance(transaction, Transaction)
        self.assertEqual(Transaction.objects.count(), 1)

    def test_create_transaction_batch_using_factory(self) -> None:
        transactions = TransactionFactory.create_batch(10)

        self.assertEqual(len(transactions), 10)
        self.assertEqual(Transaction.objects.count(), 10)

    def test_transaction_has_user_category_account(self) -> None:
        transaction = TransactionFactory.create()

        self.assertIsInstance(transaction.user, User)
        self.assertIsInstance(transaction.category, Category)
        self.assertIsInstance(transaction.account, Account)
