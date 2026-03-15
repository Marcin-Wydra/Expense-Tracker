from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from categories.models import Category


@login_required
def category(request):
    if request.method == "POST":
        name = request.POST.get("name")
        type = request.POST.get("type")
        user = request.user
        category = Category(name=name, type=type, user=user)
        category.save()
        return redirect("category")
    else:
        categories = Category.objects.filter(user=request.user)
        return render(request, "categories.html", {"categories": categories})


@login_required()
def delete_category(request, pk):
    category = Category.objects.get(id=pk)

    if request.method == "POST":
        category.delete()
    return redirect("category")


@login_required()
def update_category(request, pk):
    category = Category.objects.get(id=pk)

    if request.method == "POST":
        category.name = request.POST.get("name")
        category.type = request.POST.get("type")
        category.save()
        return redirect("category")
    return render(request, "category_update.html", {"category": category})
