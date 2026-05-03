from django.contrib.auth.models import User
from django.db import models


class Budget(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="budgets",
    )
    period = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "period")
