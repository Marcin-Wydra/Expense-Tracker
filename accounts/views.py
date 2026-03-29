from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView
from .forms import AccountForm
from .models import Account


class AccountListView(LoginRequiredMixin, ListView):
    model = Account
    template_name = "accounts/accounts.html"
    context_object_name = "accounts"

    def get_queryset(self):
        return Account.objects.filter(user=self.request.user)


@login_required
def add_account(request):
    if request.method == "POST":
        form = AccountForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data["name"]
            user = request.user
            account = Account(user=user, name=name)
            account.save()

            return redirect("account")

    else:
        form = AccountForm()

    return render(request, "accounts/add_account.html", {"form": form})


@login_required
def edit_account(request, pk):
    account = get_object_or_404(Account, pk=pk, user=request.user)

    if request.method == "POST":
        form = AccountForm(request.POST, instance=account)
        if form.is_valid():
            form.save()

            return redirect("account")

    else:
        form = AccountForm(instance=account)

        return render(request, "accounts/add_account.html", {"form": form})


@login_required
def delete_account(request, pk):
    account = get_object_or_404(Account, pk=pk, user=request.user)

    if request.method == "POST":
        account.delete()

    return redirect("account")
