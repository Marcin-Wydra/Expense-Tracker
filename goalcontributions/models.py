from django.db import models
from accounts.models import Account
from goals.models import Goal


class GoalContribution(models.Model):
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    goal = models.ForeignKey(
        Goal, on_delete=models.CASCADE, related_name="contributions"
    )
    account = models.ForeignKey(
        Account,
        on_delete=models.SET_NULL,
        related_name="goal_contributions",
        null=True,
        blank=True,
    )

    def __str__(self) -> str:
        return f"{self.amount} zł -> {self.goal.name}"
