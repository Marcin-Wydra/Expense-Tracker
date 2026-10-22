from django.conf import settings
from django.contrib.auth.models import User
from django.db import transaction
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.views import View

from users.forms import RegisterForm, LoginForm
from users.tasks import send_welcome_email_task


class LoginView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        form = LoginForm()
        return render(request, "auth/login.html", {"form": form})

    def post(self, request: HttpRequest) -> HttpResponse:
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            try:
                user = User.objects.get(email=email)
                user = authenticate(request, username=user.username, password=password)
            except User.DoesNotExist:
                user = None

            if user is not None:
                login(request, user)
                return redirect(request.POST.get("next", settings.LOGIN_REDIRECT_URL))
        return render(request, "auth/login.html", {"form": form})


class RegisterView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        form = RegisterForm()
        return render(request, "auth/register.html", {"form": form})

    def post(self, request: HttpRequest) -> HttpResponse:
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            transaction.on_commit(lambda: send_welcome_email_task.delay(user.id))
            login(request, user)
            return redirect("index")

        return render(request, "auth/register.html", {"form": form})
