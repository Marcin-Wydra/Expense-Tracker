from django.shortcuts import redirect, render
from categories.models import Category, DefaultCategory


# Create your views here.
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
        defaults = DefaultCategory.objects.all()
        return render(
            request, "categories.html", {"categories": categories, "defaults": defaults}
        )


def delete_category(request, pk):
    category = Category.objects.get(id=pk)

    if request.method == "POST":
        category.delete()
    return redirect("category")


def update_category(request, pk):
    category = Category.objects.get(id=pk)

    if request.method == "POST":
        category.name = request.POST.get("name")
        category.type = request.POST.get("type")
        category.save()
        return redirect("category")
    return render(request, "category_update.html", {"category": category})
