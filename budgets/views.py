from datetime import date
from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.forms import BaseModelForm
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, ListView, UpdateView

from budgets.forms import BudgetForm
from budgets.models import Budget
from budgets.utils import rollover_budget
from categories.models import Category


class CreateBudget(LoginRequiredMixin, CreateView):
    model = Budget
    form_class = BudgetForm
    success_url = reverse_lazy("budget_list")
    template_name = "budgets/add_budget.html"

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        user = self.request.user
        form.instance.user = user
        return super().form_valid(form)

    def get_form(self, form_class: BaseModelForm | None = None) -> BaseModelForm:
        form = super().get_form(form_class)
        form.fields["category"].queryset = Category.objects.filter(
            user=self.request.user
        )
        return form


class BudgetList(LoginRequiredMixin, ListView):
    model = Budget
    template_name = "budgets/budget_list.html"
    context_object_name = "budgets"

    def _get_period(self) -> tuple[int, int]:
        today = date.today()
        try:
            month = int(self.request.GET["month"])
            year = int(self.request.GET["year"])
            if not (1 <= month <= 12):
                raise ValueError
        except (KeyError, ValueError):
            month, year = today.month, today.year
        return month, year

    def get_queryset(self) -> QuerySet:
        month, year = self._get_period()
        return Budget.objects.filter(user=self.request.user, month=month, year=year)

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        ctx: dict[str, Any] = super().get_context_data(**kwargs)
        month, year = self._get_period()

        if month == 1:
            prev_month, prev_year = 12, year - 1
        else:
            prev_month, prev_year = month - 1, year

        if month == 12:
            next_month, next_year = 1, year + 1
        else:
            next_month, next_year = month + 1, year

        ctx["month"] = month
        ctx["year"] = year
        ctx["month_label"] = date(year, month, 1).strftime("%B %Y")
        ctx["prev_url"] = f"?month={prev_month}&year={prev_year}"
        ctx["next_url"] = f"?month={next_month}&year={next_year}"
        return ctx


class UpdateBudget(LoginRequiredMixin, UpdateView):
    model = Budget
    form_class = BudgetForm
    success_url = reverse_lazy("budget_list")
    template_name = "budgets/add_budget.html"

    def get_queryset(self) -> QuerySet:
        return Budget.objects.filter(user=self.request.user)

    def get_form(self, form_class: BaseModelForm | None = None) -> BaseModelForm:
        form = super().get_form(form_class)
        form.fields["category"].queryset = Category.objects.filter(
            user=self.request.user
        )
        return form


class RollBudget(LoginRequiredMixin, View):
    def post(self, request: HttpRequest) -> JsonResponse:
        import json

        try:
            body = json.loads(request.body)
            month = int(body["month"])
            year = int(body["year"])
            if not (1 <= month <= 12):
                raise ValueError
        except (KeyError, ValueError, json.JSONDecodeError):
            today = date.today()
            month, year = today.month, today.year

        created, skipped = rollover_budget(user=request.user, year=year, month=month)
        return JsonResponse({"created": created, "skipped": skipped})


# View
# pobranie current period
# pobirasz sobie budzet z miesiaca wczesniej current_period - 1
# przechodzisz przez wszsytkie
# tworzysz kopie z current_period
# objects.update_or_create(...)
