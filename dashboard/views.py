from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render
from transactions.models import Transaction


@login_required
def index(request):
    user = request.user
    now = timezone.now()

    transactions = Transaction.objects.filter(
        user=user, date__year=now.year, date__month=now.month
    )

    income = (
        transactions.filter(category__type="INCOME").aggregate(total=Sum("amount"))[
            "total"
        ]
        or 0
    )

    expense = (
        transactions.filter(category__type="EXPENSE").aggregate(total=Sum("amount"))[
            "total"
        ]
        or 0
    )

    balance = income - expense

    context = {
        "income": income,
        "expense": expense,
        "balance": balance,
        "transactions": transactions.select_related("category").order_by("-date")[:5],
    }

    return render(request, "dashboard/index.html", context)
