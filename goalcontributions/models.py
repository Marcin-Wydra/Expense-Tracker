from django.db import models

from goals.models import Goal


class GoalContribution(models.Model):
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    goal = models.ForeignKey(
        Goal, on_delete=models.CASCADE, related_name="contributions"
    )

    def __str__(self):
        return f"{self.amount} zł -> {self.goal.name}"
