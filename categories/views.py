from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render, get_object_or_404

from categories.forms import CategoryForm
from categories.models import Category


@login_required
def category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)

        if form.is_valid():
            Category.objects.create(
                name=form.cleaned_data["name"],
                type=form.cleaned_data["type"],
                user=request.user,
            )

            return redirect("category")

    else:
        form = CategoryForm()

    categories = Category.objects.filter(user=request.user)
    return render(
        request, "categories/categories.html", {"categories": categories, "form": form}
    )


@login_required()
def delete_category(request, pk):
    category = get_object_or_404(Category, id=pk, user=request.user)

    if request.method == "POST":
        category.delete()
    return redirect("category")


@login_required()
def update_category(request, pk):
    category = get_object_or_404(Category, id=pk, user=request.user)

    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)

        if form.is_valid():
            category.name = form.cleaned_data["name"]
            category.type = form.cleaned_data["type"]
            category.save()

            return redirect("category")

    else:
        form = CategoryForm(instance=category)

    return render(request, "categories/category_update.html", {"form": form})
