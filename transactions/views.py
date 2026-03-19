from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from accounts.models import Account
from categories.models import Category
from transactions.forms import TransactionForm


@login_required
def add_transaction(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)

        form.fields["category"].queryset = Category.objects.filter(user=request.user)
        form.fields["account"].queryset = Account.objects.filter(user=request.user)

        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()

            return redirect("transactions")
    else:
        form = TransactionForm()

    return render(request, "add_transaction.html", {"form": form})
