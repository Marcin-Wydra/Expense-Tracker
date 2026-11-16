import tempfile
from datetime import date
from decimal import Decimal
from unittest.mock import MagicMock, patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from accounts.factories import AccountFactory
from categories.factories import CategoryFactory
from transactions.factories import TransactionFactory
from transactions.models import Transaction
from users.factories import UserFactory


class TestCreateTransactionView(TestCase):
    def test_create_transaction_requires_login(self) -> None:
        response = self.client.get(reverse("add_transaction"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_create_transaction_expense_amount_stored_as_negative(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user, type="EXPENSE")
        account = AccountFactory.create(user=user)

        self.client.force_login(user)
        self.client.post(
            reverse("add_transaction"),
            {
                "amount": "50",
                "date": date.today(),
                "description": "groceries",
                "category": category.pk,
                "account": account.pk,
            },
        )

        transaction = Transaction.objects.get(description="groceries")
        self.assertEqual(transaction.amount, Decimal("-50"))

    def test_create_transaction_income_amount_stays_positive(self) -> None:
        user = UserFactory.create()
        category = CategoryFactory.create(user=user, type="INCOME")
        account = AccountFactory.create(user=user)

        self.client.force_login(user)
        self.client.post(
            reverse("add_transaction"),
            {
                "amount": "50",
                "date": date.today(),
                "description": "salary",
                "category": category.pk,
                "account": account.pk,
            },
        )

        transaction = Transaction.objects.get(description="salary")
        self.assertEqual(transaction.amount, Decimal("50"))

    def test_create_transaction_category_and_account_limited_to_current_user(
        self,
    ) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()
        other_category = CategoryFactory.create(user=user2)
        other_account = AccountFactory.create(user=user2)

        self.client.force_login(user1)
        response = self.client.get(reverse("add_transaction"))

        self.assertNotIn(
            other_category, response.context["form"].fields["category"].queryset
        )
        self.assertNotIn(
            other_account, response.context["form"].fields["account"].queryset
        )


class TestTransactionListView(TestCase):
    def test_transaction_list_requires_login(self) -> None:
        response = self.client.get(reverse("transactions"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_transaction_list_only_current_user_transactions(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()
        TransactionFactory.create(user=user1)
        TransactionFactory.create(user=user2)

        self.client.force_login(user1)
        response = self.client.get(reverse("transactions"))

        self.assertEqual(
            list(response.context["transactions"]),
            list(Transaction.objects.filter(user=user1)),
        )

    def test_transaction_list_filters_by_search_type_and_amount_range(self) -> None:
        user = UserFactory.create()
        expense_category = CategoryFactory.create(user=user, type="EXPENSE")
        income_category = CategoryFactory.create(user=user, type="INCOME")

        matching = TransactionFactory.create(
            user=user,
            category=expense_category,
            description="grocery shopping",
            amount=Decimal("30.00"),
        )
        TransactionFactory.create(
            user=user,
            category=income_category,
            description="salary",
            amount=Decimal("30.00"),
        )
        TransactionFactory.create(
            user=user,
            category=expense_category,
            description="grocery shopping",
            amount=Decimal("500.00"),
        )

        self.client.force_login(user)
        response = self.client.get(
            reverse("transactions"),
            {
                "search": "grocery",
                "type": "EXPENSE",
                "min_amount": "10",
                "max_amount": "100",
            },
        )

        self.assertEqual(list(response.context["transactions"]), [matching])


class TestImportTransactionsView(TestCase):
    def test_import_transactions_get_renders_form(self) -> None:
        user = UserFactory.create()

        self.client.force_login(user)
        response = self.client.get(reverse("import_transactions"))

        self.assertEqual(response.status_code, 200)
        self.assertIn("form", response.context)

    @patch("transactions.views.import_csv_task")
    def test_import_transactions_post_valid_file_queues_task_and_redirects(
        self, mock_task: MagicMock
    ) -> None:
        user = UserFactory.create()
        account = AccountFactory.create(user=user)
        csv_file = SimpleUploadedFile(
            "transactions.csv", b"date,amount,description\n", content_type="text/csv"
        )

        with (
            tempfile.TemporaryDirectory() as tmp_dir,
            self.settings(MEDIA_ROOT=tmp_dir),
        ):
            self.client.force_login(user)
            response = self.client.post(
                reverse("import_transactions"),
                {"file": csv_file, "account": account.pk},
            )

        self.assertRedirects(response, reverse("transactions"))
        mock_task.delay.assert_called_once()
        args = mock_task.delay.call_args.args
        self.assertEqual(args[1], account.pk)
        self.assertEqual(args[2], user.pk)

    def test_import_transactions_invalid_form_rerenders(self) -> None:
        user = UserFactory.create()

        self.client.force_login(user)
        response = self.client.post(reverse("import_transactions"), {})

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["form"].is_valid())
