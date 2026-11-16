from django.db import IntegrityError, transaction as db_transaction
from django.test import TestCase

from accounts.factories import AccountFactory
from categories.factories import CategoryFactory
from transactions.factories import TransactionFactory
from transactions.models import Transaction
from users.factories import UserFactory


class TestTransactionModel(TestCase):
    def test_import_hash_unique_constraint_raises_integrity_error(self) -> None:
        TransactionFactory.create(import_hash="abc123")

        with self.assertRaises(IntegrityError):
            with db_transaction.atomic():
                TransactionFactory.create(import_hash="abc123")

    def test_import_hash_allows_multiple_null_values(self) -> None:
        TransactionFactory.create(import_hash=None)
        TransactionFactory.create(import_hash=None)

        self.assertEqual(Transaction.objects.count(), 2)

    def test_deleting_category_sets_transaction_category_null(self) -> None:
        category = CategoryFactory.create()
        transaction = TransactionFactory.create(category=category)

        category.delete()
        transaction.refresh_from_db()

        self.assertIsNone(transaction.category)

    def test_deleting_account_deletes_transaction(self) -> None:
        account = AccountFactory.create()
        TransactionFactory.create(account=account)

        account.delete()

        self.assertEqual(Transaction.objects.count(), 0)

    def test_deleting_user_deletes_transaction(self) -> None:
        user = UserFactory.create()
        TransactionFactory.create(user=user)

        user.delete()

        self.assertEqual(Transaction.objects.count(), 0)
