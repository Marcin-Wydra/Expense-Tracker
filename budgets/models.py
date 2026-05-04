from django.contrib.auth.models import User
from django.db import models
from categories.models import Category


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
