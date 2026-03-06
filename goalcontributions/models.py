from django.db import models

from goals.models import Goal


# Create your models here.
class GoalContribution(models.Model):
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    goal = models.ForeignKey(
        Goal, on_delete=models.SET_NULL, null=True, related_name="goal_contribution"
    )
