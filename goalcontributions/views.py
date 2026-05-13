# from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.forms import BaseModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView

from accounts.models import Account
from categories.models import Category
from goalcontributions.forms import GoalContributionsForm
from goalcontributions.models import GoalContribution
from goals.models import Goal
from transactions.models import Transaction


class CreateGoalContribution(LoginRequiredMixin, CreateView):
    model = GoalContribution
    form_class = GoalContributionsForm
    template_name = "goalcontributions/add_contribution.html"
    success_url = reverse_lazy("index")

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        validated_form = super().form_valid(form)
        category, created = Category.objects.get_or_create(name="Goal Contribution")
        transaction = Transaction(
            amount=form.cleaned_data["amount"],
            date=form.cleaned_data["date"],
            user=self.request.user,
            category=category,
            account=form.cleaned_data["account"],
        )
        transaction.save()
        return validated_form

    def get_form(self, form_class: BaseModelForm | None = None) -> BaseModelForm:
        form = super().get_form(form_class)
        form.fields["goal"].queryset = Goal.objects.filter(user=self.request.user)
        form.fields["account"].queryset = Account.objects.filter(user=self.request.user)
        return form
