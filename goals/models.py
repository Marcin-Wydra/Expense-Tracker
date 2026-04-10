from django.contrib.auth.models import User
from django.db import models


class Goal(models.Model):
    name = models.CharField(max_length=100)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="user_goal",
    )

    def __str__(self):
        return self.name
