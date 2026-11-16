from decimal import Decimal

from django.contrib.auth.models import User
from django.db import models
from django.db.models import Sum


class Goal(models.Model):
    name = models.CharField(max_length=100)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="user_goal",
    )

    def __str__(self) -> str:
        return str(self.name)

    def current_amount(self) -> Decimal | int:
        return self.contributions.aggregate(total=Sum("amount"))["total"] or 0

    def progress(self) -> int:
        return int((self.current_amount() / self.target_amount) * 100)
