from django.db import models
from categories.models import Category


# Create your models here.
class BudgetCategory(models.Model):
    limit_amount = models.FloatField()
    budget = models.ForeignKey(
        "budgets.Budgets",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="budget_category",
    )
