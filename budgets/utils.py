from django.contrib.auth.models import User
from datetime import date
from budgets.models import Budget


def rollover_budget(user: User, year: int, month: int) -> tuple[int, int]:
    if month == 12:
        next_month = 1
        next_year = year + 1
    else:
        next_month = month + 1
        next_year = year

    current_budgets = Budget.objects.filter(user=user, year=year, month=month)

    created = 0
    skipped = 0

    for budget in current_budgets:
        _, was_created = Budget.objects.get_or_create(
            user=user,
            year=next_year,
            month=next_month,
            category=budget.category,
            defaults={"amount": budget.amount},
        )
        if was_created:
            created += 1
        else:
            skipped += 1

    return created, skipped


def get_month_range(year: int, month: int) -> tuple[date, date]:
    beginning_of_month = date(year, month, 1)
    if month == 12:
        end_of_month = date(year + 1, 1, 1)
    else:
        end_of_month = date(year, month + 1, 1)
    return (beginning_of_month, end_of_month)


def get_previous_month(today: date) -> tuple[int, int]:
    if today.month == 1:
        month = 12
        year = today.year - 1
    else:
        month = today.month - 1
        year = today.year
    return (year, month)
