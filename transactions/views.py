import os
import uuid
from typing import Any
from django.conf import settings

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.forms import BaseModelForm
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, ListView
from transactions.tasks import import_csv_task

from accounts.models import Account
from categories.models import Category
from transactions.forms import TransactionForm, CSVUploadForm
from transactions.models import Transaction


class CreateTransaction(LoginRequiredMixin, CreateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "transactions/add_transaction.html"
    success_url = reverse_lazy("transactions")

    def get_form(self, form_class: BaseModelForm | None = None) -> BaseModelForm:
        form = super().get_form(form_class)
        form.fields["category"].queryset = Category.objects.filter(
            user=self.request.user
        )
        form.fields["account"].queryset = Account.objects.filter(user=self.request.user)
        return form

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        form.instance.user = self.request.user
        type = form.instance.category.type
        amount = form.instance.amount
        if type == "EXPENSE":
            form.instance.amount = -amount
        return super().form_valid(form)


class TransactionList(LoginRequiredMixin, ListView):
    model = Transaction
    template_name = "transactions/transactions.html"
    context_object_name = "transactions"

    def get_queryset(self) -> QuerySet:
        transactions = Transaction.objects.select_related("account", "category").filter(
            user=self.request.user
        )

        account = self.request.GET.get("account")

        if account:
            transactions = transactions.filter(account=account)

        search = self.request.GET.get("search")
        type = self.request.GET.get("type")
        min_amount = self.request.GET.get("min_amount")
        max_amount = self.request.GET.get("max_amount")
        sort_by = self.request.GET.get("sort_by")

        if search:
            transactions = transactions.filter(description__icontains=search)

        if type:
            transactions = transactions.filter(category__type=type)

        if min_amount:
            transactions = transactions.filter(amount__gte=min_amount)

        if max_amount:
            transactions = transactions.filter(amount__lte=max_amount)

        if sort_by:
            transactions = transactions.order_by(sort_by)
        else:
            transactions = transactions.order_by("-date")

        return transactions

    def get_context_data(
        self, *, object_list: Any = None, **kwargs: Any
    ) -> dict[str, Any]:
        context: dict[str, Any] = super().get_context_data(**kwargs)
        context["accounts"] = Account.objects.filter(user=self.request.user)
        return context


class ImportTransactions(LoginRequiredMixin, View):
    def get(self, request: HttpRequest) -> HttpResponse:
        form = CSVUploadForm()
        form.fields["account"].queryset = Account.objects.filter(user=request.user)

        return render(request, "transactions/add_csv.html", {"form": form})

    def post(self, request: HttpRequest) -> HttpResponse:
        form = CSVUploadForm(request.POST, request.FILES)
        form.fields["account"].queryset = Account.objects.filter(user=request.user)

        if form.is_valid():
            uploaded_file = form.cleaned_data["file"]
            account = form.cleaned_data["account"]

            file_name = f"import_{uuid.uuid4()}.csv"
            file_path = os.path.join(settings.MEDIA_ROOT, file_name)
            os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
            with open(file_path, "wb") as f:
                for chunk in uploaded_file.chunks():
                    f.write(chunk)

            import_csv_task.delay(file_path, account.id, request.user.id)

            return redirect("transactions")

        return render(request, "transactions/add_csv.html", {"form": form})
