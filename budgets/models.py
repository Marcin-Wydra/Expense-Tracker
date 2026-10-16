from decimal import Decimal

from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.db.models import Sum

from categories.models import Category
from transactions.models import Transaction


class Budget(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="budgets",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="budgets",
        null=True,
        blank=True,
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    month = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(12)], null=True
    )
    year = models.IntegerField(null=True)
    notified = models.BooleanField
    warning_notified = models.BooleanField(default=False)
    exceeded_notified = models.BooleanField(default=False)

    class Meta:
        unique_together = ("user", "year", "month", "category")

    def spent(self) -> Decimal | int:
        total: Decimal | None = Transaction.objects.filter(
            category=self.category,
            date__year=self.year,
            date__month=self.month,
            user=self.user,
        ).aggregate(total=Sum("amount"))["total"]
        return abs(total or Decimal(0))

    def progress(self) -> int:
        if self.amount == 0:
            return 0
        else:
            return int((self.spent() / self.amount) * 100)
