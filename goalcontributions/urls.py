from goalcontributions.views import CreateGoalContribution
from django.urls import path

urlpatterns = [
    path("add/", CreateGoalContribution.as_view(), name="goal_contribution"),
]
