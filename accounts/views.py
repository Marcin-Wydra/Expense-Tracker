from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import AccountForm
from .models import Account


@login_required
def account(request):
    accounts = Account.objects.filter(user=request.user)

    return render(request, "accounts.html", {"accounts": accounts})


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

    return render(request, "add_account.html", {"form": form})
