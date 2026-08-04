from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.forms import BaseModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import DeleteView, UpdateView, CreateView

from categories.forms import CategoryForm
from categories.models import Category


class CreateCategory(LoginRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    success_url = reverse_lazy("category")
    template_name = "categories/categories.html"

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context: dict[str, Any] = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.filter(user=self.request.user)
        return context


class DeleteCategory(LoginRequiredMixin, DeleteView):
    model = Category
    success_url = reverse_lazy("category")

    def get_queryset(self) -> QuerySet:
        return Category.objects.filter(user=self.request.user)


class UpdateCategory(LoginRequiredMixin, UpdateView):
    model = Category
    success_url = reverse_lazy("category")
    form_class = CategoryForm
    template_name = "categories/category_update.html"

    def get_queryset(self) -> QuerySet:
        return Category.objects.filter(user=self.request.user)
