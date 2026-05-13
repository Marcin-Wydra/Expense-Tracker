from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.forms import BaseModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from budgets.forms import BudgetForm
from budgets.models import Budget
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

    def get_queryset(self) -> QuerySet:
        return Budget.objects.filter(user=self.request.user)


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


# View
# pobranie current period
# pobirasz sobie budzet z miesiaca wczesniej current_period - 1
# przechodzisz przez wszsytkie
# tworzysz kopie z current_period
# objects.update_or_create(...)
