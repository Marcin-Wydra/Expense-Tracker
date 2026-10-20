from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import transaction
from typing import Any

from transactions.models import Transaction
from budgets.tasks import notified_task


@receiver(post_save, sender=Transaction)
def trigger_budget_alerts(
    sender: type[Transaction], instance: Transaction, created: bool, **kwargs: Any
) -> None:
    if created:
        user_id = instance.user_id
        category_id = instance.category_id
        year = instance.date.year
        month = instance.date.month
        transaction.on_commit(
            lambda: notified_task.delay(user_id, year, month, category_id)
        )
