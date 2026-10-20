from celery import shared_task
from budgets.services import check_budget_alerts


@shared_task
def notified_task(user_id, year, month, category_id):
    check_budget_alerts(user_id, year, month, category_id)
