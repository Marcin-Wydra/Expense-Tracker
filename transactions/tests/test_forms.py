from datetime import date

from django.test import TestCase

from accounts.factories import AccountFactory
from categories.factories import CategoryFactory
from transactions.forms import CSVUploadForm, TransactionForm


class TestTransactionForm(TestCase):
    def test_form_valid_data(self) -> None:
        category = CategoryFactory.create()
        account = AccountFactory.create()

        form = TransactionForm(
            data={
                "amount": "10.50",
                "date": date.today(),
                "description": "groceries",
                "category": category.pk,
                "account": account.pk,
            }
        )

        self.assertTrue(form.is_valid())

    def test_form_missing_amount_invalid(self) -> None:
        category = CategoryFactory.create()
        account = AccountFactory.create()

        form = TransactionForm(
            data={
                "amount": "",
                "date": date.today(),
                "category": category.pk,
                "account": account.pk,
            }
        )

        self.assertFalse(form.is_valid())

    def test_form_missing_account_invalid(self) -> None:
        category = CategoryFactory.create()

        form = TransactionForm(
            data={
                "amount": "10.50",
                "date": date.today(),
                "category": category.pk,
            }
        )

        self.assertFalse(form.is_valid())


class TestCSVUploadForm(TestCase):
    def test_form_requires_file_and_account(self) -> None:
        form = CSVUploadForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn("file", form.errors)
        self.assertIn("account", form.errors)
