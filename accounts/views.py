from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.forms import BaseModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .forms import AccountForm
from .models import Account


class AccountListView(LoginRequiredMixin, ListView):
    model = Account
    template_name = "accounts/accounts.html"
    context_object_name = "accounts"

    def get_queryset(self) -> QuerySet:
        return Account.objects.filter(user=self.request.user)


class AccountCreateView(LoginRequiredMixin, CreateView):
    model = Account
    template_name = "accounts/add_account.html"
    form_class = AccountForm
    success_url = reverse_lazy("account")

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        form.instance.user = self.request.user
        return super().form_valid(form)


class AccountUpdateView(LoginRequiredMixin, UpdateView):
    model = Account
    template_name = "accounts/edit_account.html"
    form_class = AccountForm
    success_url = reverse_lazy("account")

    def get_queryset(self) -> QuerySet:
        return Account.objects.filter(user=self.request.user)


class AccountDeleteView(LoginRequiredMixin, DeleteView):
    model = Account
    template_name = "accounts/delete_account.html"
    success_url = reverse_lazy("account")

    def get_queryset(self) -> QuerySet:
        return Account.objects.filter(user=self.request.user)
