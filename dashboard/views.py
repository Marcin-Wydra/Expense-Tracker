from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils import timezone
from django.db.models import Sum
from django.views.generic import TemplateView
from goals.models import Goal
from transactions.models import Transaction


class IndexView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context: dict[str, Any] = super().get_context_data(**kwargs)
        user = self.request.user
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
            transactions.filter(category__type="EXPENSE").aggregate(
                total=Sum("amount")
            )["total"]
            or 0
        )

        goals = Goal.objects.filter(user=self.request.user)

        balance = income - expense

        context["income"] = income
        context["expense"] = expense
        context["balance"] = balance
        context["transactions"] = transactions.select_related("category").order_by(
            "-date"
        )[:5]
        context["goals"] = goals

        return context


class HomeView(TemplateView):
    template_name = "home.html"
