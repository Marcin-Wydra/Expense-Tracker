from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from accounts.models import Account
from categories.models import Category
from transactions.forms import TransactionForm, CSVUploadForm
from transactions.models import Transaction


class CreateTransaction(LoginRequiredMixin, CreateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "transactions/add_transaction.html"
    success_url = reverse_lazy("transactions")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["category"].queryset = Category.objects.filter(
            user=self.request.user
        )
        form.fields["account"].queryset = Account.objects.filter(user=self.request.user)
        return form

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


@login_required
def add_transaction(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)

        form.fields["category"].queryset = Category.objects.filter(user=request.user)
        form.fields["account"].queryset = Account.objects.filter(user=request.user)

        if form.is_valid():
            form.instance.user = request.user
            form.save()

            return redirect("transactions")
    else:
        form = TransactionForm()
        form.fields["category"].queryset = Category.objects.filter(user=request.user)
        form.fields["account"].queryset = Account.objects.filter(user=request.user)

    return render(request, "transactions/add_transaction.html", {"form": form})


@login_required
def view_transactions(request):
    transactions = Transaction.objects.filter(user=request.user)

    search = request.GET.get("search")
    type = request.GET.get("type")
    min_amount = request.GET.get("min_amount")
    max_amount = request.GET.get("max_amount")
    sort_by = request.GET.get("sort_by")

    if search:
        transactions = transactions.filter(description__icontains=search)

    if type:
        transactions = transactions.filter(type=type)

    if min_amount:
        transactions = transactions.filter(amount__gte=min_amount)

    if max_amount:
        transactions = transactions.filter(amount__lte=max_amount)

    if sort_by:
        transactions = transactions.order_by(sort_by)
    else:
        transactions = transactions.order_by("-date")

    return render(
        request, "transactions/transactions.html", {"transactions": transactions}
    )


# TODO
@login_required
def import_transactions(request):
    if request.method == "POST":
        form = CSVUploadForm(request.POST, request.FILES)

        if form.is_valid():
            _ = form.cleaned_data["file"]
            return redirect("transactions")
    else:
        form = CSVUploadForm()

    return render(request, "transactions/add_csv.html", {"form": form})
