from datetime import date

from celery import shared_task
from budgets.services import (
    check_budget_alerts,
    send_monthly_reports,
)
from budgets.utils import get_previous_month


@shared_task
def notified_task(user_id: int, year: int, month: int, category_id: int | None) -> None:
    check_budget_alerts(user_id, year, month, category_id)


@shared_task
def send_monthly_report_task() -> None:
    today = date.today()
    year, month = get_previous_month(today)
    send_monthly_reports(year, month)
