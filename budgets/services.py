from django.core.mail import send_mail
from django.db.models import Q

from budgets.models import Budget


def check_budget_alerts(user_id, year, month, category_id):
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
