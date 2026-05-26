from budgets.views import CreateBudget, BudgetList, UpdateBudget, RollBudget
from django.urls import path

urlpatterns = [
    path("create/", CreateBudget.as_view(), name="add_budget"),
    path("", BudgetList.as_view(), name="budget_list"),
    path("<int:pk>/update/", UpdateBudget.as_view(), name="budget_update"),
    path("rollover/", RollBudget.as_view(), name="budget_rollover"),
]
