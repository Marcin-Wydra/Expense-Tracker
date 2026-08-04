from django.contrib.auth.models import User
from django.db import models


class Category(models.Model):
    class CategoryType(models.TextChoices):
        INCOME = "INCOME", "Income"
        EXPENSE = "EXPENSE", "Expense"

    name = models.CharField(max_length=100)
    type = models.CharField(
        max_length=7,
        choices=CategoryType.choices,
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="user_category",
        null=True,
        blank=True,
    )

    keyword = models.JSONField(default=list)

    def __str__(self) -> str:
        return str(self.name)
