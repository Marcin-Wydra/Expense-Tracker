import logging

from django.core.mail import send_mail, get_connection
from django.db.models import Q, Sum
from budgets.models import Budget
from budgets.utils import get_month_range
from transactions.models import Transaction
from django.contrib.auth import get_user_model
from budgets.utils import get_previous_month
from datetime import date
from typing import Any
from decimal import Decimal

logger = logging.getLogger(__name__)

User = get_user_model()


def check_budget_alerts(
    user_id: int, year: int, month: int, category_id: int | None
) -> None:
    budgets = (
        Budget.objects.filter(month=month, year=year, user_id=user_id)
        .filter(Q(exceeded_notified=False) | Q(warning_notified=False))
        .filter(Q(category_id=category_id))
        .select_related("user", "category")
    )
    for budget in budgets:
        if not budget.user.email:
            continue

        budget_progress = budget.progress()
        if budget_progress >= 100 and not budget.exceeded_notified:
            updated = Budget.objects.filter(
                pk=budget.pk, exceeded_notified=False
            ).update(exceeded_notified=True, warning_notified=True)

            if updated:
                send_mail(
                    subject="Exceeded notify",
                    message="You have exceeded your budget for this month",
                    from_email=None,
                    recipient_list=[budget.user.email],
                )

        elif budget_progress >= 80 and not budget.warning_notified:
            updated = Budget.objects.filter(
                pk=budget.pk, warning_notified=False
            ).update(warning_notified=True)

            if updated:
                send_mail(
                    subject="Warning budget spendings",
                    message="Your spendings achieved 80% of your budget",
                    from_email=None,
                    recipient_list=[budget.user.email],
                )


def create_report_data(user_id: int, year: int, month: int) -> None | dict[str, Any]:
    start, end = get_month_range(year, month)
    spendings_per_category = list(
        Transaction.objects.filter(
            user_id=user_id, date__gte=start, date__lt=end, amount__lt=0
        )
        .values("category_id", "category__name")
        .annotate(total=Sum("amount"))
        .order_by("total")
    )

    if not spendings_per_category:
        return None

    total_spent = Decimal(0)

    for row in spendings_per_category:
        total_spent += row["total"]
    total_spent = abs(total_spent)
    return {
        "total_spent": total_spent,
        "top_categories": get_top_categories(spendings_per_category, total_spent),
    }


def get_top_categories(
    spendings_per_category: list[dict[str, Any]], total_spent: Decimal
) -> list[dict[str, Any]]:
    top_categories = []

    for row in spendings_per_category[:3]:
        name = row["category__name"] or "Bez kategorii"
        amount = abs(row["total"])
        share = round(amount / total_spent * 100)
        top_categories.append({"name": name, "amount": amount, "share": share})

    return top_categories


def _build_report_data(data: dict[str, Any]) -> str:
    lines = []
    for i, cat in enumerate(data["top_categories"], start=1):
        lines.append(f"{i}. {cat['name']}: {cat['amount']} zł ({cat['share']}%)")
    return f"Wydatki łącznie: {data['total_spent']} zł.\n\nTop wydatki:\n" + "\n".join(
        lines
    )


def send_monthly_reports(
    year: int | None = None, month: int | None = None
) -> tuple[int, int]:
    if year is None or month is None:
        year, month = get_previous_month(today=date.today())
    users = User.objects.filter(is_active=True).exclude(email="")
    sent, failed = 0, 0

    with get_connection() as connection:
        for user in users.iterator():
            try:
                data = create_report_data(user.id, year, month)
                if data is None:
                    continue
                lines = []
                for i, cat in enumerate(data["top_categories"], start=1):
                    lines.append(
                        f"{i}. {cat['name']}: {cat['amount']} zł ({cat['share']}%)"
                    )
                send_mail(
                    subject=f"Podsumowanie {month}.{year}",
                    message=f"Wydatki łącznie: {data['total_spent']} zł.\n\nTop wydatki:\n"
                    + "\n".join(lines),
                    from_email=None,
                    recipient_list=[user.email],
                    connection=connection,
                )
                sent += 1
            except Exception:
                failed += 1
                logger.exception(
                    "Nie udało się wysłać raportu dla użytkownika %s", user.id
                )

    logger.info(f"Report miesięczne wysłano {sent}, błędy {failed}")
    return sent, failed
