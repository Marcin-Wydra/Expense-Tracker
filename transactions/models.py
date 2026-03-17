from django.contrib.auth.models import User
from django.db import models

from categories.models import Category
from accounts.models import Account


class TransactionType(models.TextChoices):
    INCOME = "INCOME", "Income"
    EXPENSE = "EXPENSE", "Expense"


class Transaction(models.Model):
    type = models.CharField(
        max_length=7,
        choices=TransactionType.choices,
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    description = models.TextField(
        max_length=250,
        blank=True,
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="transactions",
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        null=True,
    )

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name="transactions",
    )
