from celery import shared_task
from budgets.services import (
    check_budget_alerts,
    send_monthly_reports,
)


@shared_task
def notified_task(user_id, year, month, category_id):
    check_budget_alerts(user_id, year, month, category_id)


@shared_task
def send_monthly_report_task():
    send_monthly_reports()
