from decimal import Decimal

from django.contrib.auth.models import User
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
    period = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "period", "category")

    def spent(self) -> Decimal | int:
        return abs(
            Transaction.objects.filter(
                category=self.category,
                date__year=self.period.year,
                date__month=self.period.month,
            ).aggregate(total=Sum("amount"))["total"]
            or 0
        )

    def progress(self) -> int:
        if self.amount == 0:
            return 0
        else:
            return int((self.spent() / self.amount) * 100)
