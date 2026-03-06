from django.db import models
from categories.models import Category
from budgets.models import Budget


# Create your models here.
class BudgetCategory(models.Model):
    limit_amount = models.FloatField()
    budget = models.ForeignKey(
        Budget,
        on_delete=models.CASCADE,
        related_name="budget_categories",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="category_budgets",
    )
