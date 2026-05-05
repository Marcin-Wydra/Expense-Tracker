from budgets.views import CreateBudget
from django.urls import path

urlpatterns = [
    path("create", CreateBudget.as_view(), name="add_budget"),
]
