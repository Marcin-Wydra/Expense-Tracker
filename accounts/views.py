from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Account


@login_required
def account(request):
    accounts = Account.objects.filter(user=request.user)

    return render(request, "account.html", {"accounts": accounts})
