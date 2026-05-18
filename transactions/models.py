import hashlib

from django.contrib.auth.models import User
from django.db import models

from categories.models import Category
from accounts.models import Account


class Transaction(models.Model):
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    description = models.CharField(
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
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name="transactions",
    )

    import_hash = models.CharField(max_length=64, unique=True, blank=True, null=True)

    def compute_hash(self) -> str:
        raw = "|".join(
            [
                str(self.amount),
                str(self.date),
                str(self.user_id),
                str(self.account_id),
                self.description,
            ]
        )
        return hashlib.sha256(raw.encode()).hexdigest()
